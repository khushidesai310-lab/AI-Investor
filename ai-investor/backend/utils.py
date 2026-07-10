"""
utils.py
Shared helper functions: JSON storage, password strength checking, session tokens.
"""

import json
import os
import re
import secrets
from datetime import datetime

DATA_DIR = os.path.dirname(os.path.abspath(__file__))


def read_json(filename):
    """Read a JSON file from the backend directory. Returns {} if missing/empty."""
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        return {}
    with open(path, "r") as f:
        content = f.read().strip()
        if not content:
            return {}
        return json.loads(content)


def write_json(filename, data):
    """Write a dict to a JSON file in the backend directory."""
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w") as f:
        json.dump(data, f, indent=2, default=str)


def generate_token():
    """Generate a cryptographically secure random session token."""
    return secrets.token_hex(32)


def is_strong_password(password):
    """
    Enforce a strong password policy:
      - at least 10 characters
      - at least one uppercase letter
      - at least one lowercase letter
      - at least one digit
      - at least one special character
      - not a common/weak password
    Returns (bool_is_valid, message)
    """
    if len(password) < 10:
        return False, "Password must be at least 10 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one number."
    if not re.search(r"[!@#$%^&*()_\-+=\[\]{};:'\",.<>/?\\|`~]", password):
        return False, "Password must contain at least one special character."

    common_weak = {
        "password", "password1", "12345678", "qwertyuiop",
        "letmein123", "iloveyou1", "admin12345"
    }
    if password.lower() in common_weak:
        return False, "This password is too common. Choose something more unique."

    return True, "Strong password."


def is_valid_email(email):
    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return re.match(pattern, email) is not None


def now_iso():
    return datetime.utcnow().isoformat()
