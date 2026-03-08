# ============================================================================
#  profile.py
#  Defines the UserProfile dataclass — the single object that carries all
#  answers through the app. Equivalent to the C++ struct UserProfile.
# ============================================================================

from dataclasses import dataclass, field


@dataclass
class UserProfile:
    age:                        str = ""
    gender:                     str = ""
    motivation:                 str = ""
    goal:                       str = ""
    body_goal:                  str = ""
    current_build:              str = ""
    fitness_experience:         str = ""
    previous_best_shape:        str = ""
    familiarity_with_working_out: str = ""
    previous_fails:             str = ""
    target_zones:               str = ""
    times_per_week:             str = ""
    time_per_workout:           str = ""
    diet:                       str = ""
    unit_system:                str = ""
    activity_level:             str = ""

    height:      float = 0.0   # cm, or total inches if imperial
    weight:      float = 0.0   # kg or lbs
    weight_goal: float = 0.0
