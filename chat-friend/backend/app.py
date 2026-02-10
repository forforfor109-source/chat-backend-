from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import config

app = Flask(__name__)
CORS(app)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(force=True)
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "No message provided"}), 400

        payload = {
            "inputs": f"{config.SYSTEM_PROMPT}\n\nUser: {user_message}\nFriend:",
            "parameters": {
                "max_new_tokens": 250,
                "temperature": 0.8,
                "top_p": 0.9,
                "return_full_text": False
            }
        }

        headers = {
            "Authorization": f"Bearer {config.HF_TOKEN}",
            "Content-Type": "application/json"
        }

        response = requests.post(
            config.HF_API_URL,
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code != 200:
            return jsonify({
                "error": "Model request failed",
                "details": response.text
            }), 500

        result = response.json()
        reply = result[0].get("generated_text", "").strip()

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
