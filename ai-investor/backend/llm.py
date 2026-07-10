"""
llm.py
All LLM calls go through this module. Using Anthropic's Claude.

Setup: set the ANTHROPIC_API_KEY environment variable.
  Windows PowerShell:  $env:ANTHROPIC_API_KEY = "sk-ant-..."
  Mac/Linux:           export ANTHROPIC_API_KEY="sk-ant-..."
  Or create a .env file in the backend folder:  ANTHROPIC_API_KEY=sk-ant-...

If the key is missing the app still runs — explanations fall back to
rule-based text instead of crashing, so you can demo it without a key.
"""

import os
import json
from dotenv import load_dotenv

load_dotenv()

try:
    import anthropic
    _client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
    LLM_AVAILABLE = bool(os.environ.get("ANTHROPIC_API_KEY"))
except ImportError:
    _client = None
    LLM_AVAILABLE = False

MODEL = "claude-sonnet-4-6"


def _call(system_prompt, user_prompt, max_tokens=1024):
    """
    Single reusable wrapper around the Anthropic messages API.
    Returns the text response, or None on failure.
    """
    if not LLM_AVAILABLE or not _client:
        return None
    try:
        response = _client.messages.create(
            model=MODEL,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
        )
        return response.content[0].text
    except Exception as e:
        print(f"[llm] API error: {repr(e)}")
        return None


def generate_investment_explanation(profile, risk_cat, allocation, macro, stock_candidates, gold,
                                    mutual_fund_candidates=None, fd_reference=None, lang="en"):
    """
    Generates a rich, personalised investment explanation based on real data.
    This replaces the hardcoded strings in recommender.py.
    Returns a dict with keys: summary, risk_profile, macro, allocation, stocks, gold,
    mutual_funds, fixed_deposits, action_steps.
    Falls back to None if LLM is unavailable.
    """
    if not LLM_AVAILABLE:
        return None

    # Build a data snapshot that gives the AI everything it needs
    data_snapshot = {
        "user_profile": {
            "age": profile.get("age"),
            "country": profile.get("country"),
            "city": profile.get("city"),
            "employment": profile.get("employment_status"),
            "monthly_income": profile.get("monthly_income"),
            "monthly_expenses": profile.get("monthly_expenses"),
            "existing_savings": profile.get("existing_savings"),
            "existing_debt": profile.get("existing_debt"),
            "emergency_fund_months": profile.get("emergency_fund_months"),
            "primary_goal": profile.get("primary_goal"),
            "investment_horizon_years": profile.get("investment_horizon_years"),
            "monthly_investment_capacity": profile.get("monthly_investment_capacity"),
            "risk_reaction": profile.get("risk_reaction"),
            "investment_experience": profile.get("investment_experience"),
            "risk_preference": profile.get("risk_preference"),
            "income_stability": profile.get("income_stability"),
            "interested_assets": profile.get("interested_assets"),
            "ethical_investing": profile.get("ethical_investing"),
            "liquidity_need": profile.get("liquidity_need"),
        },
        "risk_category": risk_cat,
        "suggested_allocation_pct": allocation,
        "market_context": macro,
        "live_stock_data": stock_candidates[:4] if stock_candidates else [],
        "live_gold_data": gold,
        "mutual_fund_data": mutual_fund_candidates or [],
        "fd_reference_rates": fd_reference or {},
    }

    lang_instruction = {
        "en": "Respond in English.",
        "hi": "हिंदी में जवाब दें। (Respond in Hindi)",
        "gu": "ગુજરાતીમાં જવાબ આપો. (Respond in Gujarati)",
        "es": "Responde en español.",
    }.get(lang, "Respond in English.")

    system = f"""You are an expert, empathetic personal finance AI advisor.
You receive real, live financial data and a user's complete financial profile.
Your job is to generate a personalised, explainable investment plan.

Rules:
- Be honest. If data is missing or uncertain, say so.
- Speak directly to the user in simple, clear language (avoid jargon — explain terms when used).
- Reference actual live numbers from the data provided (stock prices, NAVs, gold price, index levels).
- Never promise returns. Use phrases like "has historically", "tends to", "may".
- Always mention that this is guidance, not certified financial advice.
- Be encouraging but realistic.
- {lang_instruction}

Respond ONLY with a valid JSON object, no markdown fences, with these exact keys:
{{
  "summary": "2-3 sentence personalised overview of the user's situation and plan",
  "risk_profile": "Why this person got this risk category — reference their specific answers",
  "macro": "Current market conditions and what they mean for this person's plan",
  "allocation": "Explain the suggested % split — why each asset class is included at that weight",
  "stocks": "For each stock in the live data, one sentence each explaining why it appears and what the live data shows",
  "gold": "Gold explanation referencing actual live price and recent trend",
  "mutual_funds": "Mutual fund explanation referencing actual NAVs from AMFI data",
  "fixed_deposits": "FD explanation referencing the rate reference data",
  "action_steps": ["Step 1: ...", "Step 2: ...", "Step 3: ...", "Step 4: ..."]
}}"""

    user_prompt = f"Here is the user's complete financial data:\n{json.dumps(data_snapshot, indent=2, default=str)}"

    raw = _call(system, user_prompt, max_tokens=2000)
    if not raw:
        return None

    try:
        # Strip any accidental markdown fences
        clean = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        return json.loads(clean)
    except Exception as e:
        print(f"[llm] Failed to parse JSON response: {e}\nRaw: {raw[:300]}")
        return None


