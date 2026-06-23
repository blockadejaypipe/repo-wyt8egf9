"""Main entry point - launches pywebview with Flask backend."""

import os
import sys
import threading
from pathlib import Path

import webview

from backend.api import create_app


def get_frontend_path() -> str:
    """Get the path to the frontend dist directory."""
    # When running from PyInstaller bundle
    if getattr(sys, "frozen", False):
        base_dir = Path(sys._MEIPASS)
    else:
        base_dir = Path(__file__).parent.parent

    frontend_path = base_dir / "frontend" / "dist"
    if not frontend_path.exists():
        # Fallback for development - use the frontend dev server
        return ""
    return str(frontend_path)


def start_flask(app, port: int):
    """Start Flask server in a background thread."""
    app.run(host="127.0.0.1", port=port, debug=False, use_reloader=False)


def main():
    """Launch the Campus AI Agent desktop application."""
    app = create_app()
    port = 5174

    # Start Flask in background thread
    flask_thread = threading.Thread(target=start_flask, args=(app, port), daemon=True)
    flask_thread.start()

    frontend_path = get_frontend_path()

    if frontend_path:
        url = frontend_path + "/index.html"
    else:
        url = os.getenv("FRONTEND_DEV_URL", f"http://127.0.0.1:{port}")

    webview.create_window(
        title="Campus AI Agent - 大学生智能助手",
        url=url,
        width=1000,
        height=700,
        min_size=(800, 600),
        resizable=True,
    )
    webview.start(debug=os.getenv("DEBUG", "").lower() == "true")


if __name__ == "__main__":
    main()
