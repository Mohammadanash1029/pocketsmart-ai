import os

def _local_recommendation(budget, category, requirements):
    # A transparent offline fallback. These are planning estimates, not live prices.
    if budget < 1000:
        split = [("Main requirement", 0.75), ("Keep as reserve", 0.25)]
    elif budget < 10000:
        split = [("Main requirement", 0.70), ("Accessories or add-ons", 0.15), ("Keep as reserve", 0.15)]
    else:
        split = [("Main requirement", 0.65), ("Quality / useful add-ons", 0.20), ("Keep as reserve", 0.15)]

    lines = [
        f"Category: {category}",
        f"Your budget: ₹{budget:,.0f}",
        "",
        "Suggested budget plan:"
    ]
    for label, fraction in split:
        lines.append(f"• {label}: approximately ₹{budget * fraction:,.0f}")
    lines += [
        "",
        "Smart buying tips:",
        "• Compare at least three options before purchasing.",
        "• Check warranty, return policy, delivery charges and reviews.",
        "• Avoid spending your entire budget; keep the reserve for unexpected costs.",
        "",
        "Your requirement:",
        requirements,
        "",
        "Note: These are general planning suggestions, not live product listings or verified market prices."
    ]
    return {"recommendation": "\n".join(lines), "source": "Built-in offline recommendation"}

def get_recommendation(budget, category, requirements):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return _local_recommendation(budget, category, requirements)

    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        prompt = f"""
You are PocketSmart AI, a careful budget and recommendation assistant for users in India.
Currency is Indian Rupees (INR). Do not claim to have checked live prices, stock, ratings,
or shopping links. Do not invent exact product prices. Clearly label any price figures as
rough estimates and advise the user to verify them.

User budget: ₹{budget:,.0f}
Category: {category}
Requirement: {requirements}

Give a practical response with:
1. A short understanding of the user's need.
2. A sensible budget allocation that stays within the budget.
3. Three suitable types of options or approaches, with pros and cons.
4. Ways to save money without compromising important needs.
5. A short final recommendation.
Use clear, beginner-friendly language and Indian context.
"""
        response = client.models.generate_content(model=model, contents=prompt)
        text = getattr(response, "text", None)
        if not text:
            raise RuntimeError("The AI service returned an empty response.")
        return {"recommendation": text, "source": f"Gemini ({model})"}
    except Exception:
        # Keep the app usable if the API key, network, quota or SDK is unavailable.
        return _local_recommendation(budget, category, requirements)
