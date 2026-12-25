
from flask import Flask, jsonify, request
import random

app = Flask(__name__)

quotes = {
    "motivation": [
        "The secret of getting ahead is getting started.",
        "Great things are done by a series of small things brought together.",
        "Success is the sum of small efforts repeated daily."
    ],
    "growth": [
        "Be not afraid of growing slowly, be afraid only of standing still.",
        "Every experience is an opportunity to learn.",
        "Progress begins when you step outside your comfort zone."
    ],
    "success": [
        "Success is not final; failure is not fatal.",
        "Dream big, start small, but most importantly, start.",
        "Your direction is more important than your speed."
    ],
    "wisdom": [
        "Knowing yourself is the beginning of all wisdom.",
        "The only true wisdom is in knowing you know nothing.",
        "A wise person learns something from everyone."
    ]
}


@app.route("/quote")
def get_quote():
    category = request.args.get("category")

    if category:
        category = category.lower()

        if category not in quotes:
            return jsonify({
                "error": "Category not found",
                "available_categories": list(quotes.keys())
            }), 404

        selected_quote = random.choice(quotes[category])

        return jsonify({
            "category": category,
            "quote": selected_quote
        })

    all_quotes = [
        {"category": category, "quote": quote}
        for category, quote_list in quotes.items()
        for quote in quote_list
    ]

    return jsonify(random.choice(all_quotes))


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
