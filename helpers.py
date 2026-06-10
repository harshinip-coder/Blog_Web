from datetime import datetime
from flask import flash, redirect, url_for


# -----------------------------
# Format date helper
# -----------------------------
def format_datetime(value, format="%d-%m-%Y %H:%M"):
    """Convert datetime to readable string"""
    if value is None:
        return ""
    return value.strftime(format)


# -----------------------------
# Flash message helper
# -----------------------------
def show_message(message, category="info"):
    """Shortcut for flashing messages"""
    flash(message, category)


# -----------------------------
# Safe redirect helper
# -----------------------------
def redirect_to(endpoint, **values):
    """Safe redirect wrapper"""
    return redirect(url_for(endpoint, **values))


# -----------------------------
# Current timestamp helper
# -----------------------------
def current_time():
    """Return current UTC time"""
    return datetime.utcnow()