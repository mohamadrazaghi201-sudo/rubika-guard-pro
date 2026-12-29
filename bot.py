import os
import time
import threading
import requests
from flask import Flask, jsonify

TOKEN = os.getenv("BOT_TOKEN")
API = f"https://botapi.rubika.ir/v3/{TOKEN}"

app = Flask(__name__)

def api(method, data=None):
    response = requests.post(
        f"{API}/{method}",
        json=data or {},
        timeout=30
    )
    response.raise_for_status()
    return response.json()

def handle_update(item):
    update = item.get("update", {})
    if update.get("type") != "NewMessage":
        return

    msg = update.get("new_message", {})
    chat_id = update.get("chat_id")
    text = msg.get("text", "").strip()

    if text in ["/start", "/help"]:
        api("sendMessage", {
            "chat_id": chat_id,
            "text": (
                "🛡️ به Rubika Guard Pro خوش آمدید!\n\n"
                "ربات مدیریت گروه شما آماده آزمایش است.\n"
                "نسخه اولیه"
            )
        })

def polling():
    offset = None

    while True:
        try:
            data = {"limit": 100}
            if offset:
                data["offset_id"] = offset

            result = api("getUpdates", data)

            if result.get("status") == "OK":
                updates = result.get("data", {})
                for item in updates.get("updates", []):
                    handle_update(item)

                offset = updates.get("next_offset_id", offset)

        except Exception as error:
            print("Bot error:", error)

        time.sleep(2)

@app.route("/")
def home():
    return "Rubika Guard Pro is running!"

@app.route("/health")
def health():
    return jsonify({"status": "online"})

if __name__ == "__main__":
    threading.Thread(
        target=polling,
        daemon=True
    ).start()

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 3000))
    )
