# PocketSmart AI

**Your Smart Budget & Product Recommendation Assistant**

PocketSmart AI is a beginner-friendly Flask web application that helps users plan spending and explore practical recommendations based on a budget, category and written requirements.

## Features

- Enter a budget in Indian Rupees (₹).
- Choose from Electronics, Home & Interiors, Food & Dining, Travel, Events, Jewellery or Other.
- Describe what you need.
- Generate a recommendation using the Gemini API when configured.
- Use a built-in offline fallback when no Gemini API key is configured or the AI service is unavailable.
- Responsive interface for phones, tablets and desktops.

## Technology

- Python
- Flask
- HTML, CSS and JavaScript
- Google Gemini API (`google-genai`)
- python-dotenv

## Project structure

```text
pocketsmart-ai/
├── app.py
├── recommender.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
└── tests/
    └── test_recommender.py
```

## Run locally (Windows)

1. Install Python 3.10 or newer.
2. Open Command Prompt inside this project folder.
3. Create a virtual environment:

   ```bash
   py -m venv .venv
   ```

4. Activate it:

   ```bash
   .venv\\Scripts\\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Copy `.env.example` to `.env`.
7. Add your Gemini API key to `.env` if you want AI-generated recommendations. Without a key, the built-in offline recommendation mode works.
8. Start the application:

   ```bash
   python app.py
   ```

9. Open `http://127.0.0.1:5000` in your browser.

## Run locally (Linux / macOS)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Then open `http://127.0.0.1:5000`.

## Gemini API setup

1. Create an API key through Google AI Studio.
2. Put the key in your local `.env` file:

   ```env
   GEMINI_API_KEY=your_actual_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```

3. Restart the Flask app.

**Never commit `.env` or publish your API key.** The `.gitignore` file excludes `.env`. Do not paste API keys into screenshots, README files or public GitHub issues.

## Important limitations

- This starter version does not connect to Amazon, Flipkart, IKEA, Swiggy, Zomato or OYO.
- It does not fetch live product prices, stock, ratings or booking availability.
- Any budget breakdown or estimate is guidance only. Verify current prices and terms before purchasing.
- The offline fallback is rule-based and is not a generative AI model.

## API endpoint

`POST /api/recommend`

Example JSON:

```json
{
  "budget": 15000,
  "category": "Electronics",
  "requirements": "I need a laptop for college and Python programming."
}
```

Successful response:

```json
{
  "recommendation": "Recommendation text...",
  "source": "Gemini (gemini-2.5-flash)"
}
```

## Future improvements

- Product comparison with verified retailer data and links.
- User accounts and saved plans.
- Spending history and budget charts.
- More detailed category-specific recommendation logic.
- Automated tests and deployment.

## License

No license has been added yet. Ask the project owner before reusing or distributing this code.
