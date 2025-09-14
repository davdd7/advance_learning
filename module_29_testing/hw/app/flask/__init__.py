from flask import Flask
import os

from module_29_testing.hw.app.db.models import db
from module_29_testing.hw.app.routes.client_parking import client_parking_bp
from module_29_testing.hw.app.routes.clients import client_bp
from module_29_testing.hw.app.routes.parking import parking_bp


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        SQLALCHEMY_DATABASE_URI='sqlite:///' + os.path.join(app.instance_path, 'parking.db'),
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )

    if test_config is None:
        app.config.from_pyfile(os.path.join(app.instance_path, 'config.py'), silent=True)
    else:
        app.config.from_mapping(test_config)

    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    db.init_app(app)

    app.register_blueprint(client_bp)
    app.register_blueprint(parking_bp)
    app.register_blueprint(client_parking_bp)

    return app

