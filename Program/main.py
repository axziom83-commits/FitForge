# ============================================================================
#  main.py
#  Entry point. Runs the questionnaire, generates the plans, prints results
#  to the terminal, and saves them to fitness_plan.txt.
#  When you add a UI later, this file gets replaced by your UI entry point —
#  questions.py and generators.py stay exactly as they are.
# ============================================================================

from questions  import collect_answers
from generators import generate_workout, generate_meal_plan


# ── Helper — print to terminal and write to file at the same time ─────────────

def output(text, file):
    print(text, end="")
    file.write(text)


# ── Display workout plan ──────────────────────────────────────────────────────

def display_workout(plan, file):
    output("\n===================================\n", file)
    output("         YOUR WORKOUT PLAN\n",           file)
    output("===================================\n\n", file)

    output(f"Split: {plan['split']}\n\n", file)

    for day in plan["days"]:
        output(f"{day['title']}\n", file)
        for exercise in day["exercises"]:
            output(f"  - {exercise}\n", file)
        output("\n", file)

    output("--- Goal Adjustments ---\n", file)
    for note in plan["goal_notes"]:
        output(f"  {note}\n", file)

    for addon in plan["zone_addons"]:
        output(f"\n--- {addon['title']} Add-ons ---\n", file)
        for exercise in addon["exercises"]:
            output(f"  - {exercise}\n", file)


# ── Display meal plan ─────────────────────────────────────────────────────────

def display_meal_plan(plan, file):
    output("\n===================================\n", file)
    output("         YOUR MEAL PLAN\n",              file)
    output("===================================\n\n", file)

    output(f"Activity level:   {plan['activity_level']}\n",      file)
    output(f"TDEE estimate:    {plan['tdee']} kcal/day\n",        file)
    output(f"Target calories:  {plan['target_calories']} kcal/day\n", file)
    output(f"Adjustment:       {plan['cal_note']}\n",             file)
    if plan["bmi_note"]:
        output(f"BMI note:         {plan['bmi_note']}\n",         file)
    output(f"Macros:           {plan['macro_note']}\n\n",         file)

    output("--- Sample Daily Meal Template ---\n\n", file)
    meals = plan["meals"]
    output(f"Breakfast:  {meals['breakfast']}\n", file)
    output(f"Lunch:      {meals['lunch']}\n",     file)
    output(f"Dinner:     {meals['dinner']}\n",    file)
    output(f"Snack:      {meals['snack']}\n",     file)
    if meals["note"]:
        output(f"Note:       {meals['note']}\n",  file)


# ── Display profile summary ───────────────────────────────────────────────────

def display_profile(user, file):
    output("\n===================================\n", file)
    output("          YOUR PROFILE\n",               file)
    output("===================================\n",   file)

    output(f"Age group:        {user.age}\n",                          file)
    output(f"Gender:           {user.gender}\n",                       file)
    output(f"Motivation:       {user.motivation}\n",                   file)
    output(f"Main goal:        {user.goal}\n",                         file)
    output(f"Body goal:        {user.body_goal}\n",                    file)
    output(f"Current build:    {user.current_build}\n",                file)
    output(f"Body type:        {user.fitness_experience}\n",           file)
    output(f"Best shape:       {user.previous_best_shape}\n",          file)
    output(f"Experience:       {user.familiarity_with_working_out}\n", file)
    output(f"Prior obstacle:   {user.previous_fails}\n",               file)
    output(f"Target zones:     {user.target_zones}\n",                 file)
    output(f"Training days:    {user.times_per_week}\n",               file)
    output(f"Workout length:   {user.time_per_workout}\n",             file)
    output(f"Diet:             {user.diet}\n",                         file)
    output(f"Activity level:   {user.activity_level}\n",               file)

    if user.unit_system == "metric":
        output(f"Height:           {int(user.height)} cm\n",           file)
        output(f"Current weight:   {int(user.weight)} kg\n",           file)
        output(f"Goal weight:      {int(user.weight_goal)} kg\n",      file)
    else:
        total_inches = int(user.height)
        output(f"Height:           {total_inches // 12}ft {total_inches % 12}in\n", file)
        output(f"Current weight:   {int(user.weight)} lbs\n",          file)
        output(f"Goal weight:      {int(user.weight_goal)} lbs\n",     file)


# ── Entry point ───────────────────────────────────────────────────────────────

def main():
    # Collect all answers
    user = collect_answers()

    # Generate plans
    workout_plan  = generate_workout(user)
    meal_plan     = generate_meal_plan(user)

    # Open output file
    with open("fitness_plan.txt", "w") as f:
        display_profile(user, f)
        display_workout(workout_plan, f)
        display_meal_plan(meal_plan, f)

        output("\n===================================\n",      f)
        output("  Plan saved to fitness_plan.txt\n",          f)
        output("===================================\n\n",      f)


if __name__ == "__main__":
    main()
