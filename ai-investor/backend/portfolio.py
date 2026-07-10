"""
portfolio.py - Asset allocation for India and USA only.
"""

BASE_ALLOCATIONS = {
    "Conservative": {"Fixed Deposits and Bonds": 50, "Mutual Funds": 25, "Gold": 15, "Stocks": 10},
    "Moderate":     {"Fixed Deposits and Bonds": 30, "Mutual Funds": 30, "Gold": 15, "Stocks": 25},
    "Growth":       {"Fixed Deposits and Bonds": 15, "Mutual Funds": 30, "Gold": 10, "Stocks": 45},
    "Aggressive":   {"Fixed Deposits and Bonds": 5,  "Mutual Funds": 25, "Gold": 10, "Stocks": 60},
}

COUNTRY_VEHICLES = {
    "India": {
        "Fixed Deposits and Bonds": [
            "Bank Fixed Deposits (SBI, HDFC, ICICI)",
            "PPF (Public Provident Fund) - 7.1% tax-free",
            "NPS (National Pension System)",
            "Post Office Time Deposits",
        ],
        "Mutual Funds": [
            "Nifty 50 Index Funds (low cost, broad market)",
            "ELSS (Equity Linked Savings Scheme - tax saving under 80C)",
            "Hybrid Funds (mix of equity and debt)",
            "Liquid Funds (for emergency fund portion)",
        ],
        "Gold": [
            "Sovereign Gold Bonds (SGB) - earn interest + gold returns",
            "Gold ETFs (easy to buy/sell on NSE)",
            "Digital Gold (small amounts via apps)",
        ],
        "Stocks": [
            "NSE large-cap stocks (Nifty 50 companies)",
            "Blue chip stocks like Reliance, TCS, HDFC Bank, Infosys",
        ],
    },
    "United States": {
        "Fixed Deposits and Bonds": [
            "High-yield savings accounts (4%+ APY)",
            "CDs - Certificates of Deposit",
            "US Treasury Bonds (government-backed)",
            "I Bonds (inflation-protected)",
        ],
        "Mutual Funds": [
            "S&P 500 Index Funds (VOO, SPY, IVV)",
            "Total Market ETFs (VTI)",
            "Target-date retirement funds",
            "Bond index funds for stability",
        ],
        "Gold": [
            "Gold ETFs (GLD, IAU)",
            "Gold mining stocks",
        ],
        "Stocks": [
            "S&P 500 companies (Apple, Microsoft, Google, Amazon)",
            "Dividend stocks for passive income",
            "Growth ETFs",
        ],
    },
}


def build_allocation(risk_category, country, interested_assets=None, liquidity_need=None):
    allocation = dict(BASE_ALLOCATIONS.get(risk_category, BASE_ALLOCATIONS["Moderate"]))

    if liquidity_need == "I might need it anytime - keep it accessible":
        shift = min(10, allocation.get("Gold", 0))
        allocation["Gold"] = allocation.get("Gold", 0) - shift
        allocation["Fixed Deposits and Bonds"] = allocation.get("Fixed Deposits and Bonds", 0) + shift

    # Respect explicit asset preferences
    if interested_assets and "Not sure yet - suggest something for me" not in interested_assets:
        known = {"Stocks (shares in companies)", "Mutual Funds (pooled investments managed by experts)",
                 "Fixed Deposits and Bonds (safe, fixed returns)", "Gold (physical gold or gold funds)"}
        # Map display names to allocation keys
        asset_map = {
            "Stocks (shares in companies)": "Stocks",
            "Mutual Funds (pooled investments managed by experts)": "Mutual Funds",
            "Fixed Deposits and Bonds (safe, fixed returns)": "Fixed Deposits and Bonds",
            "Gold (physical gold or gold funds)": "Gold",
        }
        selected_keys = {asset_map[a] for a in interested_assets if a in asset_map}
        excluded = {k for k in allocation if k not in selected_keys and allocation[k] > 0}
        removed_total = sum(allocation.get(c, 0) for c in excluded)
        for c in excluded:
            allocation[c] = 0
        remaining = {c: v for c, v in allocation.items() if v > 0}
        remaining_total = sum(remaining.values())
        if remaining_total > 0 and removed_total > 0:
            for c in remaining:
                allocation[c] = round(allocation[c] + (allocation[c] / remaining_total) * removed_total)

    # Normalize to 100
    total = sum(allocation.values())
    if total != 100 and total > 0:
        diff = 100 - total
        biggest = max(allocation, key=allocation.get)
        allocation[biggest] += diff

    return allocation


def get_vehicles_for_country(country):
    return COUNTRY_VEHICLES.get(country, COUNTRY_VEHICLES["United States"])
