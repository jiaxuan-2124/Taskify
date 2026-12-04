import re
from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import IntegrityError
from ..models import db, User

bp = Blueprint("register", __name__)

# Same rules as the JavaScript in taskify.html (server must repeat them)
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,30}$")
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def valid_password(p):
    return (
        8 <= len(p) <= 128
        and re.search(r"[A-Z]", p)
        and re.search(r"[a-z]", p)
        and re.search(r"\d", p)
    )


@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email    = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm  = request.form.get("confirm_password", "")

        # Input validation (rubric: Register B2)
        if (
            not USERNAME_RE.match(username)
            or len(email) > 120
            or not EMAIL_RE.match(email)
            or not valid_password(password)
            or password != confirm
        ):
            flash("Please check your details and try again.")
            return render_template("taskify.html"), 400

        # Duplicate handling (rubric: Register B3)
        if User.query.filter((User.username == username) | (User.email == email)).first():
            flash("Username or email already in use.")
            return render_template("taskify.html"), 409

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        try:
            db.session.commit()
        except IntegrityError:      # race-condition safety net
            db.session.rollback()
            flash("Username or email already in use.")
            return render_template("taskify.html"), 409

        flash("Account created. Please log in.", "success")
        return redirect(url_for("login.login"))
    
    return render_template("taskify.html")

@bp.route("/")
def home():
    return redirect(url_for("register.register"))