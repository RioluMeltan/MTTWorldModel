"""Manual browser gate runner for the R-26 and R-27 reveal checks.

Run `python tests/browser_r26.py --width 1280 --motion normal`. Set CHROME_PATH if
Chrome is elsewhere. Requires Node 22+ for its built-in WebSocket client.
"""

import argparse
import json
import os
import socket
import subprocess
import tempfile
import threading
import time
from pathlib import Path
from urllib.request import Request, urlopen

import uvicorn

from bbx.ui import create_app


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--budget", type=int, help="Defaults to 4 for A30 and 6 otherwise")
    parser.add_argument("--motion", choices=("normal", "reduce"), default="normal")
    parser.add_argument("--script", choices=("browser_r26.cjs", "browser_r27.cjs", "browser_r56.cjs", "browser_r60.cjs", "browser_a30.cjs"),
                        default="browser_r26.cjs")
    parser.add_argument("--screenshot", type=Path)
    args = parser.parse_args()
    if args.budget is None:
        args.budget = 4 if args.script == "browser_a30.cjs" else 6
    if args.script == "browser_a30.cjs" and args.budget != 4:
        parser.error("A30 follows the four-launch demo preset. Use --budget 4 or omit it.")
    chrome_path = os.environ.get("CHROME_PATH", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(create_app(budget=args.budget), log_level="error"))
        worker = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
        worker.start()
        try:
            while not server.started:
                assert worker.is_alive(), "Local demo server exited"
                time.sleep(.01)
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
                chrome = subprocess.Popen([
                    chrome_path, "--headless=new", "--no-first-run", "--no-default-browser-check",
                    "--disable-extensions", "--enable-unsafe-swiftshader",
                    "--disable-background-timer-throttling", "--disable-renderer-backgrounding",
                    "--remote-allow-origins=*", "--remote-debugging-port=0",
                    f"--window-size={args.width},800", "--user-data-dir=" + profile, "about:blank",
                ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                try:
                    marker = Path(profile) / "DevToolsActivePort"
                    for _ in range(100):
                        if marker.exists():
                            break
                        assert chrome.poll() is None, "Chrome exited before DevTools started"
                        time.sleep(.1)
                    assert marker.exists(), "Chrome DevTools did not start"
                    debug_port = int(marker.read_text().splitlines()[0])
                    page = "/phone" if args.script == "browser_r56.cjs" else "/"
                    url = f"http://127.0.0.1:{port}{page}"
                    request = Request(f"http://127.0.0.1:{debug_port}/json/new?{url}", method="PUT")
                    with urlopen(request, timeout=5) as response:
                        target = json.load(response)
                    script = Path(__file__).with_name(args.script)
                    command = ["node", str(script), target["webSocketDebuggerUrl"],
                               str(args.screenshot or ""), str(args.width), args.motion]
                    probe = subprocess.run(command, text=True, capture_output=True, timeout=120)
                    if probe.returncode:
                        raise RuntimeError(probe.stderr or probe.stdout)
                    print(probe.stdout.strip())
                finally:
                    chrome.terminate()
                    try:
                        chrome.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        chrome.kill()
        finally:
            server.should_exit = True
            worker.join(timeout=5)


if __name__ == "__main__":
    main()
