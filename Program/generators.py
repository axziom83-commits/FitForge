# ============================================================================
#  generators.py
#  Contains generate_workout() and generate_meal_plan().
#  Both take a UserProfile and return a plain dictionary — no printing here.
#  The UI layer (or main.py for now) decides how to display the result.
#  Equivalent to generateWorkout() and generateMealPlan() in the C++ code.
# ============================================================================

from profile import UserProfile


# ============================================================================
#  WORKOUT GENERATOR
# ============================================================================

def generate_workout(user: UserProfile) -> dict:
    split      = ""
    days       = []   # list of { "title": str, "exercises": [str] }
    goal_notes = []   # list of strings
    zone_addons = []  # list of { "title": str, "exercises": [str] }

    # ── Split type based on days/week ─────────────────────────────────────────

    if user.times_per_week == "1-2 times":
        split = "Full Body Routine"

        if user.time_per_workout == "10-15 mins":
            exercises = ["Pushups", "Bodyweight Squats", "Plank", "Dumbbell Rows"]
        elif user.time_per_workout == "15-20 mins":
            exercises = ["Pushups", "Squats", "Lunges", "Plank", "Dumbbell Curls"]
        else:
            exercises = ["Pushups", "Squats", "Lunges", "Dumbbell Press", "Plank", "Rows"]

        days.append({"title": "Workout A", "exercises": exercises})

    elif user.times_per_week == "3-4 times":
        split = "Upper / Lower Split"

        days.append({
            "title": "Day 1 - Upper",
            "exercises": ["Pushups", "Dumbbell Bench Press", "Rows", "Bicep Curls", "Tricep Extensions"]
        })
        days.append({
            "title": "Day 2 - Lower",
            "exercises": ["Squats", "Lunges", "Glute Bridges", "Calf Raises", "Plank"]
        })

    else:
        # 5+ times
        split = "Push / Pull / Legs Split"

        days.append({"title": "Push Day",  "exercises": ["Bench Press", "Shoulder Press", "Tricep Extensions"]})
        days.append({"title": "Pull Day",  "exercises": ["Pullups", "Rows", "Bicep Curls"]})
        days.append({"title": "Legs Day",  "exercises": ["Squats", "Deadlifts", "Lunges", "Calf Raises"]})

    # ── Goal adjustments ──────────────────────────────────────────────────────

    if user.goal == "Gain Muscle":
        goal_notes = [
            "6-12 reps, 3-4 sets",
            "Progressive overload (add weight each week)",
            "Rest 60-90 seconds between sets",
            "Focus areas: Pecs, Arms, Legs"
        ]
    elif user.goal == "Lose Weight":
        goal_notes = [
            "12-15 reps, use supersets",
            "Short rest (30-45 sec) between sets",
            "Add cardio: HIIT, jump rope, running, or cycling"
        ]
    elif user.goal == "Lose Fat and Gain Muscle":
        goal_notes = [
            "Mix of strength training and cardio",
            "Example weekly layout:",
            "  Day 1: Strength",
            "  Day 2: Cardio",
            "  Day 3: Strength",
            "  Day 4: Cardio"
        ]
    elif user.goal == "Improve Overall Fitness":
        goal_notes = [
            "Functional workout focus:",
            "Kettlebell Swings, Pushups, Squats",
            "Planks, Farmer Carries, Jump Rope"
        ]

    # Edge cases — body goal vs main goal mismatch
    if user.body_goal == "Shredded" and user.goal != "Lose Weight":
        goal_notes.append("Body goal (Shredded): add 1-2 cardio sessions/week")
    if user.body_goal == "Swole" and user.goal != "Gain Muscle":
        goal_notes.append("Body goal (Swole): prioritise compound lifts and progressive overload")

    # ── Target zone add-ons ───────────────────────────────────────────────────

    add_all = user.target_zones == "All"

    if user.target_zones == "Belly" or add_all:
        zone_addons.append({"title": "Belly Focus", "exercises": ["Plank", "Hanging Leg Raises", "Russian Twists"]})
    if user.target_zones == "Pecs" or add_all:
        zone_addons.append({"title": "Pecs Focus",  "exercises": ["Bench Press", "Pushups", "Dumbbell Fly"]})
    if user.target_zones == "Arms" or add_all:
        zone_addons.append({"title": "Arms Focus",  "exercises": ["Bicep Curls", "Hammer Curls", "Tricep Pushdowns"]})
    if user.target_zones == "Legs" or add_all:
        zone_addons.append({"title": "Legs Focus",  "exercises": ["Squats", "Lunges", "Romanian Deadlifts"]})

    return {
        "split":       split,
        "days":        days,
        "goal_notes":  goal_notes,
        "zone_addons": zone_addons
    }


# ============================================================================
#  MEAL PLAN GENERATOR
# ============================================================================

