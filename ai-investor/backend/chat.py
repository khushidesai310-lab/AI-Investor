"""
chat.py - Live AI chatbot powered by Groq (free).
Get a free key at console.groq.com - no credit card needed.
Set GROQ_API_KEY as an environment variable before running.
"""

import os
import requests
import models

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL   = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """You are a friendly, intelligent personal financial advisor AI called AI Investor.

You have the user's complete financial profile provided below. Always give personalised answers based on their actual situation. Never give generic advice that ignores their numbers.

Rules:
1. Be honest. If something is risky, say so clearly. Never oversell investments.
2. Keep language simple and easy to understand unless the user seems experienced.
3. For tax or legal questions, recommend consulting a professional but still give useful context.
4. If the user writes in another language, reply in that same language.
5. Never promise specific returns. Always acknowledge that investments carry risk.
6. Be warm and encouraging. Many users are nervous about money.
7. Keep replies to 3 to 6 sentences unless the user asks for more detail.
8. Do not use dashes like -- or symbols like * for bullet points in your response. Use plain numbered lists or plain sentences.

Topics you can help with:
- Explaining their investment plan and why each part is included
- Basic concepts like SIP, NAV, P/E ratio, diversification, and compounding
- What to do first as a complete beginner
- Whether to pay off debt or invest first
- Emergency fund guidance
- How markets work in simple terms
- Tax saving options like PPF and ELSS for India, or 401k and IRA for the US
- Goal-based planning"""


def chat(user_email, user_message, history, language="en"):
    """
    Main chat function called by app.py.
    Returns {"success": True, "reply": "..."} or {"success": False, "error": "..."}
    """
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        return {
            "success": False,
            "error": "GROQ_API_KEY is not set. Please set it in your terminal and restart the server."
        }

    profile = models.get_profile(user_email) or {}
    portfolio = models.get_latest_portfolio(user_email)
    profile_context = _build_context(profile, portfolio)

    system = SYSTEM_PROMPT + f"\n\nUSER PROFILE:\n{profile_context}"

    messages = [{"role": "system", "content": system}]
    for turn in (history or [])[-10:]:
        if turn.get("role") in ("user", "assistant") and turn.get("content"):
            messages.append({"role": turn["role"], "content": turn["content"]})
    messages.append({"role": "user", "content": user_message})

    try:
        resp = requests.post(
            GROQ_API_URL,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": GROQ_MODEL,
                "messages": messages,
                "max_tokens": 600,
                "temperature": 0.7,
            },
            timeout=30,
        )
        resp.raise_for_status()
        reply = resp.json()["choices"][0]["message"]["content"]
        return {"success": True, "reply": reply}

    except requests.exceptions.Timeout:
        return {"success": False, "error": "Request timed out. Please try again."}
    except requests.exceptions.HTTPError as e:
        status = e.response.status_code if e.response else "unknown"
        if status == 401:
            return {"success": False, "error": "Invalid Groq API key. Please check your GROQ_API_KEY."}
        elif status == 429:
            return {"success": False, "error": "Rate limit reached. Please wait a moment and try again."}
        else:
            return {"success": False, "error": f"Groq API error {status}: {str(e)}"}
    except Exception as e:
        return {"success": False, "error": f"Unexpected error: {str(e)}"}


def _build_context(profile, portfolio):
    if not profile:
        return "No profile completed yet."
    labels = {
        "age": "Age",
        "country": "Country",
        "city": "City",
        "employment_status": "Employment",
        "monthly_income": "Monthly income",
        "monthly_expenses": "Monthly expenses",
        "existing_savings": "Savings",
        "existing_debt": "Debt",
        "emergency_fund_months": "Emergency fund",
        "primary_goal": "Goal",
        "investment_horizon_years": "Horizon (years)",
        "monthly_investment_capacity": "Monthly investment capacity",
        "risk_reaction": "Risk reaction",
        "investment_experience": "Experience",
        "risk_preference": "Risk preference",
    }
    lines = [f"- {lbl}: {profile[k]}" for k, lbl in labels.items() if profile.get(k)]
    if portfolio:
        lines.append(f"- Risk category: {portfolio.get('risk_category')}")
        lines.append(f"- Risk score: {portfolio.get('risk_score')}/100")
        alloc = portfolio.get("allocation", {})
        if alloc:
            lines.append("- Allocation: " + ", ".join(
                f"{k}: {v}%" for k, v in alloc.items() if v > 0
            ))
    return "\n".join(lines) if lines else "Profile partially completed."
