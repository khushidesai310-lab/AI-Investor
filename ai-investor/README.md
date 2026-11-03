# AI Investor - Personal Finance Companion (Prototype)

> **Note: This is a student prototype project. It is not financial advice and should not be used for real investment decisions. Please read the limitations section before using.**

---

## The Idea

Most people, especially busy professionals, first-time earners, and older adults have money but no clear idea what to do with it. A financial advisor is expensive. Banks push their own products. The internet is overwhelming.

The concept behind AI Investor is simple: **what if you had a knowledgeable companion that could sit with you, understand your personal situation, and walk you through your options in plain language?**

Not to replace a human advisor. Not to make decisions for you. But to put all your investment options in one place, explain what each one means, and help you ask the right questions so that when you do speak to a professional or make a decision yourself, you are informed.

This prototype is a proof of concept for that idea.

## What This Prototype Does

- Walks you through a guided financial interview (5 steps covering your age, income, goals, risk tolerance, and preferences)
- Calculates a personalised risk score from your answers
- Suggests an asset allocation based on your country, risk profile, and goals
- Fetches live stock prices, gold prices from real data sources
- Uses an AI language model (Llama 3.3 via Groq) to generate a plain-English explanation of why each recommendation was made
- Provides a live chat where you can ask follow-up questions and get answers in the context of your own financial profile
- Currently supports India and United States

## Screenshots

![Login Page](screenshots/login.png)
![Questionnaire](screenshots/Questionnaire.png)
![Dashboard](screenshots/Dashboard.png)
![Action Plan](screenshots/Actionplan.png)
![Stock Candidates](screenshots/Stock.png)
![AI Chatbot](screenshots/Chatbot.png)

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| AI / Language Model | Groq API (Llama 3.3 70B, free tier) |
| Stock and Gold Data | yfinance (Yahoo Finance) |
| Mutual Fund NAVs | AMFI India official data feed |
| Currency Conversion | Yahoo Finance (USD/INR live rate) |
| Authentication | werkzeug PBKDF2-SHA256 password hashing |
| Frontend | HTML, CSS, vanilla JavaScript |
| Storage | JSON files (prototype-grade, not production) |

---

## How to Run Locally

**1. Clone the repository**
```
git clone https://github.com/khushidesai310-lab/AI-Investor.git
cd AI-Investor/ai-investor
```

**2. Create a virtual environment**
```
cd backend
python -m venv venv
venv\Scripts\activate        (Windows)
source venv/bin/activate     (Mac or Linux)
```

**3. Install dependencies**
```
pip install -r requirements.txt
```

**4. Get a free Groq API key**

Go to https://console.groq.com and sign up. No credit card required.
Create an API key and copy it.

**5. Set your key and run**

Windows:
```
$env:GROQ_API_KEY="your-key-here"
python app.py
```

Mac or Linux:
```
export GROQ_API_KEY="your-key-here"
python app.py
```

**6. Open the app**

Go to http://localhost:5000 in your browser.

---

## Project Structure

```
ai-investor/
├── backend/
│   ├── app.py              API routes (Flask)
│   ├── auth.py             Signup, login, session management
│   ├── questionnaire.py    5-part interview and risk scoring engine
│   ├── market_data.py      Live data fetching (stocks, gold)
│   ├── portfolio.py        Asset allocation logic by risk category
│   ├── recommender.py      AI report generation via Groq
│   ├── chat.py             AI chatbot with user profile as context
│   ├── models.py           JSON-backed data layer
│   ├── static_reference.py FD reference rates (manually maintained)
│   └── utils.py            Password policy, tokens, helpers
└── frontend/
    ├── login.html / signup.html
    ├── questionnaire_part1.html to part5.html
    ├── dashboard.html
    ├── style.css
    ├── app.js              Shared API helper
    └── quiz.js             Questionnaire renderer
```

---

## Currently working 

These are the areas I am aware of and working to improve. I am listing them openly because I think transparency about what a tool cannot do is just as important as what it can.

### Data accuracy

- **Stock prices may not always be accurate.** Although prices are fetched live, Yahoo Finance occasionally rate-limits requests or returns stale data. This is a known limitation I am actively working to improve.
- **Fixed deposit rates are manually maintained**, not fetched live. Banks do not publish machine-readable rate feeds. The rates in this app were verified at the time of writing but may have changed. Always confirm directly with the bank.
- **Gold price is converted from USD futures to INR** using a live exchange rate. This is an approximation. Actual gold prices in India include import duties and making charges that are not reflected here.
- **The AI can make mistakes.** The language model generates explanations based on the data provided to it. It can misinterpret data, produce incorrect reasoning, or give outdated context. Every output should be verified independently before acting on it.

### Geographic coverage

- This prototype supports **India and United States only**.
- India-specific features: NSE stocks, Gold rate, FD rates from major Indian banks.
- US-specific features: NYSE/NASDAQ stocks, CD rates, Gold rate.
- Other countries (UK, Canada, Europe, etc.) are not yet supported. This is a planned expansion.

PPF, ELSS, NPS, S&P 500 ETFs, and Treasury bond guidance are mentioned in the AI-generated plan text but do not yet have dedicated dashboard cards. These are planned for a future version.

### What this app does not do

- It does not connect to your bank account or any brokerage.
- It cannot execute trades. It only provides information and suggestions.
- It does not account for tax calculations, which vary significantly by income bracket, state, and financial year. Please consult a tax professional for this.
- It does not track an existing portfolio you might already have.
- It does not support cryptocurrency. This is intentional for the prototype, crypto is highly volatile and requires different risk framing.
- Property and real estate prices are not included. No reliable free API exists for granular city-level real estate data.
- The risk scoring model is rule-based and simplified. A production system would use a more sophisticated model trained on real financial data.
- There no mobile app version this is a web app only.

---

## What I Would Build Next

If I were to continue developing this beyond a prototype, the next steps would be:

1. Replace JSON storage with a proper database (PostgreSQL or SQLite to start)
2. Add more geographic coverage, UK, Canada, and major European markets
3. Wire fixed deposit rates to a live data source or scraper
4. Add a portfolio tracker so users can log what they actually own and track it over time
5. Add tax-saving specific guidance per country with current limits (80C in India, IRA limits in USA)
6. Expand the question set to cover existing investments the user already holds
7. Add proper error handling and retry logic for when data sources are temporarily unavailable
8. Build a mobile-responsive version or native app
9. Add two-factor authentication and email verification
10. Conduct user testing with actual target users (non-technical adults) and redesign the questionnaire based on their feedback

---

## Disclaimer

This application is a student prototype built for learning purposes. It is not registered financial advice. The information provided by this app, including AI-generated explanations and investment suggestions, is for educational and informational purposes only.

Do not make real investment decisions based solely on this app. Always consult a certified financial advisor, especially for large amounts or significant life decisions.

The developer is not responsible for any financial decisions made using this tool.

---

## What I Learned Building This

- Designing a multi-step data collection flow and turning it into a scoring model
- Integrating multiple external APIs (yfinance, AMFI, Groq) with graceful fallback when they fail
- Building an explainable AI layer where the language model reasons over real fetched data rather than templated strings
- Secure authentication in Flask (PBKDF2 hashing, account lockout, session tokens)
- The gap between a working prototype and a production-ready product — and how to document that gap honestly

---

*Built by Khushi Amit Desai*
