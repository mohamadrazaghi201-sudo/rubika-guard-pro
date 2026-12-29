import os
import logging
from flask import Flask

app = Flask(__name__)

TOKEN = os.getenv("BOT_TOKEN")

@app.route("/")
def home():
    return "Rubika Guard Pro is running!"

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 3000))
    )
