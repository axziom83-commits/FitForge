# ============================================================================
#  questions.py
#  Handles all user input. Each question uses a numbered menu so the user
#  never has to type freeform text. Returns a filled UserProfile object.
#  Equivalent to collectAnswers() in the C++ code.
# ============================================================================

from profile import UserProfile


# ── Helper ────────────────────────────────────────────────────────────────────
# Keeps asking until the user enters a valid number from the menu.

def ask(prompt, options):
    """
    Prints a numbered menu and returns the chosen string value.
    Keeps looping on invalid input.
    """
    print(f"\n{prompt}")
    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")

    while True:
        try:
            choice = int(input("Enter choice: "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            else:
                print(f"  Please enter a number between 1 and {len(options)}.")
        except ValueError:
            print("  Invalid input. Please enter a number.")


def ask_number(prompt):
    """
    Asks for a numeric value (int or float). Keeps looping on invalid input.
    """
    while True:
        try:
            return float(input(f"\n{prompt}"))
        except ValueError:
            print("  Invalid input. Please enter a number.")


# ── Main questionnaire function ───────────────────────────────────────────────

def collect_answers():
    user = UserProfile()

    print("\n====================================")
    print("      FITNESS PLAN GENERATOR")
    print("====================================")

    # ── Unit system ───────────────────────────────────────────────────────────
    user.unit_system = ask(
        "Which unit system do you prefer?",
        ["Metric (cm / kg)", "Imperial (ft & in / lbs)"]
    )
    # Simplify stored value
    user.unit_system = "metric" if "Metric" in user.unit_system else "imperial"

    # ── Age ───────────────────────────────────────────────────────────────────
    while True:
        try:
            age_input = int(input("\nEnter your age: "))
            if   14 <= age_input <= 17: user.age = "Minor";        print("Minor")
            elif 18 <= age_input <= 29: user.age = "Adult";        print("Adult")
            elif 30 <= age_input <= 39: user.age = "Mature";       print("You're getting old")
            elif 40 <= age_input <= 49: user.age = "Capable";      print("You're old")
            elif 50 <= age_input <= 64: user.age = "Parent";       print("Nearly a senior. Congratulations")
            elif age_input >= 65:       user.age = "Still kickin'"; print("You're a senior. Congratulations")
            else:
                print("  Age not in supported range (14+).")
                continue
            break
        except ValueError:
            print("  Please enter a valid age.")

    # ── Gender ────────────────────────────────────────────────────────────────
    user.gender = ask(
        "What is your gender?",
        ["Male", "Female"]
    )

    # ── Motivation ────────────────────────────────────────────────────────────
    user.motivation = ask(
        "What is your motivation to get in shape?",
        [
            "Look Better",
            "Get Stronger",
            "Feel Healthier and More Energetic",
            "Enjoy More Time With Loved Ones",
            "Other"
        ]
    )

    # ── Main Goal ─────────────────────────────────────────────────────────────
    user.goal = ask(
        "What is your main goal?",
        ["Gain Muscle", "Lose Weight", "Lose Fat and Gain Muscle", "Improve Overall Fitness"]
    )

    # ── Body Goal ─────────────────────────────────────────────────────────────
    user.body_goal = ask(
        "What is your body goal?",
        ["A Few Sizes Smaller", "Athletic", "Shredded", "Swole"]
    )

    # ── Current Build ─────────────────────────────────────────────────────────
    user.current_build = ask(
        "What is your current build?",
        ["Slender", "Medium Build", "Stocky", "Significantly Overweight"]
    )

    # ── Fitness Experience (body type) ────────────────────────────────────────
    user.fitness_experience = ask(
        "Which best describes your body?",
        [
            "I struggle to gain weight or muscle",
            "I gain and lose weight easily",
            "I gain weight fast but lose it slowly"
        ]
    )

    # ── Prior Best Shape ──────────────────────────────────────────────────────
    user.previous_best_shape = ask(
        "How long ago were you in the best shape of your life?",
        ["Less than a year ago", "1 to 2 years ago", "More than 3 years ago", "Never"]
    )

    # ── Familiarity With Working Out ──────────────────────────────────────────
    user.familiarity_with_working_out = ask(
        "How familiar are you with working out?",
        ["I am just starting out", "I have some experience", "I am proficient"]
    )

    # ── Prior Fails ───────────────────────────────────────────────────────────
    user.previous_fails = ask(
        "What stopped you from getting fit before?",
        ["Lack of motivation", "Didn't have a clear plan", "Lack of time", "Injuries or pain"]
    )

    # ── Target Zones ──────────────────────────────────────────────────────────
    user.target_zones = ask(
        "What are your target zones?",
        ["Belly", "Pecs", "Arms", "Legs", "All"]
    )

    # ── Days Per Week ─────────────────────────────────────────────────────────
    user.times_per_week = ask(
        "How many times per week would you like to train?",
        ["1-2 times", "3-4 times", "5+ times"]
    )

    # ── Time Per Workout ──────────────────────────────────────────────────────
    user.time_per_workout = ask(
        "How long do you want your workouts to be?",
        ["10-15 mins", "15-20 mins", "20-25 mins", "25+ mins"]
    )

    # ── Diet ──────────────────────────────────────────────────────────────────
    user.diet = ask(
        "What type of diet do you prefer?",
        [
            "I'll eat anything",
            "Keto",
            "Paleo",
            "Mediterranean",
            "Pescatarian",
            "Vegetarian",
            "Vegan",
            "Keto Vegan",
            "Lactose-Free",
            "Gluten-Free"
        ]
    )

    # ── Activity Level ────────────────────────────────────────────────────────
    user.activity_level = ask(
        "What is your current activity level?",
        [
            "Sedentary (little/no exercise)",
            "Lightly active (1-2x/week)",
            "Moderately active (3-4x/week)",
            "Very active (5+/week)"
        ]
    )
    # Simplify stored value
    user.activity_level = user.activity_level.split(" (")[0]

    # ── Height ────────────────────────────────────────────────────────────────
    if user.unit_system == "metric":
        user.height = ask_number("Enter your height (cm):")
    else:
        feet   = int(ask_number("Enter your height — Feet:"))
        inches = int(ask_number("Enter your height — Inches:"))
        user.height = float(feet * 12 + inches)   # stored as total inches

    # ── Weight ────────────────────────────────────────────────────────────────
    unit_label = "kg" if user.unit_system == "metric" else "lbs"
    user.weight      = ask_number(f"Enter your current weight ({unit_label}):")
    user.weight_goal = ask_number(f"Enter your goal weight ({unit_label}):")

    return user
