from flask import Flask, request, jsonify, render_template
import os
import hmac

from validators import validate_answer

app = Flask(__name__)

API_KEY = os.environ.get(
    "VALIDATOR_API_KEY",
    "dev-secret"
)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/validate", methods=["POST"])
def validate():

    received_key = request.headers.get("X-API-Key", "")

    if not hmac.compare_digest(received_key, API_KEY):

        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400
    
    required_fields = [
        "question_type",
        "correct_answer",
        "student_answer"
    ]

    if not all(
        field in data
        for field in required_fields
    ):
        return jsonify({"error": "Missing required fields"}), 400
    
    try:

        result = validate_answer(
            data["question_type"],
            data["correct_answer"],
            data["student_answer"]
        )

        score = 1 if result else 0

        return jsonify({"is_correct": result, "score": score})
    
    except (ValueError, TypeError) as error:

        return jsonify({"error": str(error)}), 400

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )