"""
app.py - Flask API routes only.
All logic lives in auth.py, questionnaire.py, recommender.py,
market_data.py, portfolio.py, chat.py.
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

import auth
import questionnaire
import recommender
import market_data
import models
import chat as chat_module

FRONTEND_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend"
)
app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)


def get_token():
    h = request.headers.get("Authorization", "")
    return h.split(" ", 1)[1] if h.startswith("Bearer ") else None


def require_auth():
    user = auth.get_user_from_token(get_token())
    if not user:
        return None, (jsonify({"success": False, "error": "Not authenticated."}), 401)
    return user, None


# Frontend serving

@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_DIR, "login.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(FRONTEND_DIR, path)


# Auth

@app.route("/api/signup", methods=["POST"])
def signup():
    d = request.get_json(force=True)
    result = auth.signup(
        d.get("email", "").strip(), d.get("password", ""),
        d.get("confirm_password", ""), d.get("name", "").strip()
    )
    return jsonify(result), (200 if result["success"] else 400)

@app.route("/api/login", methods=["POST"])
def login():
    d = request.get_json(force=True)
    result = auth.login(d.get("email", "").strip(), d.get("password", ""))
    return jsonify(result), (200 if result["success"] else 401)

@app.route("/api/logout", methods=["POST"])
def logout():
    return jsonify(auth.logout(get_token()))

@app.route("/api/me", methods=["GET"])
def me():
    user, err = require_auth()
    if err: return err
    return jsonify({"success": True, "user": {"email": user["email"], "name": user["name"]}})


# Questionnaire

@app.route("/api/questionnaire/<part_key>", methods=["GET"])
def get_questionnaire_part(part_key):
    lang = request.args.get("lang", "en")
    part = questionnaire.get_part(part_key, lang)
    if not part:
        return jsonify({"success": False, "error": "Unknown part."}), 404
    parts_order = questionnaire.get_all_parts_ordered()
    idx = parts_order.index(part_key)
    return jsonify({
        "success": True,
        "part_key": part_key,
        "title": part["title"],
        "subtitle": part.get("subtitle", ""),
        "questions": part["questions"],
        "step": idx + 1,
        "total_steps": len(parts_order),
        "next_part": parts_order[idx + 1] if idx + 1 < len(parts_order) else None,
    })

@app.route("/api/questionnaire/<part_key>", methods=["POST"])
def submit_questionnaire_part(part_key):
    user, err = require_auth()
    if err: return err
    data = request.get_json(force=True)
    existing = models.get_profile(user["email"]) or {}
    existing.update(data)
    models.save_profile(user["email"], existing)
    return jsonify({"success": True})

@app.route("/api/profile", methods=["GET"])
def get_profile():
    user, err = require_auth()
    if err: return err
    return jsonify({"success": True, "profile": models.get_profile(user["email"]) or {}})


# Recommendations

@app.route("/api/recommendation", methods=["GET"])
def get_recommendation():
    user, err = require_auth()
    if err: return err
    profile = models.get_profile(user["email"])
    if not profile:
        return jsonify({"success": False, "error": "Please complete the questionnaire first."}), 400

    # Block under 18
    age = profile.get("age")
    if age and int(age) < 18:
        return jsonify({
            "success": False,
            "error": "For users under 18, we are unable to provide an investment plan. Please consult a parent or guardian who can help you get started with investing."
        }), 400

    # Check minimum required fields are present
    required_fields = [
        "age", "country", "employment_status",
        "monthly_income", "monthly_expenses",
        "emergency_fund_months", "primary_goal",
        "investment_horizon_years", "monthly_investment_capacity",
        "risk_reaction", "investment_experience", "risk_preference",
    ]
    missing = [f for f in required_fields if not profile.get(f) and profile.get(f) != 0]
    if missing:
        readable = missing[0].replace("_", " ")
        return jsonify({
            "success": False,
            "error": f"Your profile is incomplete. Please go back and answer all questions. Missing: {readable}."
        }), 400

    language = request.args.get("lang", "en")
    try:
        report = recommender.generate_report(profile, language=language)
        models.save_portfolio(user["email"], report)
        return jsonify({"success": True, "report": report})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/api/recommendation/latest", methods=["GET"])
def get_latest_recommendation():
    user, err = require_auth()
    if err: return err
    report = models.get_latest_portfolio(user["email"])
    if not report:
        return jsonify({"success": False, "error": "No recommendation yet."}), 404
    return jsonify({"success": True, "report": report})


# Chat

@app.route("/api/chat", methods=["POST"])
def chat():
    user, err = require_auth()
    if err: return err
    data = request.get_json(force=True)
    message = data.get("message", "").strip()
    history = data.get("history", [])
    language = data.get("language", "en")
    if not message:
        return jsonify({"success": False, "error": "Empty message."}), 400
    result = chat_module.chat(user["email"], message, history, language)
    return jsonify(result), (200 if result["success"] else 500)


# Market data

@app.route("/api/market/stock/<ticker>")
def market_stock(ticker):
    data = market_data.get_stock_data(ticker)
    return jsonify({"success": bool(data and not data.get("error")), "data": data})

@app.route("/api/market/gold")
def market_gold():
    return jsonify({"success": True, "data": market_data.get_gold_price()})

@app.route("/api/market/macro/<country>")
def market_macro(country):
    return jsonify({"success": True, "data": market_data.get_macro_context(country)})

@app.route("/api/market/mutual-funds")
def market_mutual_funds():
    q = request.args.get("q", "")
    if not q:
        return jsonify({"success": False, "error": "Provide ?q=search term"}), 400
    return jsonify({"success": True, "data": market_data.search_mutual_funds(q, limit=5)})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
