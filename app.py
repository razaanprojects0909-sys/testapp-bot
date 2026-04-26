from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

TOKEN = os.environ.get("8307986106:AAFLb-Xer0w6JrGwSfbjS5f795ifuOlt2So")
CHAT_ID = "-1003395267420"

@app.route("/send", methods=["POST"])
def send():
    data = request.json
    message = data.get("message")

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": message
    })

    return jsonify({"status": "sent"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))