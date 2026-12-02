from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import json
from datetime import datetime

app = Flask(__name__)
CORS(app)

DATA_FILE = os.path.join(os.path.dirname(__file__), "submissions.json")

def load_submissions():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_submission(entry):
    data = load_submissions()
    data.append(entry)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

@app.route("/", methods=["GET"])
def health():
    return jsonify({
        "status": "running",
        "service": "Flask Backend API",
        "endpoints": ["/api", "/submit"]
    }), 200

@app.route("/api", methods=["GET"])
def get_submissions():
    return jsonify(load_submissions()), 200

@app.route("/submit", methods=["POST"])
def submit_form():
    payload = request.get_json(silent=True) or request.form.to_dict()
    name = (payload.get("name") or "").strip()
    email = (payload.get("email") or "").strip()
    course = (payload.get("course") or "").strip()
    message = (payload.get("message") or "").strip()

    if not name or not email:
        return jsonify({
            "success": False,
            "error": "Name and Email are required fields."
        }), 400

    entry = {
        "name": name,
        "email": email,
        "course": course or "DevOps",
        "message": message,
        "submitted_at": datetime.utcnow().isoformat() + "Z"
    }
    save_submission(entry)

    return jsonify({
        "success": True,
        "message": "Data submitted successfully",
        "data": entry
    }), 201

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
