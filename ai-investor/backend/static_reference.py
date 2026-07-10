"""
static_reference.py - Reference FD rates for India and USA only.
Manually verified. Update FD_RATES_AS_OF when you refresh these.
"""

FD_RATES_AS_OF = "July 2026"

FD_RATES = {
    "India": [
        {"bank": "SBI",                  "tenure": "1 year",  "rate_pct": 6.80, "note": "General public"},
        {"bank": "SBI",                  "tenure": "3 years", "rate_pct": 6.75, "note": "General public"},
        {"bank": "SBI",                  "tenure": "5 years", "rate_pct": 6.50, "note": "General public"},
        {"bank": "HDFC Bank",            "tenure": "1 year",  "rate_pct": 7.10, "note": ""},
        {"bank": "HDFC Bank",            "tenure": "3 years", "rate_pct": 7.00, "note": ""},
        {"bank": "ICICI Bank",           "tenure": "1 year",  "rate_pct": 7.00, "note": ""},
        {"bank": "ICICI Bank",           "tenure": "3 years", "rate_pct": 7.00, "note": ""},
        {"bank": "Post Office TD",       "tenure": "1 year",  "rate_pct": 7.50, "note": "Government backed"},
        {"bank": "Post Office TD",       "tenure": "5 years", "rate_pct": 7.50, "note": "Tax benefit under 80C"},
        {"bank": "Axis Bank",            "tenure": "1 year",  "rate_pct": 7.10, "note": ""},
        {"bank": "Kotak Mahindra Bank",  "tenure": "1 year",  "rate_pct": 7.10, "note": ""},
        {"bank": "PPF",                  "tenure": "15 years","rate_pct": 7.10, "note": "Tax-free returns, 80C benefit"},
    ],
    "United States": [
        {"bank": "Ally Bank",            "tenure": "1 year CD",  "rate_pct": 4.25, "note": "FDIC insured"},
        {"bank": "Marcus (Goldman Sachs)","tenure": "1 year CD", "rate_pct": 4.30, "note": "FDIC insured"},
        {"bank": "Capital One",          "tenure": "1 year CD",  "rate_pct": 4.10, "note": "FDIC insured"},
        {"bank": "Discover Bank",        "tenure": "1 year CD",  "rate_pct": 4.20, "note": "FDIC insured"},
        {"bank": "US Treasury (I Bonds)","tenure": "1 year+",    "rate_pct": 4.28, "note": "Inflation-protected, government-backed"},
    ],
}


def get_fd_rates(country):
    return {
        "as_of": FD_RATES_AS_OF,
        "is_live": False,
        "note": "Reference rates — verify with the bank before investing as rates change frequently.",
        "rates": FD_RATES.get(country, []),
    }
