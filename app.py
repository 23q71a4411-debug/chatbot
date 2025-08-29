from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

# Load your OpenRouter API key safely (don't hardcode in production!)
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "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")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")

    try:
        # Send request to OpenRouter
        response = requests.post(
            OPENROUTER_URL,
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-4o-mini",   # 🔹 You can change models here
                "messages": [
                    {"role": "system", "content": "You are a helpful chatbot."},
                    {"role": "user", "content": user_message}
                ]
            }
        )

        if response.status_code != 200:
            return jsonify({"response": f"⚠️ API error: {response.text}"}), 500

        data = response.json()
        bot_reply = data["choices"][0]["message"]["content"]

        return jsonify({"response": bot_reply})

    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"response": "⚠️ Server error, check logs."}), 500

if __name__ == "__main__":
    app.run(debug=True)