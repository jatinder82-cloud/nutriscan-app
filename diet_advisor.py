"""
Diet Specialist logic.
- star_rating()          : 1-5 stars + reason text
- health_insights()      : structured advice dict
- portion_recommendation(): suggested portion size
- better_alternatives()  : healthier swaps
All pure-Python, no API calls — fast and free.
"""

from __future__ import annotations


# ── Star Rating ──────────────────────────────────────────────────────────────

def star_rating(food: dict) -> tuple[int, str]:
    """
    Rate a food item 1-5 stars based on macro profile.
    Returns (stars: int, reason: str).

    Scoring (base = 3):
      +1  fiber >= 5g          → "High fiber"
      +0.5 fiber 3–4.9g        → "Good fiber"
      +1  protein >= 10g       → "High protein"
      +0.5 protein 6–9.9g      → "Good protein"
      -1  sugar >= 15g         → "Very high sugar"
      -0.5 sugar 8–14.9g       → "High sugar"
      -1  fat >= 20g           → "Very high fat"
      -0.5 fat 12–19.9g        → "High fat"
      +0.5 calories < 100      → "Low calorie"
    """
    score = 3.0
    positives: list[str] = []
    negatives: list[str] = []

    fiber = food.get("fiber_g", 0)
    protein = food.get("protein_g", 0)
    sugar = food.get("sugar_g", 0)
    fat = food.get("fat_g", 0)
    cal = food.get("calories", 0)

    if fiber >= 5:
        score += 1.0
        positives.append("high fiber")
    elif fiber >= 3:
        score += 0.5
        positives.append("good fiber")

    if protein >= 10:
        score += 1.0
        positives.append("high protein")
    elif protein >= 6:
        score += 0.5
        positives.append("decent protein")

    if sugar >= 15:
        score -= 1.0
        negatives.append("very high sugar")
    elif sugar >= 8:
        score -= 0.5
        negatives.append("high sugar")

    if fat >= 20:
        score -= 1.0
        negatives.append("very high fat")
    elif fat >= 12:
        score -= 0.5
        negatives.append("high fat")

    if cal < 100:
        score += 0.5
        positives.append("low calorie")

    stars = max(1, min(5, round(score)))

    parts: list[str] = []
    if positives:
        parts.append("✅ " + ", ".join(positives).capitalize())
    if negatives:
        parts.append("⚠️ " + ", ".join(negatives).capitalize())
    reason = " · ".join(parts) if parts else "Moderate nutritional value"

    return stars, reason


def stars_display(n: int) -> str:
    return "⭐" * n + "☆" * (5 - n)


# ── Health Insights ──────────────────────────────────────────────────────────

_HEALTH_RULES: list[tuple[str, str, str]] = [
    # (condition_key, threshold_direction, insight)
    # Format: (nutrient, op, text)
]


def health_insights(food: dict) -> dict[str, str]:
    """
    Return a dict with keys: weight_loss, diabetes, heart_health.
    Values are short advice strings.
    """
    cal = food.get("calories", 0)
    fat = food.get("fat_g", 0)
    sugar = food.get("sugar_g", 0)
    fiber = food.get("fiber_g", 0)
    protein = food.get("protein_g", 0)
    carbs = food.get("carbs_g", 0)
    name = food.get("name", "This food").title()

    # Weight loss
    if cal <= 150 and fiber >= 4:
        wl = f"✅ Great for weight loss — low calorie ({cal} kcal) with good fiber ({fiber}g) to keep you full."
    elif cal <= 250 and fat < 12:
        wl = f"👍 Moderate choice for weight loss. Keep portions to one serving ({food.get('serving_size','')})."
    elif cal > 350 or fat >= 20:
        wl = f"⚠️ Limit for weight loss — high calorie ({cal} kcal). Prefer smaller portions or healthier swaps."
    else:
        wl = f"🟡 Acceptable for weight loss in moderation. Watch total daily intake."

    # Diabetes
    if sugar <= 3 and carbs <= 20 and fiber >= 4:
        db = f"✅ Diabetic-friendly — low sugar ({sugar}g) with good fiber to slow glucose absorption."
    elif sugar >= 15:
        db = f"🚫 Avoid for diabetes — very high sugar ({sugar}g). Spikes blood glucose rapidly."
    elif sugar >= 8 or carbs >= 40:
        db = f"⚠️ Caution for diabetics — moderate-high sugar/carbs. Limit to half portion."
    else:
        db = f"🟡 Moderate glycaemic impact. Pair with protein or vegetables to reduce glucose spike."

    # Heart health
    if fat <= 5 and fiber >= 4:
        hh = f"✅ Heart-healthy — low fat ({fat}g) with fiber ({fiber}g) that helps lower cholesterol."
    elif fat >= 20:
        hh = f"⚠️ High fat ({fat}g) — may raise LDL cholesterol. Limit frequency to once a week."
    elif protein >= 15 and fat < 10:
        hh = f"✅ Good for heart — lean protein source with modest fat."
    else:
        hh = f"🟡 Moderate for heart health. Avoid deep-frying and excess ghee/butter."

    return {
        "weight_loss": wl,
        "diabetes": db,
        "heart_health": hh,
    }


