"""Reusable access-control check (OWASP A01) and session helpers (A07)."""
from functools import wraps
from urllib.parse import urlparse
from flask import g, make_response, redirect, request, session, url_for
from .models import db, User


def is_safe_next(target):
    """Allow only same-site relative paths, to prevent open redirects."""
    if not target:
        return False
    parts = urlparse(target)
    return not parts.scheme and not parts.netloc and target.startswith("/") and not target.startswith("//")


def login_required(view):
    """Put this under @bp.route on any page that needs a logged-in user.

    The check runs BEFORE the view, so no protected output is produced for
    anonymous users. On success the user is available as g.user.
    """
    @wraps(view)
    def wrapped(*args, **kwargs):
        user_id = session.get("user_id")
        user = db.session.get(User, user_id) if user_id else None
        if user is None:
            session.clear()  # drop stale/invalid session (e.g. deleted user)
            return redirect(url_for("login.login", next=request.path))
        g.user = user
        resp = make_response(view(*args, **kwargs))
        # Stop the browser showing a cached page via the Back button after logout
        resp.headers["Cache-Control"] = "no-store"
        return resp
    return wrapped