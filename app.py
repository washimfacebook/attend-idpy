# Staff attendance check. Sends a document photo to the document service on port 8082.
import base64
import os

import requests
from flask import Flask, jsonify, request, send_from_directory

HERE = os.path.dirname(os.path.abspath(__file__))
SERVICE = os.getenv("FACE_SDK_URL", "http://127.0.0.1:8082")

app = Flask(__name__)


@app.get("/")
def home():
    return send_from_directory(os.path.join(HERE, "frontend"), "index.html")


@app.get("/<path:name>")
def assets(name):
    return send_from_directory(os.path.join(HERE, "frontend"), name)


@app.post("/api/verify")
def verify():
    f = request.files.get("image")
    if f is None:
        return jsonify(error="no image"), 400

    payload = {"images": [{"image": base64.b64encode(f.read()).decode()}], "options": {}}
    data = requests.post(f"{SERVICE}/api/v1/documents/process", json=payload, timeout=60).json()
    code = data.get("errorCode")
    # the document service returns the raw engine JSON, so check errorCode yourself
    return jsonify(passed=code == 0, errorCode=code, document=data.get("documentName"))


if __name__ == "__main__":
    app.run(port=8000)
