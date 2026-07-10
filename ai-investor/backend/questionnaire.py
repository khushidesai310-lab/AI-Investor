"""
questionnaire.py — India and USA only. English only. Age < 18 blocked.
"""

QUESTIONNAIRE = {
    "part1_identity": {
        "title": "Let's start with the basics",
        "subtitle": "A few simple questions so we can personalise everything for you.",
        "questions": [
            {
                "id": "age", "type": "number",
                "label": "How old are you?",
                "hint": "Your age helps us figure out how long you have to invest and how much risk makes sense for you.",
                "min": 18, "max": 100,
            },
            {
                "id": "country", "type": "select",
                "label": "Which country do you live in?",
                "hint": "Investment options are very different between India and the USA. For example PPF and NPS exist only in India, while 401k and IRA exist only in the USA.",
                "options": ["India", "United States"],
            },
            {
                "id": "state", "type": "text",
                "label": "Which state do you live in? (optional)",
                "hint": "Some tax benefits depend on your state.",
            },
            {
                "id": "city", "type": "text",
                "label": "Which city? (optional)",
                "hint": "Helps us give you more relevant local advice.",
            },
            {
                "id": "employment_status", "type": "select",
                "label": "What best describes your work situation?",
                "hint": "Your income source affects how stable your money flow is, which matters for how aggressively you should invest.",
                "options": [
                    "I have a regular salaried job",
                    "I run my own business",
                    "I am self-employed or freelancer",
                    "I am a student",
                    "I am retired",
                    "I am not currently working",
                ],
            },
        ],
    },
    "part2_finances": {
        "title": "Your money situation",
        "subtitle": "This is private and helps the AI give you realistic advice instead of generic tips.",
        "questions": [
            {
                "id": "monthly_income", "type": "number",
                "label": "How much do you earn per month? (in your local currency)",
                "hint": "Include salary, freelance income, rent received — anything that comes in regularly. Use rupees if you are in India, dollars if you are in the USA.",
            },
            {
                "id": "monthly_expenses", "type": "number",
                "label": "How much do you spend per month on average?",
                "hint": "Include rent, food, bills, transport — your normal monthly costs.",
            },
            {
                "id": "existing_savings", "type": "number",
                "label": "How much money do you already have saved or invested?",
                "hint": "Add up bank accounts, fixed deposits, shares, or anything else. Put 0 if you are starting fresh.",
            },
            {
                "id": "existing_debt", "type": "number",
                "label": "How much debt do you currently owe? (loans, credit cards, etc.)",
                "hint": "High debt usually means we should focus on clearing it before investing aggressively.",
            },
            {
                "id": "emergency_fund_months", "type": "select",
                "label": "If you lost your income tomorrow, how many months could you survive on your savings?",
                "hint": "This is your emergency fund. Experts recommend 3 to 6 months. It is fine if you do not have one yet.",
                "options": [
                    "Less than 1 month",
                    "About 1 to 2 months",
                    "About 3 to 5 months",
                    "6 months or more",
                ],
            },
        ],
    },
    "part3_goals": {
        "title": "What are you saving for?",
        "subtitle": "Your goal decides how we build your plan. A retirement plan looks very different from saving for a car.",
        "questions": [
            {
                "id": "primary_goal", "type": "select",
                "label": "What is the main thing you want this money to do for you?",
                "hint": "Pick the one that matters most right now. You can always update this later.",
                "options": [
                    "Build wealth over time",
                    "Save for retirement",
                    "Buy a home",
                    "Pay for my child's education",
                    "Create a regular passive income",
                    "Save for something specific like wedding, car, or travel",
                ],
            },
            {
                "id": "investment_horizon_years", "type": "number",
                "label": "How many years from now do you need this money?",
                "hint": "Longer time means more flexibility to take risks. Shorter time means safer investments. A rough number is fine.",
            },
            {
                "id": "target_amount", "type": "number",
                "label": "Do you have a target amount in mind? (Put 0 if not sure)",
                "hint": "For example 5000000 rupees for retirement in India, or 100000 dollars for a house in the USA.",
            },
            {
                "id": "monthly_investment_capacity", "type": "number",
                "label": "How much can you set aside for investing each month?",
                "hint": "Be realistic. This should be money you can genuinely spare after all your expenses.",
            },
        ],
    },
    "part4_risk": {
        "title": "How do you feel about risk?",
        "subtitle": "There are no right or wrong answers here. We just want to understand how you would react if your money went up and down.",
        "questions": [
            {
                "id": "risk_reaction", "type": "select",
                "label": "Imagine you invested 1,00,000 rupees (or $1,000) and it dropped to 80,000 in one month. What would you do?",
                "hint": "Your honest gut reaction is the most important signal for your real risk tolerance.",
                "options": [
                    "Sell everything immediately - I cannot afford to lose more",
                    "Sell some to reduce the damage",
                    "Do nothing and wait for it to recover",
                    "Buy more - it is a good discount opportunity",
                ],
            },
            {
                "id": "investment_experience", "type": "select",
                "label": "How much do you know about investing right now?",
                "hint": "Be honest. A beginner who knows they are a beginner makes better decisions than someone who overestimates themselves.",
                "options": [
                    "Complete beginner - I am learning from scratch",
                    "I know the basics - I have heard of stocks and mutual funds",
                    "I have invested before and understand how it works",
                    "I am experienced and follow markets regularly",
                ],
            },
            {
                "id": "risk_preference", "type": "select",
                "label": "Which of these sounds most like you?",
                "hint": "This helps us balance safety vs growth in your portfolio.",
                "options": [
                    "Safety first - I prefer guaranteed returns even if they are small",
                    "Balance - I want some growth but not too much risk",
                    "Growth - I am okay with ups and downs for better long-term gains",
                ],
            },
            {
                "id": "income_stability", "type": "select",
                "label": "How stable is your monthly income?",
                "hint": "If your income is unpredictable, we keep more money in safer, easy-to-access investments just in case.",
                "options": [
                    "Very stable - same amount every month",
                    "Fairly stable - small variations",
                    "Unpredictable - it changes a lot month to month",
                ],
            },
        ],
    },
    "part5_preferences": {
        "title": "Your personal preferences",
        "subtitle": "Last step. Fine-tune what types of investments appear in your plan.",
        "questions": [
            {
                "id": "interested_assets", "type": "multiselect",
                "label": "Which of these would you be comfortable investing in? (pick all that apply)",
                "hint": "Tick anything you are open to. Not sure? Tick the last option and we will suggest a beginner-friendly mix.",
                "options": [
                    "Stocks (shares in companies)",
                    "Mutual Funds (pooled investments managed by experts)",
                    "Fixed Deposits and Bonds (safe, fixed returns)",
                    "Gold (physical gold or gold funds)",
                    "Real Estate (property)",
                    "Not sure yet - suggest something for me",
                ],
            },
            {
                "id": "ethical_investing", "type": "select",
                "label": "Do you want to avoid companies involved in tobacco, alcohol, gambling, or weapons?",
                "hint": "Ethical investing filters out industries some people prefer not to support. It does not significantly affect returns.",
                "options": [
                    "Yes - I prefer ethical investments",
                    "No - I do not mind",
                    "No strong preference",
                ],
            },
            {
                "id": "liquidity_need", "type": "select",
                "label": "How quickly might you need to access this money in an emergency?",
                "hint": "If you might need it fast, we keep a portion in easy-to-access investments like liquid funds or short-term deposits.",
                "options": [
                    "I might need it anytime - keep it accessible",
                    "I could wait a few months if needed",
                    "I will not need it for years - lock it in for better returns",
                ],
            },
        ],
    },
}


