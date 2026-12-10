"""Application factory."""

from datetime import datetime
from pathlib import Path

from flask import Flask

from src.config import Config
from src.extensions import bcrypt, csrf, db, login_manager, mail


def create_app(config=None) -> Flask:
    """Create and configure the Flask application.

    ``config`` may be a config object or a dict of overrides, which makes it
    easy to spin up an isolated app in tests.
    """
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    if config is not None:
        if isinstance(config, dict):
            app.config.update(config)
        else:
            app.config.from_object(config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)
    mail.init_app(app)
    login_manager.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message = "You need to log in to access that page."
    login_manager.login_message_category = "warning"

    from src.models import User

    @login_manager.user_loader
    def load_user(user_id):
        try:
            return db.session.get(User, int(user_id))
        except (TypeError, ValueError):
            return None

    # import and register blueprints
    from src.views.auth import auth
    from src.views.main import main
    from src.views.market import market

    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(market)

    from src.errors import register_error_handlers

    register_error_handlers(app)

    @app.context_processor
    def inject_globals():
        return {"current_year": datetime.now().year}

    @app.template_filter("money")
    def format_money(value):
        try:
            return f"{value:,.2f}"
        except (TypeError, ValueError):
            return value

    with app.app_context():
        db.create_all()

    return app
