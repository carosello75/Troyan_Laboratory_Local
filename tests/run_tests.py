"""Run a simple local HTTP server to test the benign downloader without external network."""
import http.server
import os
import socketserver
import threading
import time
import tempfile

from benign_generator import safe_generate


def start_server(directory, port):
    handler = http.server.SimpleHTTPRequestHandler
    os.chdir(directory)
    httpd = socketserver.TCPServer(("", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd


def test_download():
    tmp = tempfile.mkdtemp()
    front_file = os.path.join(tmp, "front.txt")
    back_file = os.path.join(tmp, "back.txt")
    with open(front_file, "w") as f:
        f.write("Hello front")
    with open(back_file, "w") as f:
        f.write("Hello back")

    port = 8001
    server = start_server(tmp, port)
    time.sleep(0.2)

    front_url = f"http://127.0.0.1:{port}/front.txt"
    back_url = f"http://127.0.0.1:{port}/back.txt"

    result = safe_generate(front_url, back_url, name="testrun", zip_output=False, consent=True)
    assert os.path.exists(result["front"]) and os.path.getsize(result["front"]) > 0
    assert os.path.exists(result["back"]) and os.path.getsize(result["back"]) > 0

    print("Test passed. Downloaded files:", result)

    server.shutdown()


if __name__ == "__main__":
    test_download()