def get_part(part_key, lang="en"):
    return QUESTIONNAIRE.get(part_key)


def get_all_parts_ordered():
    return list(QUESTIONNAIRE.keys())


def compute_risk_score(answers):
    score = 50
    age = int(answers.get("age", 30) or 30)
    if age < 30:    score += 15
    elif age < 45:  score += 5
    elif age < 60:  score -= 5
    else:           score -= 15
    horizon = int(answers.get("investment_horizon_years", 5) or 5)
    if horizon >= 15:   score += 15
    elif horizon >= 7:  score += 8
    elif horizon < 3:   score -= 15
    reaction_map = {
        "Sell everything immediately - I cannot afford to lose more": -25,
        "Sell some to reduce the damage": -10,
        "Do nothing and wait for it to recover": 10,
        "Buy more - it is a good discount opportunity": 25,
    }
    score += reaction_map.get(answers.get("risk_reaction"), 0)
    experience_map = {
        "Complete beginner - I am learning from scratch": -10,
        "I know the basics - I have heard of stocks and mutual funds": 0,
        "I have invested before and understand how it works": 8,
        "I am experienced and follow markets regularly": 15,
    }
    score += experience_map.get(answers.get("investment_experience"), 0)
    preference_map = {
        "Safety first - I prefer guaranteed returns even if they are small": -20,
        "Balance - I want some growth but not too much risk": 0,
        "Growth - I am okay with ups and downs for better long-term gains": 20,
    }
    score += preference_map.get(answers.get("risk_preference"), 0)
    income_map = {
        "Very stable - same amount every month": 8,
        "Fairly stable - small variations": 0,
        "Unpredictable - it changes a lot month to month": -10,
    }
    score += income_map.get(answers.get("income_stability"), 0)
    emergency_map = {
        "Less than 1 month": -15,
        "About 1 to 2 months": -5,
        "About 3 to 5 months": 5,
        "6 months or more": 10,
    }
    score += emergency_map.get(answers.get("emergency_fund_months"), 0)
    liquidity_map = {
        "I might need it anytime - keep it accessible": -10,
        "I could wait a few months if needed": -3,
        "I will not need it for years - lock it in for better returns": 5,
    }
    score += liquidity_map.get(answers.get("liquidity_need"), 0)
    return max(0, min(100, score))


def risk_category(score):
    if score < 30:   return "Conservative"
    elif score < 55: return "Moderate"
    elif score < 75: return "Growth"
    else:            return "Aggressive"
