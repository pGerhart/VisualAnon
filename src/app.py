from flask import Flask, render_template
from config import app_config
from .routes import (main as index, visual_anon_form, visual_anon_eval,
                     visual_anon_charts, api)


def format_number(value):
    return f'{value:,}'.replace(',', ' ')


def create_app(env_name):
    """
    Create app
    """

    app = Flask(__name__)
    app.config.from_object(app_config[env_name])

    app.register_blueprint(index)
    app.register_blueprint(visual_anon_form, url_prefix='/forms')
    app.register_blueprint(visual_anon_eval, url_prefix='/eval')
    app.register_blueprint(visual_anon_charts, url_prefix='/charts')
    app.register_blueprint(api, url_prefix='/api')

    app.jinja_env.globals.update(format=format_number)

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404

    return app