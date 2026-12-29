"""Minimal Flask service: welcome endpoint and deployment health check."""

from flask import Flask, jsonify

WELCOME_MESSAGE = "Hello from Flask!"
NAME = "邓亚州"
DEFAULT_PORT = 8003


def create_app() -> Flask:
    """Create and configure the Flask application."""
    application = Flask(__name__)

    @application.get("/")
    def index():
        return jsonify(message=WELCOME_MESSAGE)

    @application.get("/health")
    def health():
        return jsonify(status="ok")

    @application.get("/name")
    def name():
        return jsonify(name=NAME)

    return application


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=DEFAULT_PORT)
