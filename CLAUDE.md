# NutriScan Pro — Project Context

## Overview
A professional Indian food nutrition analyser built with Streamlit and the Anthropic Claude API.
Acts as an AI-powered diet specialist with photo scanning, Hindi/English chat, and detailed macro tracking.

## File Structure

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit UI — 6 tabs, dark green theme, all rendering logic |
| `indian_food_db.py` | ~70-item Indian food database with full macros per serving |
| `nutrition_analyzer.py` | Claude API calls: `analyze_image()` (vision) + `analyze_text()` (NLU) |
| `diet_advisor.py` | Pure-Python diet logic: star ratings, health insights, portion recs, alternatives |
| `nutriscan_data.json` | Auto-created JSON persistence file for daily logs |

## Claude API

- **Model**: `claude-sonnet-4-5`
- **Key**: `.env` → `ANTHROPIC_API_KEY`
- **Vision call**: base64-encoded image + DB context in system prompt → structured JSON
- **Text call**: Hindi/English/Hinglish description → structured JSON
- **JSON schema** (both calls):
  ```json
  {
    "foods": [
      {
        "name": "string",
        "quantity": "string",
        "serving_size": "string",
        "calories": number,
        "fat_g": number,
        "protein_g": number,
        "carbs_g": number,
        "fiber_g": number,
        "sugar_g": number
      }
    ],
    "total_calories": number,
    "meal_summary": "string"
  }
  ```

## Star Rating Logic (diet_advisor.py)

Base score = 3. Adjustments:
- fiber ≥ 5g → +1 star ("high fiber")
- fiber 3–4.9g → +0.5 star ("good fiber")
- protein ≥ 10g → +1 star ("high protein")
- protein 6–9.9g → +0.5 star ("decent protein")
- sugar ≥ 15g → -1 star ("very high sugar")
- sugar 8–14.9g → -0.5 star ("high sugar")
- fat ≥ 20g → -1 star ("very high fat")
- fat 12–19.9g → -0.5 star ("high fat")
- calories < 100 → +0.5 star ("low calorie")

Final score clamped to 1–5 stars.

## UI Design

- **Theme**: Dark (#0d1117) with green accents (#2ea043, #3fb950)
- **Sidebar**: daily goal, progress bar, today's log preview
- **6 tabs**: Scan Food | Chat | Browse DB | Daily Log | Diet Specialist | Weekly Report
- **Nutrition table columns**: Food | Quantity | Serving Size | Calories | Fat (g) | Protein (g) | Carbs (g) | Fiber (g) | Total Sugar (g)
- **Charts**: Plotly dark-theme bar chart for weekly report
- **Export**: CSV download in both Daily Log and Weekly Report tabs

## Running the App

```bash
cd nutriscan_pro
pip install -r requirements.txt
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env
streamlit run app.py
```
