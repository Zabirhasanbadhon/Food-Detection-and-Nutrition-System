"""
Nutrition database — values per 100 g / standard portion.
Primary source for the Food Detection & Nutrition System.

Keys are lowercase so lookups are case-insensitive.
Extend freely — the UI renders whatever fields exist.
"""

from typing import Optional


NUTRITION_DB = {
    # ================================================================
    # COCO food classes (detectable by the default yolov8n.pt model)
    # ================================================================
    "banana": {
        "calories": 89,
        "carbohydrates": {"total": 22.8, "sugars": 12.2, "fiber": 2.6},
        "fats": {"total": 0.3, "saturated": 0.1, "unsaturated": 0.2},
        "proteins": {"total": 1.1, "amino_acids": {"lysine": 51.0, "methionine": 8.0}},
        "vitamins": {"vitamin_a": 64.0, "vitamin_c": 8.7, "vitamin_d": 0.0},
        "minerals": {"calcium": 5.0, "iron": 0.26, "potassium": 358.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 16.0},
    },
    "apple": {
        "calories": 52,
        "carbohydrates": {"total": 13.8, "sugars": 10.4, "fiber": 2.4},
        "fats": {"total": 0.2, "saturated": 0.03, "unsaturated": 0.14},
        "proteins": {"total": 0.3, "amino_acids": {"lysine": 12.0, "methionine": 1.0}},
        "vitamins": {"vitamin_a": 54.0, "vitamin_c": 4.6, "vitamin_d": 0.0},
        "minerals": {"calcium": 6.0, "iron": 0.12, "potassium": 107.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 12.0},
    },
    "sandwich": {
        "calories": 250,
        "carbohydrates": {"total": 30.0, "sugars": 4.0, "fiber": 2.0},
        "fats": {"total": 10.0, "saturated": 3.5, "unsaturated": 5.5},
        "proteins": {"total": 12.0, "amino_acids": {"lysine": 700.0, "methionine": 300.0}},
        "vitamins": {"vitamin_a": 200.0, "vitamin_c": 1.0, "vitamin_d": 10.0},
        "minerals": {"calcium": 80.0, "iron": 1.8, "potassium": 150.0},
        "sterols": {"cholesterol": 20.0, "phytosterols": 5.0},
    },
    "orange": {
        "calories": 47,
        "carbohydrates": {"total": 11.8, "sugars": 9.4, "fiber": 2.4},
        "fats": {"total": 0.1, "saturated": 0.02, "unsaturated": 0.08},
        "proteins": {"total": 0.9, "amino_acids": {"lysine": 47.0, "methionine": 20.0}},
        "vitamins": {"vitamin_a": 225.0, "vitamin_c": 53.2, "vitamin_d": 0.0},
        "minerals": {"calcium": 40.0, "iron": 0.1, "potassium": 181.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 24.0},
    },
    "broccoli": {
        "calories": 34,
        "carbohydrates": {"total": 6.6, "sugars": 1.7, "fiber": 2.6},
        "fats": {"total": 0.4, "saturated": 0.04, "unsaturated": 0.3},
        "proteins": {"total": 2.8, "amino_acids": {"lysine": 135.0, "methionine": 38.0}},
        "vitamins": {"vitamin_a": 623.0, "vitamin_c": 89.2, "vitamin_d": 0.0},
        "minerals": {"calcium": 47.0, "iron": 0.73, "potassium": 316.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 18.0},
    },
    "carrot": {
        "calories": 41,
        "carbohydrates": {"total": 9.6, "sugars": 4.7, "fiber": 2.8},
        "fats": {"total": 0.2, "saturated": 0.04, "unsaturated": 0.16},
        "proteins": {"total": 0.9, "amino_acids": {"lysine": 101.0, "methionine": 20.0}},
        "vitamins": {"vitamin_a": 16706.0, "vitamin_c": 5.9, "vitamin_d": 0.0},
        "minerals": {"calcium": 33.0, "iron": 0.3, "potassium": 320.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 12.0},
    },
    "hot dog": {
        "calories": 290,
        "carbohydrates": {"total": 18.0, "sugars": 3.0, "fiber": 1.0},
        "fats": {"total": 20.0, "saturated": 7.5, "unsaturated": 11.0},
        "proteins": {"total": 10.0, "amino_acids": {"lysine": 800.0, "methionine": 250.0}},
        "vitamins": {"vitamin_a": 0.0, "vitamin_c": 0.5, "vitamin_d": 20.0},
        "minerals": {"calcium": 40.0, "iron": 1.5, "potassium": 200.0},
        "sterols": {"cholesterol": 45.0, "phytosterols": 0.0},
    },
    "pizza": {
        "calories": 266,
        "carbohydrates": {"total": 33.0, "sugars": 3.6, "fiber": 2.3},
        "fats": {"total": 10.0, "saturated": 4.5, "unsaturated": 5.0},
        "proteins": {"total": 11.0, "amino_acids": {"lysine": 700.0, "methionine": 250.0}},
        "vitamins": {"vitamin_a": 300.0, "vitamin_c": 2.0, "vitamin_d": 5.0},
        "minerals": {"calcium": 190.0, "iron": 2.5, "potassium": 180.0},
        "sterols": {"cholesterol": 18.0, "phytosterols": 10.0},
    },
    "donut": {
        "calories": 452,
        "carbohydrates": {"total": 51.0, "sugars": 25.0, "fiber": 1.5},
        "fats": {"total": 25.0, "saturated": 10.0, "unsaturated": 13.0},
        "proteins": {"total": 4.9, "amino_acids": {"lysine": 250.0, "methionine": 100.0}},
        "vitamins": {"vitamin_a": 50.0, "vitamin_c": 0.2, "vitamin_d": 2.0},
        "minerals": {"calcium": 60.0, "iron": 1.5, "potassium": 100.0},
        "sterols": {"cholesterol": 25.0, "phytosterols": 8.0},
    },
    "cake": {
        "calories": 350,
        "carbohydrates": {"total": 50.0, "sugars": 35.0, "fiber": 1.0},
        "fats": {"total": 15.0, "saturated": 6.0, "unsaturated": 8.0},
        "proteins": {"total": 5.0, "amino_acids": {"lysine": 300.0, "methionine": 120.0}},
        "vitamins": {"vitamin_a": 200.0, "vitamin_c": 0.3, "vitamin_d": 5.0},
        "minerals": {"calcium": 70.0, "iron": 1.2, "potassium": 120.0},
        "sterols": {"cholesterol": 55.0, "phytosterols": 5.0},
    },

    # ================================================================
    # Indian dishes (for a custom-trained best.pt model)
    # ================================================================
    "rasam": {
        "calories": 25,
        "carbohydrates": {"total": 5.0, "sugars": 1.0, "fiber": 1.0},
        "fats": {"total": 1.0, "saturated": 0.2, "unsaturated": 0.8},
        "proteins": {"total": 1.0, "amino_acids": {"lysine": 20.0, "methionine": 10.0}},
        "vitamins": {"vitamin_a": 50.0, "vitamin_c": 5.0, "vitamin_d": 0.0},
        "minerals": {"calcium": 20.0, "iron": 1.0, "potassium": 150.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 10.0},
    },
    "veg kurma": {
        "calories": 120,
        "carbohydrates": {"total": 15.0, "sugars": 3.0, "fiber": 2.0},
        "fats": {"total": 8.0, "saturated": 2.0, "unsaturated": 5.0},
        "proteins": {"total": 3.0, "amino_acids": {"lysine": 40.0, "methionine": 20.0}},
        "vitamins": {"vitamin_a": 200.0, "vitamin_c": 10.0, "vitamin_d": 0.0},
        "minerals": {"calcium": 50.0, "iron": 2.0, "potassium": 300.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 15.0},
    },
    "neer dosa": {
        "calories": 70,
        "carbohydrates": {"total": 14.0, "sugars": 0.5, "fiber": 1.0},
        "fats": {"total": 1.0, "saturated": 0.3, "unsaturated": 0.6},
        "proteins": {"total": 2.0, "amino_acids": {"lysine": 25.0, "methionine": 15.0}},
        "vitamins": {"vitamin_a": 0.0, "vitamin_c": 0.0, "vitamin_d": 0.0},
        "minerals": {"calcium": 15.0, "iron": 0.5, "potassium": 80.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 5.0},
    },
    "idiyappam": {
        "calories": 150,
        "carbohydrates": {"total": 30.0, "sugars": 1.0, "fiber": 1.5},
        "fats": {"total": 2.0, "saturated": 0.5, "unsaturated": 1.2},
        "proteins": {"total": 3.0, "amino_acids": {"lysine": 30.0, "methionine": 20.0}},
        "vitamins": {"vitamin_a": 0.0, "vitamin_c": 0.0, "vitamin_d": 0.0},
        "minerals": {"calcium": 20.0, "iron": 1.0, "potassium": 100.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 5.0},
    },
    "soya chunk biryani": {
        "calories": 200,
        "carbohydrates": {"total": 35.0, "sugars": 2.0, "fiber": 3.0},
        "fats": {"total": 5.0, "saturated": 1.0, "unsaturated": 3.0},
        "proteins": {"total": 10.0, "amino_acids": {"lysine": 50.0, "methionine": 30.0}},
        "vitamins": {"vitamin_a": 50.0, "vitamin_c": 5.0, "vitamin_d": 0.0},
        "minerals": {"calcium": 40.0, "iron": 2.0, "potassium": 250.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 10.0},
    },
    "dal khichdi": {
        "calories": 120,
        "carbohydrates": {"total": 20.0, "sugars": 1.0, "fiber": 2.0},
        "fats": {"total": 3.0, "saturated": 0.5, "unsaturated": 2.0},
        "proteins": {"total": 5.0, "amino_acids": {"lysine": 40.0, "methionine": 20.0}},
        "vitamins": {"vitamin_a": 30.0, "vitamin_c": 2.0, "vitamin_d": 0.0},
        "minerals": {"calcium": 25.0, "iron": 1.5, "potassium": 200.0},
        "sterols": {"cholesterol": 0.0, "phytosterols": 5.0},
    },
}


