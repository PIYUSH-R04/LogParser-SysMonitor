import os
from flask import Flask
from .routes import dashboard, upload, viewer

def create_app():
    base_dir = os.path.abspath(os.path.dirname(__file__))
    static_path = os.path.join(base_dir, '..', 'static')
    templates_path = os.path.join(base_dir, 'templates')

    app = Flask(__name__, static_folder=static_path, template_folder=templates_path)

    app.config['UPLOAD_FOLDER'] = os.path.join(base_dir, 'storage', 'uploaded')
    app.config['KEYWORDS_FOLDER'] = os.path.join(base_dir, 'storage', 'keywords')
    app.config['PARSED_FOLDER'] = os.path.join(base_dir, 'storage', 'parsed')
    app.secret_key = 'dev'

    from .routes import dashboard, upload
    app.register_blueprint(dashboard.bp)
    app.register_blueprint(upload.bp)
    app.register_blueprint(viewer.bp)

    return app