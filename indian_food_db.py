"""
Comprehensive Indian food database with full macro-nutrition data per standard serving.
Fields: calories, fat_g, protein_g, carbs_g, fiber_g, sugar_g, serving_size
"""

INDIAN_FOOD_DB: dict[str, dict] = {

    # ── Dal / Legumes ────────────────────────────────────────────────────────
    "dal tadka": {
        "calories": 180, "fat_g": 7.5, "protein_g": 9.2, "carbs_g": 22.0,
        "fiber_g": 5.8, "sugar_g": 2.1, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },
    "dal makhani": {
        "calories": 230, "fat_g": 12.0, "protein_g": 10.5, "carbs_g": 26.0,
        "fiber_g": 7.2, "sugar_g": 3.5, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },
    "moong dal": {
        "calories": 130, "fat_g": 2.5, "protein_g": 9.0, "carbs_g": 20.0,
        "fiber_g": 5.5, "sugar_g": 1.5, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },
    "masoor dal": {
        "calories": 140, "fat_g": 3.0, "protein_g": 9.8, "carbs_g": 21.0,
        "fiber_g": 6.0, "sugar_g": 1.8, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },
    "toor dal": {
        "calories": 145, "fat_g": 3.2, "protein_g": 9.5, "carbs_g": 22.5,
        "fiber_g": 6.2, "sugar_g": 2.0, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },
    "chana dal": {
        "calories": 160, "fat_g": 3.5, "protein_g": 10.5, "carbs_g": 24.0,
        "fiber_g": 7.5, "sugar_g": 2.2, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },
    "chole": {
        "calories": 210, "fat_g": 8.0, "protein_g": 11.0, "carbs_g": 28.0,
        "fiber_g": 8.5, "sugar_g": 3.0, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },
    "rajma": {
        "calories": 225, "fat_g": 6.5, "protein_g": 12.5, "carbs_g": 30.0,
        "fiber_g": 9.0, "sugar_g": 2.8, "serving_size": "1 katori (150g)",
        "category": "Dal",
    },

    # ── Paneer / Dairy ───────────────────────────────────────────────────────
    "palak paneer": {
        "calories": 250, "fat_g": 18.0, "protein_g": 12.5, "carbs_g": 10.0,
        "fiber_g": 3.5, "sugar_g": 2.5, "serving_size": "1 katori (150g)",
        "category": "Paneer",
    },
    "paneer butter masala": {
        "calories": 340, "fat_g": 24.0, "protein_g": 14.0, "carbs_g": 18.0,
        "fiber_g": 2.0, "sugar_g": 6.5, "serving_size": "1 katori (150g)",
        "category": "Paneer",
    },
    "kadai paneer": {
        "calories": 285, "fat_g": 20.0, "protein_g": 13.0, "carbs_g": 14.0,
        "fiber_g": 2.5, "sugar_g": 4.0, "serving_size": "1 katori (150g)",
        "category": "Paneer",
    },
    "shahi paneer": {
        "calories": 355, "fat_g": 27.0, "protein_g": 13.5, "carbs_g": 16.0,
        "fiber_g": 1.5, "sugar_g": 7.0, "serving_size": "1 katori (150g)",
        "category": "Paneer",
    },
    "matar paneer": {
        "calories": 230, "fat_g": 15.0, "protein_g": 12.0, "carbs_g": 16.0,
        "fiber_g": 4.0, "sugar_g": 3.5, "serving_size": "1 katori (150g)",
        "category": "Paneer",
    },
    "paneer bhurji": {
        "calories": 270, "fat_g": 19.5, "protein_g": 15.0, "carbs_g": 8.0,
        "fiber_g": 2.0, "sugar_g": 3.0, "serving_size": "1 katori (150g)",
        "category": "Paneer",
    },

    # ── Roti / Bread ─────────────────────────────────────────────────────────
    "roti": {
        "calories": 71, "fat_g": 1.5, "protein_g": 2.6, "carbs_g": 13.5,
        "fiber_g": 1.9, "sugar_g": 0.3, "serving_size": "1 piece (30g)",
        "category": "Roti",
    },
    "chapati": {
        "calories": 71, "fat_g": 1.5, "protein_g": 2.6, "carbs_g": 13.5,
        "fiber_g": 1.9, "sugar_g": 0.3, "serving_size": "1 piece (30g)",
        "category": "Roti",
    },
    "paratha": {
        "calories": 160, "fat_g": 7.5, "protein_g": 3.5, "carbs_g": 22.0,
        "fiber_g": 2.2, "sugar_g": 0.5, "serving_size": "1 piece (60g)",
        "category": "Roti",
    },
    "aloo paratha": {
        "calories": 200, "fat_g": 8.5, "protein_g": 4.5, "carbs_g": 29.0,
        "fiber_g": 3.0, "sugar_g": 1.0, "serving_size": "1 piece (90g)",
        "category": "Roti",
    },
    "puri": {
        "calories": 115, "fat_g": 5.5, "protein_g": 2.5, "carbs_g": 15.0,
        "fiber_g": 1.2, "sugar_g": 0.4, "serving_size": "1 piece (35g)",
        "category": "Roti",
    },
    "naan": {
        "calories": 260, "fat_g": 5.0, "protein_g": 8.0, "carbs_g": 47.0,
        "fiber_g": 2.0, "sugar_g": 3.0, "serving_size": "1 piece (90g)",
        "category": "Roti",
    },
    "butter naan": {
        "calories": 310, "fat_g": 10.0, "protein_g": 8.0, "carbs_g": 47.0,
        "fiber_g": 2.0, "sugar_g": 3.5, "serving_size": "1 piece (90g)",
        "category": "Roti",
    },
    "bhatura": {
        "calories": 200, "fat_g": 9.0, "protein_g": 5.0, "carbs_g": 26.0,
        "fiber_g": 1.5, "sugar_g": 1.0, "serving_size": "1 piece (70g)",
        "category": "Roti",
    },
    "tandoori roti": {
        "calories": 85, "fat_g": 1.0, "protein_g": 3.5, "carbs_g": 16.5,
        "fiber_g": 2.2, "sugar_g": 0.4, "serving_size": "1 piece (35g)",
        "category": "Roti",
    },

    # ── Rice Dishes ───────────────────────────────────────────────────────────
    "rice": {
        "calories": 206, "fat_g": 0.4, "protein_g": 4.3, "carbs_g": 45.0,
        "fiber_g": 0.6, "sugar_g": 0.1, "serving_size": "1 katori cooked (150g)",
        "category": "Rice",
    },
    "biryani": {
        "calories": 350, "fat_g": 14.0, "protein_g": 12.0, "carbs_g": 48.0,
        "fiber_g": 2.5, "sugar_g": 4.0, "serving_size": "1 plate (250g)",
        "category": "Rice",
    },
    "chicken biryani": {
        "calories": 420, "fat_g": 16.0, "protein_g": 22.0, "carbs_g": 48.0,
        "fiber_g": 2.5, "sugar_g": 4.0, "serving_size": "1 plate (300g)",
        "category": "Rice",
    },
    "veg biryani": {
        "calories": 290, "fat_g": 10.0, "protein_g": 7.0, "carbs_g": 48.0,
        "fiber_g": 4.0, "sugar_g": 3.5, "serving_size": "1 plate (250g)",
        "category": "Rice",
    },
    "khichdi": {
        "calories": 200, "fat_g": 5.0, "protein_g": 8.5, "carbs_g": 32.0,
        "fiber_g": 4.5, "sugar_g": 1.5, "serving_size": "1 plate (200g)",
        "category": "Rice",
    },
    "pulao": {
        "calories": 250, "fat_g": 8.0, "protein_g": 5.5, "carbs_g": 40.0,
        "fiber_g": 2.0, "sugar_g": 2.5, "serving_size": "1 katori (150g)",
        "category": "Rice",
    },
    "jeera rice": {
        "calories": 220, "fat_g": 5.5, "protein_g": 4.5, "carbs_g": 40.0,
        "fiber_g": 0.8, "sugar_g": 0.5, "serving_size": "1 katori (150g)",
        "category": "Rice",
    },

    # ── Sabzi (Vegetables) ───────────────────────────────────────────────────
    "aloo gobi": {
        "calories": 148, "fat_g": 8.0, "protein_g": 3.5, "carbs_g": 18.0,
        "fiber_g": 4.5, "sugar_g": 3.0, "serving_size": "1 katori (150g)",
        "category": "Sabzi",
    },
    "bhindi masala": {
        "calories": 130, "fat_g": 7.0, "protein_g": 3.0, "carbs_g": 14.0,
        "fiber_g": 5.5, "sugar_g": 3.5, "serving_size": "1 katori (150g)",
        "category": "Sabzi",
    },
    "baingan bharta": {
        "calories": 120, "fat_g": 7.5, "protein_g": 2.8, "carbs_g": 12.0,
        "fiber_g": 4.8, "sugar_g": 5.0, "serving_size": "1 katori (150g)",
        "category": "Sabzi",
    },
    "karela sabzi": {
        "calories": 90, "fat_g": 5.0, "protein_g": 2.5, "carbs_g": 10.0,
        "fiber_g": 5.0, "sugar_g": 2.0, "serving_size": "1 katori (150g)",
        "category": "Sabzi",
    },
    "aloo matar": {
        "calories": 160, "fat_g": 7.5, "protein_g": 4.5, "carbs_g": 22.0,
        "fiber_g": 4.0, "sugar_g": 3.0, "serving_size": "1 katori (150g)",
        "category": "Sabzi",
    },
    "pav bhaji": {
        "calories": 370, "fat_g": 14.0, "protein_g": 8.0, "carbs_g": 55.0,
        "fiber_g": 5.5, "sugar_g": 8.0, "serving_size": "1 plate + 2 pav",
        "category": "Sabzi",
    },
    "mix vegetable": {
        "calories": 110, "fat_g": 5.5, "protein_g": 3.5, "carbs_g": 14.0,
        "fiber_g": 4.0, "sugar_g": 4.0, "serving_size": "1 katori (150g)",
        "category": "Sabzi",
    },

    # ── South Indian ─────────────────────────────────────────────────────────
    "idli": {
        "calories": 39, "fat_g": 0.4, "protein_g": 2.0, "carbs_g": 8.0,
        "fiber_g": 0.5, "sugar_g": 0.3, "serving_size": "1 piece (40g)",
        "category": "South Indian",
    },
    "dosa": {
        "calories": 168, "fat_g": 4.5, "protein_g": 4.5, "carbs_g": 30.0,
        "fiber_g": 1.5, "sugar_g": 0.5, "serving_size": "1 piece (80g)",
        "category": "South Indian",
    },
    "masala dosa": {
        "calories": 220, "fat_g": 7.0, "protein_g": 5.5, "carbs_g": 35.0,
        "fiber_g": 2.0, "sugar_g": 1.5, "serving_size": "1 piece (110g)",
        "category": "South Indian",
    },
    "uttapam": {
        "calories": 185, "fat_g": 5.5, "protein_g": 5.0, "carbs_g": 30.0,
        "fiber_g": 2.5, "sugar_g": 3.0, "serving_size": "1 piece (100g)",
        "category": "South Indian",
    },
    "sambhar": {
        "calories": 90, "fat_g": 3.0, "protein_g": 4.5, "carbs_g": 12.0,
        "fiber_g": 4.0, "sugar_g": 3.5, "serving_size": "1 katori (150g)",
        "category": "South Indian",
    },
    "upma": {
        "calories": 200, "fat_g": 8.0, "protein_g": 4.5, "carbs_g": 28.0,
        "fiber_g": 2.5, "sugar_g": 1.5, "serving_size": "1 plate (150g)",
        "category": "South Indian",
    },
    "poha": {
        "calories": 185, "fat_g": 5.5, "protein_g": 4.0, "carbs_g": 32.0,
        "fiber_g": 2.0, "sugar_g": 2.5, "serving_size": "1 plate (150g)",
        "category": "South Indian",
    },

    # ── Snacks ───────────────────────────────────────────────────────────────
    "samosa": {
        "calories": 135, "fat_g": 7.5, "protein_g": 3.0, "carbs_g": 16.0,
        "fiber_g": 1.5, "sugar_g": 0.8, "serving_size": "1 piece (70g)",
        "category": "Snacks",
    },
    "pakora": {
        "calories": 75, "fat_g": 4.5, "protein_g": 2.5, "carbs_g": 8.0,
        "fiber_g": 1.0, "sugar_g": 0.5, "serving_size": "1 piece (30g)",
        "category": "Snacks",
    },
    "vada pav": {
        "calories": 295, "fat_g": 12.0, "protein_g": 7.5, "carbs_g": 40.0,
        "fiber_g": 3.0, "sugar_g": 3.5, "serving_size": "1 piece (120g)",
        "category": "Snacks",
    },
    "dhokla": {
        "calories": 50, "fat_g": 1.5, "protein_g": 2.5, "carbs_g": 8.5,
        "fiber_g": 0.8, "sugar_g": 1.0, "serving_size": "1 piece (35g)",
        "category": "Snacks",
    },
    "kachori": {
        "calories": 150, "fat_g": 8.0, "protein_g": 3.5, "carbs_g": 18.0,
        "fiber_g": 1.5, "sugar_g": 0.5, "serving_size": "1 piece (65g)",
        "category": "Snacks",
    },
    "bhel puri": {
        "calories": 200, "fat_g": 7.0, "protein_g": 5.0, "carbs_g": 30.0,
        "fiber_g": 3.5, "sugar_g": 5.0, "serving_size": "1 plate (100g)",
        "category": "Snacks",
    },
    "pani puri": {
        "calories": 30, "fat_g": 1.0, "protein_g": 0.8, "carbs_g": 5.0,
        "fiber_g": 0.5, "sugar_g": 1.5, "serving_size": "1 piece (15g)",
        "category": "Snacks",
    },

    # ── Non-Veg ──────────────────────────────────────────────────────────────
    "butter chicken": {
        "calories": 325, "fat_g": 22.0, "protein_g": 24.0, "carbs_g": 12.0,
        "fiber_g": 1.5, "sugar_g": 6.0, "serving_size": "1 katori (150g)",
        "category": "Non-Veg",
    },
    "chicken curry": {
        "calories": 290, "fat_g": 18.0, "protein_g": 26.0, "carbs_g": 8.0,
        "fiber_g": 1.5, "sugar_g": 3.0, "serving_size": "1 katori (150g)",
        "category": "Non-Veg",
    },
    "tandoori chicken": {
        "calories": 170, "fat_g": 7.0, "protein_g": 26.0, "carbs_g": 3.0,
        "fiber_g": 0.8, "sugar_g": 1.5, "serving_size": "100g",
        "category": "Non-Veg",
    },
    "chicken tikka": {
        "calories": 200, "fat_g": 9.0, "protein_g": 28.0, "carbs_g": 4.0,
        "fiber_g": 0.5, "sugar_g": 2.0, "serving_size": "100g",
        "category": "Non-Veg",
    },
    "egg curry": {
        "calories": 205, "fat_g": 14.0, "protein_g": 14.0, "carbs_g": 8.0,
        "fiber_g": 1.5, "sugar_g": 3.0, "serving_size": "1 katori (2 eggs)",
        "category": "Non-Veg",
    },
    "boiled egg": {
        "calories": 77, "fat_g": 5.3, "protein_g": 6.3, "carbs_g": 0.6,
        "fiber_g": 0.0, "sugar_g": 0.6, "serving_size": "1 egg (50g)",
        "category": "Non-Veg",
    },

    # ── Desserts ─────────────────────────────────────────────────────────────
    "gulab jamun": {
        "calories": 150, "fat_g": 5.5, "protein_g": 3.0, "carbs_g": 25.0,
        "fiber_g": 0.3, "sugar_g": 18.0, "serving_size": "2 pieces (80g)",
        "category": "Desserts",
    },
    "jalebi": {
        "calories": 150, "fat_g": 4.5, "protein_g": 1.5, "carbs_g": 27.0,
        "fiber_g": 0.2, "sugar_g": 20.0, "serving_size": "100g",
        "category": "Desserts",
    },
    "kheer": {
        "calories": 205, "fat_g": 7.5, "protein_g": 5.5, "carbs_g": 30.0,
        "fiber_g": 0.3, "sugar_g": 22.0, "serving_size": "1 katori (150g)",
        "category": "Desserts",
    },
    "gajar halwa": {
        "calories": 250, "fat_g": 10.0, "protein_g": 4.0, "carbs_g": 37.0,
        "fiber_g": 2.0, "sugar_g": 26.0, "serving_size": "1 katori (150g)",
        "category": "Desserts",
    },
    "halwa": {
        "calories": 300, "fat_g": 13.0, "protein_g": 4.5, "carbs_g": 44.0,
        "fiber_g": 1.5, "sugar_g": 28.0, "serving_size": "1 katori (150g)",
        "category": "Desserts",
    },
    "rasgulla": {
        "calories": 100, "fat_g": 1.5, "protein_g": 4.0, "carbs_g": 20.0,
        "fiber_g": 0.1, "sugar_g": 16.0, "serving_size": "2 pieces (80g)",
        "category": "Desserts",
    },
    "ladoo": {
        "calories": 175, "fat_g": 8.0, "protein_g": 3.5, "carbs_g": 24.0,
        "fiber_g": 1.5, "sugar_g": 14.0, "serving_size": "1 piece (50g)",
        "category": "Desserts",
    },
    "barfi": {
        "calories": 130, "fat_g": 6.5, "protein_g": 3.5, "carbs_g": 16.5,
        "fiber_g": 0.5, "sugar_g": 13.0, "serving_size": "1 piece (30g)",
        "category": "Desserts",
    },

    # ── Beverages ────────────────────────────────────────────────────────────
    "chai": {
        "calories": 55, "fat_g": 2.0, "protein_g": 2.0, "carbs_g": 8.0,
        "fiber_g": 0.0, "sugar_g": 6.5, "serving_size": "1 cup (150ml)",
        "category": "Beverages",
    },
    "masala chai": {
        "calories": 65, "fat_g": 2.5, "protein_g": 2.0, "carbs_g": 9.5,
        "fiber_g": 0.2, "sugar_g": 7.5, "serving_size": "1 cup (150ml)",
        "category": "Beverages",
    },
    "lassi": {
        "calories": 155, "fat_g": 4.5, "protein_g": 5.5, "carbs_g": 23.0,
        "fiber_g": 0.0, "sugar_g": 18.0, "serving_size": "1 glass (250ml)",
        "category": "Beverages",
    },
    "buttermilk": {
        "calories": 50, "fat_g": 1.5, "protein_g": 3.5, "carbs_g": 5.5,
        "fiber_g": 0.0, "sugar_g": 4.0, "serving_size": "1 glass (250ml)",
        "category": "Beverages",
    },
    "mango lassi": {
        "calories": 225, "fat_g": 3.5, "protein_g": 5.0, "carbs_g": 42.0,
        "fiber_g": 1.0, "sugar_g": 34.0, "serving_size": "1 glass (250ml)",
        "category": "Beverages",
    },
}


def get_food_info(name: str) -> dict | None:
    """Exact match lookup (case-insensitive)."""
    return INDIAN_FOOD_DB.get(name.lower().strip())


def search_foods(query: str) -> list[dict]:
    """Return all foods whose name contains the query string."""
    q = query.lower().strip()
    return [
        {"name": k, **v}
        for k, v in INDIAN_FOOD_DB.items()
        if q in k or k in q
    ]


def all_categories() -> list[str]:
    return sorted(set(v["category"] for v in INDIAN_FOOD_DB.values()))


def foods_in_category(cat: str) -> list[dict]:
    return [{"name": k, **v} for k, v in INDIAN_FOOD_DB.items() if v["category"] == cat]


def db_summary_for_prompt() -> str:
    """Return a compact JSON string of the DB for injecting into Claude prompts."""
    import json
    compact = {
        k: {
            "cal": v["calories"], "fat": v["fat_g"], "prot": v["protein_g"],
            "carb": v["carbs_g"], "fib": v["fiber_g"], "sug": v["sugar_g"],
            "srv": v["serving_size"],
        }
        for k, v in INDIAN_FOOD_DB.items()
    }
    return json.dumps(compact)
