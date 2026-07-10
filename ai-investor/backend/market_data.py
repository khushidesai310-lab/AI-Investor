"""
market_data.py
Live market data for India and USA only.
Uses browser headers to avoid Yahoo Finance rate limiting.
Converts gold and USD assets to INR for Indian users.
"""

import os
import time
import requests
from datetime import datetime

try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
except ImportError:
    YFINANCE_AVAILABLE = False
    print("[market_data] yfinance not installed. Run: pip install --upgrade yfinance")

# Browser headers to prevent Yahoo Finance from blocking requests
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}

_SESSION = None
_CACHE = {}
_CACHE_TTL = 60 * 30  # 30 minutes


def _get_session():
    global _SESSION
    if _SESSION is None:
        _SESSION = requests.Session()
        _SESSION.headers.update(HEADERS)
    return _SESSION


def _cache_get(key):
    entry = _CACHE.get(key)
    if not entry:
        return None
    value, ts = entry
    if time.time() - ts > _CACHE_TTL:
        return None
    return value


def _cache_set(key, value):
    _CACHE[key] = (value, time.time())


def _calc_period_return(hist):
    try:
        start = float(hist["Close"].iloc[0])
        end   = float(hist["Close"].iloc[-1])
        return round(((end - start) / start) * 100, 2)
    except Exception:
        return None


def get_usd_to_inr():
    """Fetch live USD to INR exchange rate."""
    cached = _cache_get("usd_inr")
    if cached:
        return cached
    if not YFINANCE_AVAILABLE:
        return 84.0  # fallback
    try:
        session = _get_session()
        t = yf.Ticker("USDINR=X", session=session)
        hist = t.history(period="5d")
        if not hist.empty:
            rate = round(float(hist["Close"].iloc[-1]), 2)
            _cache_set("usd_inr", rate)
            return rate
    except Exception as e:
        print(f"[market_data] USD/INR fetch error: {e}")
    return 84.0  # fallback if fetch fails


def get_stock_data(ticker, country="Other"):
    if not YFINANCE_AVAILABLE:
        return {"ticker": ticker.upper(), "error": "yfinance not installed"}
    cache_key = f"stock_{ticker}"
    cached = _cache_get(cache_key)
    if cached:
        return cached
    try:
        session = _get_session()
        t = yf.Ticker(ticker, session=session)

        # Try fast_info first (lighter, less likely to be blocked)
        current_price = None
        currency = "INR" if ticker.endswith(".NS") else "USD"
        name = ticker
        try:
            fi = t.fast_info
            current_price = getattr(fi, "last_price", None)
            currency = getattr(fi, "currency", currency) or currency
        except Exception:
            pass

        # Fall back to full info if fast_info failed
        info = {}
        if not current_price:
            try:
                info = t.info or {}
                current_price = (
                    info.get("currentPrice")
                    or info.get("regularMarketPrice")
                    or info.get("previousClose")
                )
                currency = info.get("currency", currency) or currency
            except Exception:
                pass

        hist = t.history(period="1y")

        if not current_price and hist.empty:
            print(f"[market_data] No data for {ticker}")
            return None

        name = info.get("longName") or info.get("shortName") or ticker

        # Convert to INR if Indian user and price is in USD
        display_price = round(float(current_price), 2) if current_price else None
        display_currency = currency

        result = {
            "ticker": ticker.upper(),
            "name": name,
            "current_price": display_price,
            "currency": display_currency,
            "market_cap": info.get("marketCap"),
            "pe_ratio": info.get("trailingPE"),
            "dividend_yield": info.get("dividendYield"),
            "52w_high": info.get("fiftyTwoWeekHigh"),
            "52w_low": info.get("fiftyTwoWeekLow"),
            "sector": info.get("sector", ""),
            "1y_return_pct": _calc_period_return(hist) if not hist.empty else None,
            "fetched_at": datetime.utcnow().isoformat(),
        }
        _cache_set(cache_key, result)
        return result
    except Exception as e:
        print(f"[market_data] ERROR fetching {ticker}: {repr(e)}")
        return {"ticker": ticker.upper(), "error": str(e)}


def get_multiple_stocks(tickers, country="Other"):
    results = []
    for ticker in tickers:
        data = get_stock_data(ticker, country)
        if data:
            results.append(data)
        time.sleep(0.3)  # small delay to avoid rate limiting
    return results


