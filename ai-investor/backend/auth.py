"""
auth.py
Handles signup, login, logout, and session verification.

Security measures:
 - Passwords are never stored in plain text — hashed with werkzeug's
   PBKDF2-SHA256 (salted, industry standard for non-bcrypt environments).
 - Strong password policy enforced via utils.is_strong_password.
 - Account lockout after repeated failed login attempts (basic brute-force defense).
 - Random 64-char hex session tokens (secrets.token_hex), not guessable.
 - Email format validation.
"""

from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash

from utils import is_strong_password, is_valid_email, generate_token
import models

MAX_FAILED_ATTEMPTS = 5
LOCKOUT_MINUTES = 15


def signup(email, password, confirm_password, name):
    if not email or not password or not name:
        return {"success": False, "error": "All fields are required."}

    if not is_valid_email(email):
        return {"success": False, "error": "Please enter a valid email address."}

    if password != confirm_password:
        return {"success": False, "error": "Passwords do not match."}

    valid, message = is_strong_password(password)
    if not valid:
        return {"success": False, "error": message}

    if models.get_user_by_email(email):
        return {"success": False, "error": "An account with this email already exists."}

    password_hash = generate_password_hash(password, method="pbkdf2:sha256", salt_length=16)
    user = models.create_user(email, password_hash, name)

    token = generate_token()
    models.create_session(token, user["email"])

    return {
        "success": True,
        "token": token,
        "user": {"email": user["email"], "name": user["name"]},
    }


def login(email, password):
    if not email or not password:
        return {"success": False, "error": "Email and password are required."}

    user = models.get_user_by_email(email)
    if not user:
        # Same generic error as wrong password, to avoid leaking which emails exist
        return {"success": False, "error": "Invalid email or password."}

    # Check lockout
    locked_until = user.get("locked_until")
    if locked_until:
        locked_until_dt = datetime.fromisoformat(locked_until)
        if datetime.utcnow() < locked_until_dt:
            minutes_left = int((locked_until_dt - datetime.utcnow()).total_seconds() / 60) + 1
            return {
                "success": False,
                "error": f"Account temporarily locked due to failed attempts. Try again in {minutes_left} minute(s).",
            }

    if not check_password_hash(user["password_hash"], password):
        attempts = user.get("failed_login_attempts", 0) + 1
        fields = {"failed_login_attempts": attempts}
        if attempts >= MAX_FAILED_ATTEMPTS:
            fields["locked_until"] = (datetime.utcnow() + timedelta(minutes=LOCKOUT_MINUTES)).isoformat()
            fields["failed_login_attempts"] = 0
            models.update_user(email, fields)
            return {
                "success": False,
                "error": f"Too many failed attempts. Account locked for {LOCKOUT_MINUTES} minutes.",
            }
        models.update_user(email, fields)
        return {"success": False, "error": "Invalid email or password."}

    # Successful login — reset failed attempts
    models.update_user(email, {"failed_login_attempts": 0, "locked_until": None})

    token = generate_token()
    models.create_session(token, user["email"])

    return {
        "success": True,
        "token": token,
        "user": {"email": user["email"], "name": user["name"]},
    }


def logout(token):
    models.delete_session(token)
    return {"success": True}


def get_user_from_token(token):
    """Returns the user dict if the session token is valid, else None."""
    if not token:
        return None
    session = models.get_session(token)
    if not session:
        return None
    return models.get_user_by_email(session["email"])
