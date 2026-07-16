"""Desktop-style launcher for the PDFWork web UI."""

from __future__ import annotations

import os
import threading
import time
import webbrowser

from werkzeug.serving import make_server

from pdfwork.web import create_app


def main() -> int:
    """Run PDFWork as a local desktop app backed by the web UI."""
    host = "127.0.0.1"
    port = 5050
    url = f"http://{host}:{port}"
    app = create_app()
    server = make_server(host, port, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    time.sleep(0.3)
    if os.environ.get("PDFWORK_NO_BROWSER") != "1":
        webbrowser.open(url)
    print(f"PDFWork is running at {url}")
    print("Close this window or press Ctrl+C to stop PDFWork.")

    try:
        while thread.is_alive():
            time.sleep(0.5)
    except KeyboardInterrupt:
        try:
            server.shutdown()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