# ── Portion Recommendation ───────────────────────────────────────────────────

def portion_recommendation(food: dict, daily_goal: int = 2000) -> str:
    """Suggest a safe portion size with reasoning."""
    cal = food.get("calories", 0)
    fat = food.get("fat_g", 0)
    sugar = food.get("sugar_g", 0)
    serving = food.get("serving_size", "1 serving")

    # Ideal: meal should be ~30% of daily goal → ~600 kcal for 2000 target
    meal_budget = daily_goal * 0.30

    if cal == 0:
        return f"Enjoy {serving} as listed."

    safe_servings = meal_budget / cal

    if safe_servings >= 2:
        rec = f"You can comfortably have **2 servings ({serving} each)** — well within a balanced meal budget."
    elif safe_servings >= 1:
        rec = f"Stick to **1 serving ({serving})** — that's the right portion for a balanced meal."
    else:
        # High calorie item: suggest fraction
        fraction = round(safe_servings, 1)
        rec = f"Limit to **{fraction}× of {serving}** — this is calorie-dense. Share or eat smaller portions."

    # Extra flags
    if sugar >= 15:
        rec += " ⚠️ High sugar — pair with protein (curd/nuts) to reduce glycaemic spike."
    if fat >= 20:
        rec += " ⚠️ High fat — have with a light meal or skip added ghee/butter."

    return rec


# ── Better Alternatives ──────────────────────────────────────────────────────

_ALTERNATIVES: dict[str, list[str]] = {
    # Desserts → lighter swaps
    "gulab jamun":      ["Rasgulla (lower fat)", "Fresh fruit chaat", "Dates (2-3 pieces)"],
    "jalebi":           ["Khajur (dates)", "Roasted makhana", "Fruit salad"],
    "kheer":            ["Low-fat dahi with honey", "Fruit parfait", "Chia pudding"],
    "gajar halwa":      ["Steamed gajar (carrots) with jaggery", "Fruit custard (low sugar)"],
    "halwa":            ["Moong dal halwa (less ghee)", "Baked oats halwa"],
    "ladoo":            ["Peanut ladoo (less sugar)", "Dates & nut ball"],
    # Fried snacks
    "samosa":           ["Baked samosa", "Dhokla", "Roasted chana"],
    "pakora":           ["Air-fried pakora", "Baked vegetable chips"],
    "bhatura":          ["Tandoori roti", "Whole wheat naan"],
    "puri":             ["Tandoori roti", "Chapati"],
    "vada pav":         ["Whole wheat bread with chutney", "Sprout chaat"],
    # High-fat curries
    "paneer butter masala": ["Palak paneer", "Matar paneer (less cream)"],
    "shahi paneer":     ["Kadai paneer", "Paneer bhurji (less oil)"],
    "butter chicken":   ["Tandoori chicken", "Chicken tikka", "Chicken soup"],
    # High-sugar drinks
    "lassi":            ["Buttermilk/chaas", "Plain dahi", "Nimbu pani"],
    "mango lassi":      ["Plain lassi", "Tender coconut water"],
    # Rice
    "biryani":          ["Khichdi", "Veg pulao (less oil)", "Brown rice + dal"],
}

_GENERIC_UNHEALTHY = [
    "Moong dal soup or khichdi",
    "Sprouts chaat",
    "Roasted chana",
    "Fruit salad",
    "Plain dahi (curd)",
]


def better_alternatives(food: dict) -> list[str]:
    """Return a list of healthier alternatives. Empty list if food is already healthy."""
    name = food.get("name", "").lower()
    cal = food.get("calories", 0)
    sugar = food.get("sugar_g", 0)
    fat = food.get("fat_g", 0)

    # Is it already healthy?
    if cal <= 200 and sugar <= 5 and fat <= 8:
        return []  # No alternatives needed

    # Look up specific alternatives
    for key, alts in _ALTERNATIVES.items():
        if key in name or name in key:
            return alts

    # Generic fallback for unhealthy items
    return _GENERIC_UNHEALTHY[:3]


# ── Full analysis wrapper ────────────────────────────────────────────────────

def full_diet_analysis(food: dict, daily_goal: int = 2000) -> dict:
    """
    Single function that returns everything the diet specialist tab needs.
    """
    stars, rating_reason = star_rating(food)
    insights = health_insights(food)
    portion = portion_recommendation(food, daily_goal)
    alts = better_alternatives(food)
    cal_pct = round(food.get("calories", 0) / daily_goal * 100, 1) if daily_goal else 0

    return {
        "stars": stars,
        "stars_display": stars_display(stars),
        "rating_reason": rating_reason,
        "health_insights": insights,
        "portion_recommendation": portion,
        "alternatives": alts,
        "calories_pct_of_goal": cal_pct,
    }
