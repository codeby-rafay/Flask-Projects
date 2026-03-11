import os
import json
from flask import Flask, request
import firebase_admin
from firebase_admin import credentials, firestore
from flask_cors import CORS  # optional for RN fetch

app = Flask(__name__)
CORS(app)  # allow cross-origin requests if needed

# ---------- Firebase Admin ----------
db = None
sa_json = os.getenv("SA_JSON")  # Koyeb environment variable
if sa_json:
    cred = credentials.Certificate(json.loads(sa_json))
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    print("✅ Firebase initialized")
else:
    print("❌ SA_JSON not found. Firebase not initialized")

# ---------- Routes ----------
@app.route("/add_bpm", methods=["POST"])
def add_bpm():
    """
    Receives JSON: { "uid": "USER_UID", "bpm": 78 }
    Saves to Firestore under /users/{uid}/heart_rate_records
    """
    try:
        data = request.get_json()
        uid = data.get("uid")
        bpm = data.get("bpm")
        if not uid or bpm is None:
            return {"error": "uid and bpm required"}, 400

        db.collection("users").document(uid)\
          .collection("heart_rate_records").add({
              "bpm": int(bpm),
              "timestamp": firestore.SERVER_TIMESTAMP
          })

        print(f"Saved BPM {bpm} for UID {uid}")
        return {"message": f"BPM {bpm} saved for user {uid}"}, 200
    except Exception as e:
        return {"error": str(e)}, 500

@app.route("/health", methods=["GET"])
def health():
    return "ok", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
