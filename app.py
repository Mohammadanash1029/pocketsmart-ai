import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from recommender import get_recommendation

load_dotenv()
app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", "change-this-for-production")

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/api/recommend")
def recommend():
    data = request.get_json(silent=True) or {}
    budget = data.get("budget")
    category = (data.get("category") or "").strip()
    requirements = (data.get("requirements") or "").strip()

    try:
        budget = float(budget)
        if budget <= 0:
            raise ValueError
    except (TypeError, ValueError):
        return jsonify({"error": "Please enter a valid budget greater than zero."}), 400

    allowed = {
        "Electronics", "Home & Interiors", "Food & Dining",
        "Travel", "Events", "Jewellery", "Other"
    }
    if category not in allowed:
        return jsonify({"error": "Please select a valid category."}), 400
    if not requirements:
        return jsonify({"error": "Please describe what you need."}), 400
    if len(requirements) > 1000:
        return jsonify({"error": "Please keep your requirements under 1,000 characters."}), 400

    result = get_recommendation(budget, category, requirements)
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "5000")), debug=os.getenv("FLASK_DEBUG") == "1")
