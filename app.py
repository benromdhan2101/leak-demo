from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    # ❌ Vulnerability: exposing environment variable to the user
    secret = os.getenv("DATABASE_PASSWORD", "No secret found")
    return f"Leaked secret: {secret}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)