def get_gold_price(country="Other"):
    """Live gold price. Returns INR price for India, USD for USA."""
    if not YFINANCE_AVAILABLE:
        return {"error": "yfinance not installed"}
    cached = _cache_get(f"gold_{country}")
    if cached:
        return cached
    try:
        session = _get_session()
        t = yf.Ticker("GC=F", session=session)
        hist = t.history(period="1mo")
        if hist.empty:
            print("[market_data] Gold history empty")
            return {"error": "Gold data unavailable right now. Please try refreshing."}

        price_usd = round(float(hist["Close"].iloc[-1]), 2)

        if country == "India":
            usd_inr = get_usd_to_inr()
            # Gold futures are per troy ounce. 1 troy ounce = 31.1035 grams
            # Price per gram in INR
            price_per_gram_inr = round((price_usd * usd_inr) / 31.1035, 2)
            result = {
                "asset": "Gold (per gram, INR)",
                "current_price": price_per_gram_inr,
                "current_price_usd_per_oz": price_usd,
                "usd_inr_rate": usd_inr,
                "currency": "INR",
                "1mo_return_pct": _calc_period_return(hist),
                "fetched_at": datetime.utcnow().isoformat(),
            }
        else:
            result = {
                "asset": "Gold (per troy ounce, USD)",
                "current_price": price_usd,
                "currency": "USD",
                "1mo_return_pct": _calc_period_return(hist),
                "fetched_at": datetime.utcnow().isoformat(),
            }
        _cache_set(f"gold_{country}", result)
        return result
    except Exception as e:
        print(f"[market_data] ERROR fetching gold: {repr(e)}")
        return {"error": str(e)}


def get_index_snapshot(country):
    if not YFINANCE_AVAILABLE:
        return {"error": "yfinance not installed", "index": country}
    index_map = {
        "India":         ("^NSEI",  "NIFTY 50"),
        "United States": ("^GSPC",  "S&P 500"),
    }
    ticker, name = index_map.get(country, ("^GSPC", "S&P 500"))
    cache_key = f"index_{ticker}"
    cached = _cache_get(cache_key)
    if cached:
        return cached
    try:
        session = _get_session()
        t = yf.Ticker(ticker, session=session)
        hist = t.history(period="3mo")
        if hist.empty:
            return {"error": "No data", "index": name}
        result = {
            "index": name,
            "current_level": round(float(hist["Close"].iloc[-1]), 2),
            "3mo_return_pct": _calc_period_return(hist),
            "fetched_at": datetime.utcnow().isoformat(),
        }
        _cache_set(cache_key, result)
        return result
    except Exception as e:
        print(f"[market_data] ERROR fetching index {ticker}: {repr(e)}")
        return {"error": str(e), "index": name}


# AMFI mutual funds (India only)
AMFI_NAV_URL = "https://www.amfiindia.com/spreadsheets/NAVAll.txt"
DEFAULT_MF_SEARCH_TERMS = ["Nifty 50 Index", "ELSS", "Liquid Fund"]


def _fetch_amfi_raw():
    cached = _cache_get("amfi_raw")
    if cached:
        return cached
    resp = requests.get(AMFI_NAV_URL, timeout=20, headers=HEADERS)
    resp.raise_for_status()
    text = resp.text
    _cache_set("amfi_raw", text)
    return text


def search_mutual_funds(query, limit=3):
    try:
        raw = _fetch_amfi_raw()
    except Exception as e:
        return [{"error": f"Could not reach AMFI: {str(e)}"}]
    results = []
    fund_house = None
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        if ";" not in line:
            fund_house = line
            continue
        parts = line.split(";")
        if len(parts) < 6:
            continue
        scheme_code, _, _, scheme_name, nav, nav_date = parts[:6]
        if query.lower() in scheme_name.lower():
            try:
                nav_value = float(nav)
            except ValueError:
                continue
            results.append({
                "scheme_code": scheme_code,
                "scheme_name": scheme_name,
                "fund_house": fund_house,
                "nav": nav_value,
                "nav_date": nav_date,
                "currency": "INR",
                "source": "AMFI (official, updated daily)",
            })
            if len(results) >= limit:
                break
    return results


def get_mutual_fund_candidates(search_terms=None, per_term_limit=2):
    terms = search_terms or DEFAULT_MF_SEARCH_TERMS
    all_results = []
    for term in terms:
        matches = search_mutual_funds(term, limit=per_term_limit)
        all_results.extend([m for m in matches if not m.get("error")])
    return all_results


def get_macro_context(country):
    index_snapshot = get_index_snapshot(country)
    ret = index_snapshot.get("3mo_return_pct") if index_snapshot else None
    trend = "rising" if (ret and ret > 0) else "falling or flat"
    return {
        "country": country,
        "market_trend_3mo": trend,
        "index_snapshot": index_snapshot,
    }


# India: NSE large caps (priced in INR)
# USA: NYSE/NASDAQ large caps (priced in USD)
DEFAULT_TICKER_UNIVERSE = {
    "India":         ["RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ITC.NS", "LT.NS"],
    "United States": ["AAPL", "MSFT", "GOOGL", "AMZN", "JNJ", "VOO"],
}


def get_candidate_universe(country):
    return DEFAULT_TICKER_UNIVERSE.get(country, DEFAULT_TICKER_UNIVERSE["United States"])
