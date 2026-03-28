"""
Claude API calls for food analysis.
- analyze_image()  : vision-based analysis from photo bytes
- analyze_text()   : natural language input (Hindi / English / Hinglish)
Both return a list of NutritionItem dicts.

Model: claude-sonnet-4-5
"""

import base64
import json
import os
import re

import anthropic
from dotenv import load_dotenv

from indian_food_db import db_summary_for_prompt

load_dotenv()

MODEL = "claude-sonnet-4-5"

NUTRITION_FIELDS = ["name", "quantity", "serving_size", "calories",
                    "fat_g", "protein_g", "carbs_g", "fiber_g", "sugar_g"]

_SYSTEM_BASE = """You are NutriScan Pro, an expert nutrition analyst specialising in Indian cuisine.

You have deep knowledge of Indian foods and their exact macro-nutrition values.
You must ALWAYS respond with ONLY a valid JSON object — no markdown, no explanation, no extra text.

The JSON schema is:
{
  "foods": [
    {
      "name": "string (English food name)",
      "quantity": "string (e.g. '2 rotis', '1 katori', '1 plate')",
      "serving_size": "string (e.g. '30g per piece')",
      "calories": number,
      "fat_g": number,
      "protein_g": number,
      "carbs_g": number,
      "fiber_g": number,
      "sugar_g": number
    }
  ],
  "total_calories": number,
  "meal_summary": "string (one sentence describing the meal)"
}

Rules:
- All numeric fields must be numbers (not strings).
- If quantity > 1 serving, scale ALL numeric values proportionally.
- Use the reference database values when food matches; estimate otherwise.
- If you cannot identify a food, still include it with best-estimate values.
- Respond with ONLY the JSON object.
"""


def _client() -> anthropic.Anthropic:
    import streamlit as st  
    key = os.environ.get("ANTHROPIC_API_KEY") or st.secrets.get("ANTHROPIC_API_KEY")
    if not key:
        raise ValueError("ANTHROPIC_API_KEY not set in .env file")
    return anthropic.Anthropic(api_key=key)


def _parse_response(text: str) -> dict:
    """Extract and parse JSON from Claude's response."""
    text = text.strip()
    # Strip markdown code fences if present
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    # Try to find a JSON object anywhere in the string
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return json.loads(match.group())
    raise ValueError(f"No JSON found in response: {text[:200]}")


def _build_user_prompt_text(description: str, db_context: str) -> str:
    return f"""Reference nutrition database (use these values):
{db_context}

User's food description (may be in Hindi, English, or Hinglish):
"{description}"

Hindi number guide: ek=1, do=2, teen=3, char=4, paanch=5, chheh=6, saat=7, aath=8
Common Hindi food words: roti=roti, dal/daal=lentils, chawal=rice, sabzi=vegetable dish,
katori=small bowl (~150g), plate=full plate, glass=drink glass

Identify all foods mentioned, determine quantities, and return the JSON object."""


def analyze_image(image_bytes: bytes, mime_type: str = "image/jpeg") -> list[dict]:
    """
    Analyse a food photo with Claude Vision.
    Returns list of NutritionItem dicts.
    """
    client = _client()
    db_context = db_summary_for_prompt()
    img_b64 = base64.standard_b64encode(image_bytes).decode()

    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=_SYSTEM_BASE + f"\n\nReference database:\n{db_context}",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": mime_type,
                            "data": img_b64,
                        },
                    },
                    {
                        "type": "text",
                        "text": (
                            "Analyse this food photo. Identify every dish visible, "
                            "estimate quantities based on visual cues (plate size, portions), "
                            "and return the nutrition JSON."
                        ),
                    },
                ],
            }
        ],
    )

    raw = _parse_response(response.content[0].text)
    return _normalise(raw)


def analyze_text(description: str) -> list[dict]:
    """
    Parse a natural-language food description and return nutrition data.
    Supports Hindi / English / Hinglish.
    """
    client = _client()
    db_context = db_summary_for_prompt()

    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=_SYSTEM_BASE,
        messages=[
            {
                "role": "user",
                "content": _build_user_prompt_text(description, db_context),
            }
        ],
    )

    raw = _parse_response(response.content[0].text)
    return _normalise(raw)


def _normalise(raw: dict) -> list[dict]:
    """
    Normalise Claude's response into a clean list of dicts.
    Each dict is guaranteed to have all NUTRITION_FIELDS present.
    The raw dict is also returned as the last item in the list tagged as metadata.
    """
    items = []
    for food in raw.get("foods", []):
        item = {
            "name": str(food.get("name", "Unknown")),
            "quantity": str(food.get("quantity", "1 serving")),
            "serving_size": str(food.get("serving_size", "—")),
            "calories": _num(food.get("calories", 0)),
            "fat_g": _num(food.get("fat_g", 0)),
            "protein_g": _num(food.get("protein_g", 0)),
            "carbs_g": _num(food.get("carbs_g", 0)),
            "fiber_g": _num(food.get("fiber_g", 0)),
            "sugar_g": _num(food.get("sugar_g", 0)),
            # metadata
            "_total_calories": _num(raw.get("total_calories", 0)),
            "_meal_summary": raw.get("meal_summary", ""),
        }
        items.append(item)
    return items


def _num(val) -> float:
    try:
        return round(float(val), 1)
    except (TypeError, ValueError):
        return 0.0
