from flask import Flask
from flask_wtf import CSRFProtect
from config import Config
from .models import db

csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    csrf.init_app(app)

    from .routes.register import bp as register_bp
    from .routes.login import bp as login_bp
    from .routes.dashboard import bp as dashboard_bp
    app.register_blueprint(register_bp)
    app.register_blueprint(login_bp)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        db.create_all()

    return app