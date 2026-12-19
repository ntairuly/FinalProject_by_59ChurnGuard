"""Start the installed Streamlit app on loopback without online setup."""

import os
import subprocess
import sys
import webbrowser
from http.client import HTTPConnection, HTTPException
from pathlib import Path


HOST = "127.0.0.1"
PORT = 8559
URL = f"http://{HOST}:{PORT}/"
ROOT = Path(__file__).resolve().parent


def open_when_healthy():
    connection = HTTPConnection(HOST, PORT, timeout=3)
    try:
        connection.request("GET", "/_stcore/health")
        response = connection.getresponse()
        healthy = response.status == 200 and response.read().strip() == b"ok"
    except (OSError, HTTPException):
        healthy = False
    finally:
        connection.close()

    if not healthy:
        print(f"Health check failed. Wait for startup, then open {URL} manually.", flush=True)
        return
    print(f"Open {URL}. Keep this window open. Press Ctrl+C to stop.", flush=True)
    try:
        if not webbrowser.open(URL):
            print("Could not open the default browser. Copy the URL above into your browser.")
    except (OSError, webbrowser.Error) as error:
        print(f"Could not open the default browser: {error}. Open the URL above manually.")


def main():
    command = [
        sys.executable, "-u", "-m", "streamlit", "run", "app.py",
        "--server.address", HOST, "--server.port", str(PORT),
        "--server.headless", "true", "--browser.serverAddress", HOST,
        "--server.enableCORS", "true", "--server.enableXsrfProtection", "true",
        "--browser.gatherUsageStats", "false",
    ]
    print("Starting ChurnGuard locally. Press Ctrl+C to stop.", flush=True)
    with subprocess.Popen(
        command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        encoding="utf-8", errors="replace",
        env={**os.environ, "NO_COLOR": "1", "PYTHONIOENCODING": "utf-8"},
    ) as server:
        try:
            browser_requested = False
            for line in server.stdout:
                print(line, end="", flush=True)
                # Only open after our own Streamlit process reports a successful bind.
                if not browser_requested and line.strip() == f"URL: {URL.rstrip('/')}":
                    browser_requested = True
                    open_when_healthy()
            return server.wait()
        except KeyboardInterrupt:
            # The child shares the console and receives Ctrl+C as well.
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.terminate()
            return 0


if __name__ == "__main__":
    sys.exit(main())
