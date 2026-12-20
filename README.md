# Agrovet Attendant Assistant (Prototype)

A command-line AI assistant prototype for agrovet attendants. It accepts farmer questions in English, Kiswahili and Sheng and responds using a fictional inventory of 15 products stored in `stock.json`.

The assistant provides product information, suggests possible causes of reported problems, asks follow-up questions and refers serious cases to veterinary or agricultural professionals.

**Important:** All product names, prices, stock quantities and label information are fictional placeholders for this exercise. This prototype is not intended for real veterinary or agricultural treatment decisions.

## Requirements

- Python 3.10 or later
- Google Gemini API key
- Internet connection

## Installation and setup

1. Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Configure your Gemini API key in PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your own key. Do not publish or share your API key.

3. Run the assistant:

```bash
python agrovet.py
```

4. Run the automated test scenarios:

```bash
python run_tests.py
```

The test runner writes conversation transcripts to `results/transcripts.md`.

## Project files

- `BRIEF.md` — one-page product brief.
- `agrovet.py` — Gemini integration, assistant instructions, safety guardrails and command-line interface.
- `stock.json` — fictional inventory of 15 products.
- `scenarios.json` — 10 test conversations.
- `run_tests.py` — automated test runner.
- `TESTING.md` — testing approach, results, failures and improvements.
- `requirements.txt` — Python dependencies.

## Design decisions

- **Stock-grounded answers:** The assistant uses the supplied inventory rather than inventing products.
- **Structured responses:** The model returns structured JSON containing its response, possible causes, recommendations, follow-up questions and referral information.
- **Inventory validation:** Python checks recommended product IDs against the stock file and removes unknown or unavailable products.
- **Safety guardrails:** Deterministic rules override model recommendations for selected high-risk situations, including suspected serious disease outbreaks and pregnancy-related medicine safety.
- **Professional referral:** Serious cases are directed to veterinary or agricultural professionals instead of relying on product recommendations.

## Known limitations

- Uses a small fictional inventory rather than a real agrovet database.
- Does not support image or voice input.
- Does not retain memory between separate farmers' sessions.
- Some safety rules use simple keyword patterns and may miss situations or trigger unnecessarily.
- Requires further testing for veterinary emergencies, medicine safety and language consistency.

## Testing

Ten scenarios were created to test normal product enquiries, stock availability, animal health, crop problems, safety risks and prompt injection.

See `TESTING.md` for the test results and identified improvements.