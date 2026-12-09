from flask import (Blueprint, flash, redirect, render_template, request,
                   session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash
from ..auth import is_safe_next
from ..models import User

bp = Blueprint("login", __name__)

# Used when the username does not exist, so the response time is the same
# as for a wrong password (prevents user enumeration by timing).
DUMMY_HASH = generate_password_hash("dummy-password-for-timing")

GENERIC_ERROR = "Invalid username/email or password."  # same message for every failure


@bp.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("dashboard.dashboard"))

    if request.method == "POST":
        identifier = request.form.get("identifier", "").strip()
        password = request.form.get("password", "")

        user = None
        if identifier and len(identifier) <= 120 and len(password) <= 128:
            # SQLAlchemy ORM -> parameterized query (A05)
            user = User.query.filter(
                (User.username == identifier) | (User.email == identifier.lower())
            ).first()

        if user is not None:
            ok = user.check_password(password)
        else:
            check_password_hash(DUMMY_HASH, password)
            ok = False

        if not ok:
            flash(GENERIC_ERROR, "error")
            return render_template("login.html", identifier=identifier), 401

        # A07: new session on login (prevents session fixation)
        session.clear()
        session["user_id"] = user.user_id
        session.permanent = True  # expires after PERMANENT_SESSION_LIFETIME

        next_url = request.args.get("next")
        return redirect(next_url if is_safe_next(next_url) else url_for("dashboard.dashboard"))

    return render_template("login.html", identifier="")


# POST + CSRF token, so another site cannot log the user out
@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()  # A07: invalidate the session
    flash("You have been logged out.", "success")
    return redirect(url_for("login.login"))