# ====================================================================
# COCO food-related class names (used to filter detections)
# ====================================================================
FOOD_CLASS_NAMES = {
    "banana", "apple", "sandwich", "orange", "broccoli", "carrot",
    "hot dog", "pizza", "donut", "cake",
}


# ====================================================================
# Empty nutrition structure (used when a label isn't in the DB)
# ====================================================================
EMPTY_NUTRITION = {
    "calories": 0,
    "carbohydrates": {"total": 0.0, "sugars": 0.0, "fiber": 0.0},
    "fats": {"total": 0.0, "saturated": 0.0, "unsaturated": 0.0},
    "proteins": {"total": 0.0, "amino_acids": {"lysine": 0.0, "methionine": 0.0}},
    "vitamins": {"vitamin_a": 0.0, "vitamin_c": 0.0, "vitamin_d": 0.0},
    "minerals": {"calcium": 0.0, "iron": 0.0, "potassium": 0.0},
    "sterols": {"cholesterol": 0.0, "phytosterols": 0.0},
}


def lookup(food_name: str) -> Optional[dict]:
    """
    Case-insensitive lookup.
    Returns a copy of the nutrition dict, or None if not found.
    """
    if not food_name:
        return None
    return NUTRITION_DB.get(food_name.strip().lower())


def lookup_or_empty(food_name: str) -> dict:
    """Return a copy of the nutrition dict, or an empty structure if unknown."""
    data = lookup(food_name)
    return dict(data) if data else dict(EMPTY_NUTRITION)


def is_food(label: str) -> bool:
    """True if the label is one of the known food classes."""
    return bool(label) and label.strip().lower() in FOOD_CLASS_NAMES