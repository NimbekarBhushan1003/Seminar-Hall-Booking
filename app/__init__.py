from flask import Flask

def create_app():
    app = Flask(__name__)

    from app.routes import booking_bp
    app.register_blueprint(booking_bp)

    return app
