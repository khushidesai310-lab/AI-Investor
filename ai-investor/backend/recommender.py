"""
recommender.py - uses Groq (free) to generate AI explanations.
Get a free API key at console.groq.com
Set GROQ_API_KEY as an environment variable before running.
"""

import os
import json
import requests

import questionnaire
import portfolio as portfolio_module
import market_data
import static_reference

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL   = "llama-3.3-70b-versatile"


def _groq(prompt, max_tokens=1500):
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. "
            "Get a free key at https://console.groq.com"
        )
    resp = requests.post(
        GROQ_API_URL,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": GROQ_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "temperature": 0.7,
        },
        timeout=40,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def generate_report(profile_answers, language="en"):
    country = profile_answers.get("country", "Other")

    risk_score = questionnaire.compute_risk_score(profile_answers)
    risk_cat   = questionnaire.risk_category(risk_score)

    allocation = portfolio_module.build_allocation(
        risk_cat, country,
        interested_assets=profile_answers.get("interested_assets"),
        liquidity_need=profile_answers.get("liquidity_need"),
    )
    vehicles = portfolio_module.get_vehicles_for_country(country)
    macro    = market_data.get_macro_context(country)
    gold     = market_data.get_gold_price(country)

    stock_candidates = []
    if allocation.get("Stocks", 0) > 0:
        universe = market_data.get_candidate_universe(country)
        raw = market_data.get_multiple_stocks(universe)
        stock_candidates = [s for s in raw if s and not s.get("error")]
        stock_candidates.sort(key=_stock_quality_score, reverse=True)
        stock_candidates = stock_candidates[:4]

    mutual_fund_candidates = []
    if allocation.get("Mutual Funds", 0) > 0 and country == "India":
        mutual_fund_candidates = market_data.get_mutual_fund_candidates()

    fd_reference = None
    if allocation.get("Fixed Deposits / Bonds", 0) > 0:
        fd_reference = static_reference.get_fd_rates(country)

    ai_analysis = _generate_ai_analysis(
        profile_answers, risk_score, risk_cat, allocation, macro,
        gold, stock_candidates, mutual_fund_candidates, fd_reference, language,
    )
    confidence = _confidence_score(profile_answers, stock_candidates)

    return {
        "risk_score": risk_score,
        "risk_category": risk_cat,
        "allocation": allocation,
        "vehicles": vehicles,
        "macro_context": macro,
        "gold": gold,
        "stock_candidates": stock_candidates,
        "mutual_fund_candidates": mutual_fund_candidates,
        "fd_reference": fd_reference,
        "ai_analysis": ai_analysis,
        "confidence": confidence,
        "monthly_investment_capacity": profile_answers.get("monthly_investment_capacity"),
    }


