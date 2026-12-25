import os
import requests
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

QUOTES_URL = os.getenv(
    "QUOTES_URL",
    "http://localhost:5000/quote"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/quote")
def quote():
    category = request.args.get("category")

    params = {"category": category} if category else None

    try:
        response = requests.get(
            QUOTES_URL,
            params=params,
            timeout=5
        )
        response.raise_for_status()
        return jsonify(response.json())

    except requests.RequestException:
        return jsonify({
            "error": "Could not fetch a quote right now."
        }), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)