import os
from flask import Flask

def create_app(test_config=None):
    # Create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    
    # Default configuration
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'my_app.sqlite'),
    )

    if test_config is None:
        # Load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # Load the test config if passed in
        app.config.from_mapping(test_config)

    # Ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # Register Blueprints
    # from . import auth, blog
    # app.register_blueprint(auth.bp)
    # app.register_blueprint(blog.bp)

    from . import auth
    app.register_blueprint(auth.bp)

    # Add a tiny test route here just to see it work:
    @app.route('/')
    def hello():
        return "Factory is working!"

    return app