def chat_with_advisor(user_message, profile, latest_report, history, lang="en"):
    """
    Powers the live chat box. The AI has full context of the user's financial
    profile and their generated investment plan, so it can answer follow-up
    questions intelligently.

    history: list of {"role": "user"/"assistant", "content": "..."} dicts
    Returns the assistant's reply string, or a fallback message.
    """
    if not LLM_AVAILABLE:
        return ("I'm sorry — the AI chat requires an Anthropic API key. "
                "Please set ANTHROPIC_API_KEY in your .env file to enable this feature.")

    lang_instruction = {
        "en": "Respond in English.",
        "hi": "हिंदी में जवाब दें।",
        "gu": "ગુજરાતીમાં જવાબ આપો.",
        "es": "Responde en español.",
    }.get(lang, "Respond in English.")

    profile_summary = json.dumps({
        "age": profile.get("age"),
        "country": profile.get("country"),
        "monthly_income": profile.get("monthly_income"),
        "primary_goal": profile.get("primary_goal"),
        "investment_horizon_years": profile.get("investment_horizon_years"),
        "monthly_investment_capacity": profile.get("monthly_investment_capacity"),
        "risk_category": latest_report.get("risk_category") if latest_report else "unknown",
        "allocation": latest_report.get("allocation") if latest_report else {},
    }, default=str)

    system = f"""You are a friendly, expert personal finance AI advisor.
You are chatting with a specific user whose financial profile is:
{profile_summary}

Guidelines:
- Answer their question directly and simply.
- Reference their specific profile where relevant (e.g. "Given your {profile.get('primary_goal', 'goal')}...")
- Explain financial terms in plain language.
- Never promise specific returns. Use "historically", "tends to", "may".
- Keep answers concise — 2 to 4 short paragraphs maximum.
- Always remind users that this is educational guidance, not certified financial advice.
- If asked something outside personal finance, gently redirect.
- {lang_instruction}"""

    messages = list(history[-10:])  # keep last 10 turns for context
    messages.append({"role": "user", "content": user_message})

    try:
        response = _client.messages.create(
            model=MODEL,
            max_tokens=700,
            system=system,
            messages=messages,
        )
        return response.content[0].text
    except Exception as e:
        print(f"[llm] Chat error: {repr(e)}")
        return "Sorry, I couldn't process that right now. Please try again in a moment."
