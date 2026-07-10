"""
models.py
Lightweight JSON-backed "models" for Users, Sessions, Profiles, and Portfolios.
For a hackathon/portfolio project this avoids needing a full database server,
while keeping the data access pattern clean enough to swap in SQLAlchemy later.
"""

from utils import read_json, write_json, now_iso

USERS_FILE = "users.json"
SESSIONS_FILE = "sessions.json"
PROFILES_FILE = "profiles.json"
PORTFOLIOS_FILE = "portfolios.json"


# ---------- USERS ----------

def get_users():
    return read_json(USERS_FILE)


def save_users(users):
    write_json(USERS_FILE, users)


def get_user_by_email(email):
    users = get_users()
    return users.get(email.lower())


def create_user(email, password_hash, name):
    users = get_users()
    email = email.lower()
    users[email] = {
        "email": email,
        "name": name,
        "password_hash": password_hash,
        "created_at": now_iso(),
        "failed_login_attempts": 0,
        "locked_until": None,
    }
    save_users(users)
    return users[email]


def update_user(email, fields):
    users = get_users()
    email = email.lower()
    if email not in users:
        return None
    users[email].update(fields)
    save_users(users)
    return users[email]


# ---------- SESSIONS ----------

def get_sessions():
    return read_json(SESSIONS_FILE)


def save_sessions(sessions):
    write_json(SESSIONS_FILE, sessions)


def create_session(token, email):
    sessions = get_sessions()
    sessions[token] = {"email": email, "created_at": now_iso()}
    save_sessions(sessions)


def get_session(token):
    return get_sessions().get(token)


def delete_session(token):
    sessions = get_sessions()
    if token in sessions:
        del sessions[token]
        save_sessions(sessions)


# ---------- FINANCIAL PROFILES (questionnaire answers) ----------

def get_profiles():
    return read_json(PROFILES_FILE)


def save_profile(email, profile_data):
    profiles = get_profiles()
    email = email.lower()
    profile_data["updated_at"] = now_iso()
    profiles[email] = profile_data
    write_json(PROFILES_FILE, profiles)
    return profile_data


def get_profile(email):
    return get_profiles().get(email.lower())


# ---------- PORTFOLIOS (generated recommendations, saved for history) ----------

def get_portfolios():
    return read_json(PORTFOLIOS_FILE)


def save_portfolio(email, portfolio_data):
    portfolios = get_portfolios()
    email = email.lower()
    history = portfolios.get(email, [])
    portfolio_data["generated_at"] = now_iso()
    history.append(portfolio_data)
    portfolios[email] = history[-10:]  # keep last 10 generations
    write_json(PORTFOLIOS_FILE, portfolios)
    return portfolio_data


def get_latest_portfolio(email):
    history = get_portfolios().get(email.lower(), [])
    return history[-1] if history else None
