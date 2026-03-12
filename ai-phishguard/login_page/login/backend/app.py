from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token

from backend.model import init_db
from backend.auth import create_user, get_user, verify_password




app = Flask(__name__)
CORS(app)

app.config["JWT_SECRET_KEY"] = "CHANGE_THIS_SECRET_KEY"
jwt = JWTManager(app)

init_db()

# ---------- SIGNUP ----------
@app.route("/api/signup", methods=["POST"])
def signup():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Missing fields"}), 400

    try:
        create_user(email, password)
        return jsonify({"message": "Signup successful"}), 201
    except:
        return jsonify({"error": "User already exists"}), 409


# ---------- LOGIN ----------
@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    user = get_user(email)
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    if not verify_password(password, user["password"]):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=email)
    return jsonify({"token": token}), 200


# ---------- HEALTH ----------
@app.route("/api/health")
def health():
    return jsonify({"status": "OK"}), 200


if __name__ == "__main__":
    app.run(debug=False)