def generate_meal_plan(user: UserProfile) -> dict:

    # ── Convert weight to kg if imperial ──────────────────────────────────────
    weight_kg = user.weight * 0.453592 if user.unit_system == "imperial" else user.weight

    # ── TDEE multiplier based on activity level ───────────────────────────────
    multipliers = {
        "Sedentary":         14.0,
        "Lightly active":    15.0,
        "Moderately active": 15.5,
        "Very active":       16.0
    }
    multiplier = multipliers.get(user.activity_level, 15.0)
    tdee       = round(weight_kg * multiplier)

    # ── Calorie adjustment by goal ────────────────────────────────────────────
    offsets = {
        "Gain Muscle":             ( 300, "+300 calorie surplus for muscle gain"),
        "Lose Weight":             (-400, "-400 calorie deficit for fat loss"),
        "Lose Fat and Gain Muscle":(-100, "-100 calorie slight deficit (body recomposition)"),
        "Improve Overall Fitness": (   0, "Maintenance calories for overall fitness")
    }
    calorie_offset, cal_note = offsets.get(user.goal, (0, "Maintenance calories"))
    target_calories = tdee + calorie_offset

    # ── BMI calculation ───────────────────────────────────────────────────────
    if user.unit_system == "imperial":
        height_m = user.height * 0.0254    # total inches → metres
    else:
        height_m = user.height / 100.0     # cm → metres

    bmi      = weight_kg / (height_m ** 2) if height_m > 0 else 0
    bmi_note = ""
    if   bmi > 27:  bmi_note = "BMI > 27: Prioritise fat loss — deficit calories recommended."
    elif bmi >= 20: bmi_note = "BMI 20-25: Good range for muscle gain or recomposition."
    elif bmi > 0:   bmi_note = "BMI < 20: Calorie surplus recommended to support gains."

    # ── Macro guidance ────────────────────────────────────────────────────────
    macro_notes = {
        "Gain Muscle":              "High protein, high carbs.",
        "Lose Weight":              "High protein, moderate carbs, low sugar.",
        "Lose Fat and Gain Muscle": "High protein, moderate carbs, low sugar.",
        "Improve Overall Fitness":  "Balanced macros."
    }
    macro_note = macro_notes.get(user.goal, "Balanced macros.")

    # ── Meal templates ────────────────────────────────────────────────────────
    templates = {
        "Anything": {
            "breakfast": "Eggs, Oatmeal, Fruit",
            "lunch":     "Chicken, Rice, Vegetables",
            "dinner":    "Salmon, Potatoes, Salad",
            "snack":     "Greek Yogurt, Nuts",
            "note":      ""
        },
        "Keto": {
            "breakfast": "Eggs, Avocado, Bacon",
            "lunch":     "Chicken Salad with Olive Oil Dressing",
            "dinner":    "Steak, Broccoli, Butter",
            "snack":     "Cheese, Nuts",
            "note":      ""
        },
        "Paleo": {
            "breakfast": "Eggs, Sweet Potato, Fruit",
            "lunch":     "Chicken, Roasted Vegetables",
            "dinner":    "Salmon, Potatoes, Salad",
            "snack":     "Nuts, Fruit",
            "note":      ""
        },
        "Mediterranean": {
            "breakfast": "Greek Yogurt, Honey, Fruit",
            "lunch":     "Tuna Salad, Olive Oil, Whole Grain Bread",
            "dinner":    "Grilled Fish, Vegetables, Olive Oil",
            "snack":     "Nuts, Hummus",
            "note":      ""
        },
        "Pescatarian": {
            "breakfast": "Eggs, Oatmeal, Fruit",
            "lunch":     "Tuna / Salmon Bowl, Rice, Vegetables",
            "dinner":    "Grilled Fish, Potatoes, Salad",
            "snack":     "Greek Yogurt, Nuts",
            "note":      ""
        },
        "Vegetarian": {
            "breakfast": "Oatmeal, Almond Butter, Banana",
            "lunch":     "Lentil Bowl, Quinoa, Veggies",
            "dinner":    "Tofu Stir Fry, Rice",
            "snack":     "Greek Yogurt, Protein Shake",
            "note":      ""
        },
        "Vegan": {
            "breakfast": "Oats, Chia Seeds, Almond Milk",
            "lunch":     "Chickpea Salad, Whole Grain Bread",
            "dinner":    "Tofu / Tempeh, Brown Rice, Vegetables",
            "snack":     "Nuts, Fruit",
            "note":      ""
        },
        "Keto Vegan": {
            "breakfast": "Oats (small), Chia Seeds, Almond Milk",
            "lunch":     "Avocado Chickpea Salad (no bread)",
            "dinner":    "Tofu / Tempeh, Cauliflower Rice, Vegetables",
            "snack":     "Nuts, Seeds",
            "note":      "Keep carbs under 30g/day. Prioritise fats from avocado, nuts, and oils."
        },
        "Lactose-Free": {
            "breakfast": "Eggs, Oatmeal, Fruit",
            "lunch":     "Chicken, Rice, Vegetables",
            "dinner":    "Salmon, Potatoes, Salad",
            "snack":     "Dairy-free yogurt, Nuts",
            "note":      "Replace any dairy with lactose-free or plant-based alternatives."
        },
        "Gluten-Free": {
            "breakfast": "Eggs, Certified GF Oats, Fruit",
            "lunch":     "Chicken, Rice, Vegetables",
            "dinner":    "Salmon, Potatoes, Salad",
            "snack":     "Greek Yogurt, Nuts",
            "note":      "Swap oats and bread for certified gluten-free versions."
        }
    }

    meal_template = templates.get(user.diet, templates["Anything"])

    return {
        "activity_level":  user.activity_level,
        "tdee":            tdee,
        "target_calories": target_calories,
        "cal_note":        cal_note,
        "bmi":             round(bmi, 1),
        "bmi_note":        bmi_note,
        "macro_note":      macro_note,
        "meals":           meal_template
    }
