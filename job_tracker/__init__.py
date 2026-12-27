from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

load_dotenv()

from .config import DevelopmentConfig, TestingConfig, ProductionConfig

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_name="development"):
    app = Flask(__name__)

    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig,
    }

    app_config_class = config_map.get(config_name, DevelopmentConfig)
    app.config.from_object(app_config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from job_tracker import models

    from job_tracker.routes import main_bp

    app.register_blueprint(main_bp)
    return app