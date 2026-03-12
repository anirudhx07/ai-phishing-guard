from flask import Flask, request, jsonify
from flask_cors import CORS
from security_engine.analyzer import analyze_input
from model.phishing_rules import analyze_text

app = Flask(__name__)
CORS(app)

@app.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)
    user_input = data.get("text", "").strip()

    if not user_input:
        return jsonify({
            "success": False,
            "error": "No input provided"
        }), 400

    result = analyze_input(user_input)

    return jsonify({
        "success": True,
        **result
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=10000)
