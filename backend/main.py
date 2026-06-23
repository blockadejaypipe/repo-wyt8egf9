"""Main entry point - launches pywebview with Flask backend."""

import os
import threading
import time

import webview

from backend.api import create_app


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

    # Wait briefly for Flask to start
    time.sleep(0.5)

    # Always use Flask HTTP URL (Flask serves both API and frontend static files)
    url = f"http://127.0.0.1:{port}"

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