def _generate_ai_analysis(profile, risk_score, risk_cat, allocation, macro,
                           gold, stocks, mutual_funds, fd_ref, language):
    lang_instruction = {
        "en": "Respond in English.",
        "hi": "Respond entirely in Hindi (Devanagari script).",
        "es": "Respond entirely in Spanish.",
        "fr": "Respond entirely in French.",
    }.get(language, "Respond in English.")

    safe_profile = {k: v for k, v in profile.items() if k != "updated_at"}

    stock_summary = [
        {
            "ticker": s.get("ticker"),
            "name": s.get("name"),
            "price": s.get("current_price"),
            "currency": s.get("currency"),
            "1y_return_pct": s.get("1y_return_pct"),
            "pe_ratio": s.get("pe_ratio"),
            "sector": s.get("sector"),
        }
        for s in stocks
    ]
    mf_summary = [
        {"name": m.get("scheme_name"), "fund_house": m.get("fund_house"),
         "nav": m.get("nav"), "nav_date": m.get("nav_date")}
        for m in (mutual_funds or [])
    ]
    gold_summary = (
        {"price_usd": gold.get("current_price"), "1mo_return_pct": gold.get("1mo_return_pct")}
        if gold and not gold.get("error") else None
    )
    index = macro.get("index_snapshot") or {}
    macro_summary = {
        "country": macro.get("country"),
        "market_trend_3mo": macro.get("market_trend_3mo"),
        "index": index.get("index"),
        "index_level": index.get("current_level"),
        "index_3mo_return": index.get("3mo_return_pct"),
    }

    prompt = f"""You are an expert personal financial advisor AI. A user completed a financial interview and you have live market data. Generate a genuinely personalised, intelligent investment analysis.

{lang_instruction}

Do not use dashes like -- or em-dashes in your response. Use plain sentences.

USER PROFILE:
{json.dumps(safe_profile, indent=2)}

RISK PROFILE: Score {risk_score}/100, Category: {risk_cat}

SUGGESTED ALLOCATION:
{json.dumps(allocation, indent=2)}

LIVE MARKET DATA:
Stocks: {json.dumps(stock_summary, indent=2)}
Mutual funds (live NAV from AMFI): {json.dumps(mf_summary, indent=2)}
Gold: {json.dumps(gold_summary, indent=2)}
Market context: {json.dumps(macro_summary, indent=2)}
FD reference rates: {json.dumps(fd_ref, indent=2) if fd_ref else "Not applicable"}

Return ONLY valid JSON with NO extra text or markdown fences:
{{
  "summary": "2 to 3 sentence personalised overview referencing their actual numbers and goal.",
  "risk_explanation": "2 to 3 sentences explaining why they got this risk category based on their specific answers.",
  "allocation_reasoning": "3 to 4 sentences explaining each asset class percentage using their goal and risk profile.",
  "stock_explanations": {{
    "TICKER": "2 sentences on what this company does and why it fits this user, referencing live price and 1y return."
  }},
  "mutual_fund_explanation": "2 to 3 sentences on why mutual funds suit this user, referencing live NAV data.",
  "gold_explanation": "2 sentences on gold in this plan, referencing live price.",
  "fd_explanation": "2 sentences on fixed deposits for this user referencing the actual rates shown.",
  "action_plan": [
    "Specific step 1 with real numbers from their profile",
    "Specific step 2",
    "Specific step 3",
    "Specific step 4",
    "Specific step 5"
  ],
  "beginner_tips": [
    "Plain easy-to-understand tip 1 matched to their experience level",
    "Plain easy-to-understand tip 2",
    "Plain easy-to-understand tip 3"
  ],
  "warning": "One honest caution specific to this user such as debt level, missing emergency fund, or concentration risk."
}}"""

    try:
        raw = _groq(prompt, max_tokens=1500)
        raw = raw.strip()
        if "```" in raw:
            for part in raw.split("```"):
                part = part.strip().lstrip("json").strip()
                try:
                    return json.loads(part)
                except Exception:
                    continue
        return json.loads(raw)
    except json.JSONDecodeError:
        return {
            "summary": "Your personalised plan has been generated. See the allocation and data below.",
            "risk_explanation": f"Your risk category is {risk_cat} based on your answers.",
            "allocation_reasoning": "The allocation is based on your risk profile and goals.",
            "stock_explanations": {},
            "mutual_fund_explanation": "Mutual funds provide diversified exposure managed by professionals.",
            "gold_explanation": "Gold is included as a hedge against market volatility.",
            "fd_explanation": "Fixed deposits provide stable, guaranteed returns.",
            "action_plan": ["Start by setting up an emergency fund of 3 to 6 months of expenses.",
                            "Open an investment account suitable for your country.",
                            "Begin with a small monthly SIP or recurring investment.",
                            "Review your portfolio every 6 months.",
                            "Increase your investment amount as your income grows."],
            "beginner_tips": ["Start small and invest regularly rather than waiting for the perfect time.",
                              "Diversification means spreading money across different types of investments.",
                              "Time in the market is more important than timing the market."],
            "warning": "This is a suggested plan based on the information you provided. Always verify with a certified financial advisor before making large investment decisions.",
        }
    except Exception as e:
        return {"error": f"AI analysis unavailable: {str(e)}"}


def _stock_quality_score(stock):
    score = 0
    ret = stock.get("1y_return_pct")
    if ret is not None:
        score += ret
    pe = stock.get("pe_ratio")
    if pe and 0 < pe < 40:
        score += (40 - pe) * 0.3
    if stock.get("dividend_yield"):
        score += 5
    return score


def _confidence_score(answers, stock_candidates):
    score = 90
    required = ["age", "investment_horizon_years", "monthly_investment_capacity", "risk_reaction"]
    missing = [r for r in required if not answers.get(r) and answers.get(r) != 0]
    score -= len(missing) * 10
    if not stock_candidates:
        score -= 5
    score = max(40, min(98, score))
    return {"percentage": score, "stars": round(score / 20)}
