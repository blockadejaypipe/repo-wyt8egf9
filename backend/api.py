"""Flask API for the Campus AI Agent."""

import sys
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from backend.agent import Agent
from backend.config import APP_NAME, APP_VERSION, OPENAI_API_KEY
from backend.knowledge import (
    SCHEDULE_TEMPLATES,
    TRADING_BASICS,
    TRADING_PLATFORMS,
    UNIVERSITY_TIPS,
    get_risk_warning,
)


def _get_frontend_dist() -> str:
    """Get path to frontend dist directory."""
    if getattr(sys, "frozen", False):
        base_dir = Path(sys._MEIPASS)
    else:
        base_dir = Path(__file__).parent.parent
    dist = base_dir / "frontend" / "dist"
    return str(dist) if dist.exists() else ""


_frontend_dist = _get_frontend_dist()

app = Flask(__name__, static_folder=_frontend_dist or None, static_url_path="")
CORS(app)

agent = Agent()


@app.route("/api/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({
        "status": "ok",
        "app": APP_NAME,
        "version": APP_VERSION,
        "ai_enabled": bool(OPENAI_API_KEY),
    })


@app.route("/api/chat", methods=["POST"])
def chat():
    """Handle chat messages."""
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "Missing 'message' field"}), 400

    user_message = data["message"].strip()
    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    response = agent.chat(user_message)
    return jsonify({
        "response": response,
        "ai_mode": "openai" if agent.openai_available else "knowledge_base",
    })


@app.route("/api/history", methods=["GET"])
def get_history():
    """Get conversation history."""
    return jsonify({"history": agent.get_history()})


@app.route("/api/history", methods=["DELETE"])
def clear_history():
    """Clear conversation history."""
    agent.clear_history()
    return jsonify({"status": "cleared"})


@app.route("/api/knowledge/categories", methods=["GET"])
def get_categories():
    """Get available knowledge categories."""
    return jsonify({
        "university": list(UNIVERSITY_TIPS.keys()),
        "trading": list(TRADING_BASICS.keys()),
        "platforms": list(TRADING_PLATFORMS.keys()),
    })


@app.route("/api/knowledge/university", methods=["GET"])
def get_university_tips():
    """Get university tips data."""
    return jsonify({
        "tips": UNIVERSITY_TIPS,
        "schedules": SCHEDULE_TEMPLATES,
    })


@app.route("/api/knowledge/trading", methods=["GET"])
def get_trading_info():
    """Get trading information."""
    return jsonify({
        "platforms": TRADING_PLATFORMS,
        "basics": TRADING_BASICS,
        "risk_warning": get_risk_warning(),
    })


@app.route("/")
def serve_index():
    """Serve the frontend index.html."""
    if _frontend_dist:
        return send_from_directory(_frontend_dist, "index.html")
    return "<h1>Frontend not built. Run: cd frontend && npm run build</h1>", 404


@app.route("/<path:path>")
def serve_static_files(path):
    """Serve frontend static files, fallback to index.html for SPA routing."""
    if _frontend_dist:
        file_path = Path(_frontend_dist) / path
        if file_path.exists():
            return send_from_directory(_frontend_dist, path)
        return send_from_directory(_frontend_dist, "index.html")
    return "", 404


def create_app() -> Flask:
    """Create and configure the Flask application."""
    return app
