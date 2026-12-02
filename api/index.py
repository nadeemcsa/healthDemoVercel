
# api/index.py

from http.server import BaseHTTPRequestHandler
import json

from server import get_status, process_request
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Python server is running on Vercel"})

class handler(BaseHTTPRequestHandler):

    def send_json(self, status_code, data):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps(data).encode("utf-8")
        )

    def do_GET(self):
        result = get_status()
        self.send_json(200, result)

    def do_POST(self):
        content_length = int(
            self.headers.get("Content-Length", 0)
        )

        body = self.rfile.read(content_length)
        data = json.loads(body.decode("utf-8"))

        result = process_request(data)
        self.send_json(200, result)
