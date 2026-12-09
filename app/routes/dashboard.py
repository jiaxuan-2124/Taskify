"""TEMPORARY STUB so login/logout/A01 can be tested.
The Display-module teammate replaces this file but keeps the endpoint name
`dashboard.dashboard` and the @login_required decorator."""
from flask import Blueprint, g, render_template_string
from ..auth import login_required

bp = Blueprint("dashboard", __name__)

PAGE = """
<!doctype html><title>Dashboard (stub)</title>
<h1>Dashboard (stub)</h1>
<p>Logged in as {{ user.username }}</p>
<form method="POST" action="{{ url_for('login.logout') }}">
  <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
  <button type="submit">Log out</button>
</form>
"""


@bp.route("/dashboard")
@login_required
def dashboard():
    return render_template_string(PAGE, user=g.user)