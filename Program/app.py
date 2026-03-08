# ============================================================================
#  app.py  —  FitForge
#  Rebuilt with ttkbootstrap for a professional look.
#  Sidebar navigation, purple accent, body type silhouettes, fade transitions.
# ============================================================================

import tkinter as tk
from tkinter import Canvas
import ttkbootstrap as tb
from ttkbootstrap.constants import *
from datetime   import datetime, date
from profile    import UserProfile
from generators import generate_workout, generate_meal_plan
from data       import (save_profile, load_profile, save_plan_txt,
                        save_settings, load_settings,
                        load_streak, log_workout_today,
                        load_progress, log_weight, log_workout_session)

# ── Constants ─────────────────────────────────────────────────────────────────

APP_TITLE   = "FitForge"
APP_WIDTH   = 920
APP_HEIGHT  = 640
SIDEBAR_W   = 180
CONTENT_W   = APP_WIDTH - SIDEBAR_W

PURPLE      = "#7c3aed"
PURPLE_DARK = "#5b21b6"
PURPLE_SOFT = "#ede9fe"
MUTED       = "#6b7280"
CARD_DARK   = "#1e1e2e"
CARD_LIGHT  = "#f3f4f6"
BG_DARK     = "#13131f"
BG_LIGHT    = "#f9fafb"
TEXT_DARK   = "#e2e8f0"
TEXT_LIGHT  = "#1e293b"

# ── Questions ─────────────────────────────────────────────────────────────────

QUESTIONS = [
    {"title": "Unit System",       "prompt": "Which unit system do you prefer?",
     "field": "unit_system",       "type": "choice",
     "options": ["Metric (cm / kg)", "Imperial (ft & in / lbs)"],
     "store_as": {"Metric (cm / kg)": "metric", "Imperial (ft & in / lbs)": "imperial"}},
    {"title": "Age",               "prompt": "How old are you?",
     "field": "_age_raw",          "type": "number", "label": "Age (years)"},
    {"title": "Gender",            "prompt": "What is your gender?",
     "field": "gender",            "type": "choice",
     "options": ["Male", "Female"]},
    {"title": "Motivation",        "prompt": "What is your motivation to get in shape?",
     "field": "motivation",        "type": "choice",
     "options": ["Look Better","Get Stronger","Feel Healthier and More Energetic",
                 "Enjoy More Time With Loved Ones","Other"]},
    {"title": "Main Goal",         "prompt": "What is your main goal?",
     "field": "goal",              "type": "choice",
     "options": ["Gain Muscle","Lose Weight","Lose Fat and Gain Muscle","Improve Overall Fitness"]},
    {"title": "Body Goal",         "prompt": "What is your body goal?",
     "field": "body_goal",         "type": "choice",
     "options": ["A Few Sizes Smaller","Athletic","Shredded","Swole"]},
    {"title": "Current Build",     "prompt": "What is your current build?",
     "field": "current_build",     "type": "build_choice",
     "options": ["Slender","Medium Build","Stocky","Significantly Overweight"]},
    {"title": "Body Type",         "prompt": "Which best describes your body?",
     "field": "fitness_experience","type": "choice",
     "options": ["I struggle to gain weight or muscle",
                 "I gain and lose weight easily",
                 "I gain weight fast but lose it slowly"]},
    {"title": "Best Shape",        "prompt": "How long ago were you in the best shape of your life?",
     "field": "previous_best_shape","type": "choice",
     "options": ["Less than a year ago","1 to 2 years ago","More than 3 years ago","Never"]},
    {"title": "Experience",        "prompt": "How familiar are you with working out?",
     "field": "familiarity_with_working_out","type": "choice",
     "options": ["I am just starting out","I have some experience","I am proficient"]},
    {"title": "Previous Obstacle", "prompt": "What stopped you from getting fit before?",
     "field": "previous_fails",    "type": "choice",
     "options": ["Lack of motivation","Didn't have a clear plan","Lack of time","Injuries or pain"]},
    {"title": "Target Zones",      "prompt": "What are your target zones?",
     "field": "target_zones",      "type": "choice",
     "options": ["Belly","Pecs","Arms","Legs","All"]},
    {"title": "Training Days",     "prompt": "How many times per week would you like to train?",
     "field": "times_per_week",    "type": "choice",
     "options": ["1-2 times","3-4 times","5+ times"]},
    {"title": "Workout Length",    "prompt": "How long do you want your workouts to be?",
     "field": "time_per_workout",  "type": "choice",
     "options": ["10-15 mins","15-20 mins","20-25 mins","25+ mins"]},
    {"title": "Diet",              "prompt": "What type of diet do you prefer?",
     "field": "diet",              "type": "choice",
     "options": ["I'll eat anything","Keto","Paleo","Mediterranean","Pescatarian",
                 "Vegetarian","Vegan","Keto Vegan","Lactose-Free","Gluten-Free"]},
    {"title": "Activity Level",    "prompt": "What is your current activity level?",
     "field": "activity_level",    "type": "choice",
     "options": ["Sedentary","Lightly active","Moderately active","Very active"]},
    {"title": "Height",            "prompt": "What is your height?",
     "field": "_height_raw",       "type": "height"},
    {"title": "Current Weight",    "prompt": "What is your current weight?",
     "field": "weight",            "type": "number", "label": "Weight"},
    {"title": "Goal Weight",       "prompt": "What is your goal weight?",
     "field": "weight_goal",       "type": "number", "label": "Goal Weight"},
]


# ============================================================================
#  SILHOUETTE DRAWING
# ============================================================================

def draw_silhouette(canvas, build, x, y, color=PURPLE, scale=1.0):
    s = scale
    props = {
        "Slender":                 {"sw": 18, "tw": 14, "hw": 16, "lw": 8,  "h": 90},
        "Medium Build":            {"sw": 26, "tw": 20, "hw": 22, "lw": 10, "h": 90},
        "Stocky":                  {"sw": 34, "tw": 28, "hw": 30, "lw": 12, "h": 88},
        "Significantly Overweight":{"sw": 44, "tw": 38, "hw": 42, "lw": 14, "h": 86},
    }
    p  = props.get(build, props["Medium Build"])
    sw = p["sw"] * s
    tw = p["tw"] * s
    hw = p["hw"] * s
    lw = p["lw"] * s
    h  = p["h"]  * s

    hr     = 10 * s
    canvas.create_oval(x-hr, y, x+hr, y+hr*2, fill=color, outline="")
    nx     = 4 * s
    ny_top = y + hr*2
    ny_bot = ny_top + 6*s
    canvas.create_rectangle(x-nx, ny_top, x+nx, ny_bot, fill=color, outline="")
    ty_top = ny_bot
    ty_bot = ty_top + h*0.38
    canvas.create_polygon(x-sw, ty_top, x+sw, ty_top,
                          x+tw, ty_bot, x-tw, ty_bot, fill=color, outline="")
    hy_top = ty_bot
    hy_bot = hy_top + h*0.12
    canvas.create_polygon(x-tw, hy_top, x+tw, hy_top,
                          x+hw, hy_bot, x-hw, hy_bot, fill=color, outline="")
    ly_top = hy_bot
    ly_bot = ly_top + h*0.42
    canvas.create_polygon(x-hw, ly_top, x-lw*0.2, ly_top,
                          x-lw*0.4, ly_bot, x-hw+lw, ly_bot, fill=color, outline="")
    canvas.create_polygon(x+lw*0.2, ly_top, x+hw, ly_top,
                          x+hw-lw, ly_bot, x+lw*0.4, ly_bot, fill=color, outline="")
    ay_top = ty_top + 4*s
    ay_bot = ty_bot + h*0.18
    aw     = 6*s
    canvas.create_polygon(x-sw, ay_top, x-sw-aw, ay_top,
                          x-sw-aw*1.2, ay_bot, x-sw+aw*0.3, ay_bot, fill=color, outline="")
    canvas.create_polygon(x+sw, ay_top, x+sw+aw, ay_top,
                          x+sw+aw*1.2, ay_bot, x+sw-aw*0.3, ay_bot, fill=color, outline="")


# ============================================================================
#  MAIN APP
# ============================================================================

class FitForge(tb.Window):

    def __init__(self):
        self.settings      = load_settings()
        self.current_theme = self.settings.get("theme", "darkly")
        super().__init__(themename=self.current_theme)

        self.title(APP_TITLE)
        self.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        self.resizable(False, False)

        self.user           = UserProfile()
        self.current_step   = 0
        self.selected_value = None
        self._nav_buttons   = {}
        self._sidebar       = None
        self._content       = None
        self._current_screen = None

        self._setup_layout()

        existing = load_profile()
        if existing:
            self.user = existing
            self._show_sidebar()
            self.show_dashboard()
        else:
            self._hide_sidebar()
            self.build_question_screen()

    # ── Layout ────────────────────────────────────────────────────────────────

    def _setup_layout(self):
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self._sidebar = tk.Frame(self, width=SIDEBAR_W, bg=PURPLE_DARK)
        self._sidebar.grid(row=0, column=0, sticky="ns")
        self._sidebar.grid_propagate(False)
        self._content = tk.Frame(self, bg=self._bg())
        self._content.grid(row=0, column=1, sticky="nsew")

    def _bg(self):
        return BG_DARK if "dark" in self.current_theme else BG_LIGHT

    def _fg(self):
        return TEXT_DARK if "dark" in self.current_theme else TEXT_LIGHT

    def _card_bg(self):
        return CARD_DARK if "dark" in self.current_theme else CARD_LIGHT

    def _hide_sidebar(self):
        self._sidebar.grid_remove()

    def _show_sidebar(self):
        self._sidebar.grid()
        self._build_sidebar()

    # ── Sidebar ───────────────────────────────────────────────────────────────

    def _build_sidebar(self):
        for w in self._sidebar.winfo_children():
            w.destroy()
        logo = tk.Frame(self._sidebar, bg=PURPLE_DARK, pady=20)
        logo.pack(fill="x")
        tk.Label(logo, text="💪", font=("Segoe UI", 26),
                 bg=PURPLE_DARK, fg="white").pack()
        tk.Label(logo, text="FitForge", font=("Segoe UI", 15, "bold"),
                 bg=PURPLE_DARK, fg="white").pack()
        tk.Frame(self._sidebar, height=1, bg="#9f67ff").pack(fill="x", padx=16, pady=4)

        nav = [("🏠", "Home",        self.show_dashboard),
               ("📋", "My Plan",     self.show_results),
               ("📈", "Progress",    self.show_progress),
               ("✏️", "Edit Profile", self._restart)]
        self._nav_buttons = {}
        for icon, label, cmd in nav:
            btn = tk.Button(self._sidebar,
                            text=f"  {icon}  {label}",
                            font=("Segoe UI", 11),
                            bg=PURPLE_DARK, fg="white",
                            activebackground=PURPLE, activeforeground="white",
                            relief="flat", bd=0, anchor="w",
                            padx=12, pady=10, cursor="hand2",
                            command=cmd)
            btn.pack(fill="x", pady=1)
            self._nav_buttons[label] = btn

        tk.Frame(self._sidebar, bg=PURPLE_DARK).pack(expand=True, fill="both")
        tk.Button(self._sidebar, text="🌙 / ☀️  Theme",
                  font=("Segoe UI", 10),
                  bg=PURPLE_DARK, fg="#c4b5fd",
                  activebackground=PURPLE, activeforeground="white",
                  relief="flat", bd=0, anchor="w",
                  padx=12, pady=8, cursor="hand2",
                  command=self._toggle_theme).pack(fill="x", side="bottom", pady=(0, 8))

    def _highlight_nav(self, label):
        for name, btn in self._nav_buttons.items():
            btn.configure(bg=PURPLE if name == label else PURPLE_DARK)

    # ── Theme ─────────────────────────────────────────────────────────────────

    def _toggle_theme(self):
        self.current_theme = "flatly" if "dark" in self.current_theme else "darkly"
        self.style.theme_use(self.current_theme)
        save_settings({"theme": self.current_theme})
        self._content.configure(bg=self._bg())
        self._build_sidebar()
        if self._current_screen:
            self._current_screen()

    # ── Content helpers ───────────────────────────────────────────────────────

    def _clear_content(self):
        for w in self._content.winfo_children():
            w.destroy()
        self._content.configure(bg=self._bg())

    def _fade_in(self, widget, step=0):
        if step <= 5:
            self.attributes("-alpha", 0.6 + step * 0.08)
            self.after(20, lambda: self._fade_in(widget, step + 1))
        else:
            self.attributes("-alpha", 1.0)

    def _card(self, parent, **kw):
        kw.setdefault("bg", self._card_bg())
        kw.setdefault("highlightbackground", PURPLE)
        kw.setdefault("highlightthickness", 1)
        kw.setdefault("relief", "flat")
        return tk.Frame(parent, **kw)

    def _button(self, parent, text, command, primary=True, width=16, **kw):
        return tk.Button(parent, text=text, command=command,
                         font=("Segoe UI", 11, "bold" if primary else "normal"),
                         bg=PURPLE if primary else self._card_bg(),
                         fg="white" if primary else self._fg(),
                         activebackground=PURPLE_DARK if primary else PURPLE_SOFT,
                         activeforeground="white" if primary else self._fg(),
                         relief="flat", bd=0, cursor="hand2",
                         padx=14, pady=7, width=width, **kw)

    # =========================================================================
    #  QUESTIONNAIRE
    # =========================================================================

    def build_question_screen(self):
        self._current_screen = self.build_question_screen
        self._clear_content()
        self._fade_in(self._content)
        q     = QUESTIONS[self.current_step]
        total = len(QUESTIONS)
        bg    = self._bg()

        # Header
        hdr = tk.Frame(self._content, bg=PURPLE_DARK, height=56)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)
        tk.Label(hdr, text="💪  FitForge Setup",
                 font=("Segoe UI", 13, "bold"),
                 bg=PURPLE_DARK, fg="white").pack(side="left", padx=20, pady=14)
        tk.Label(hdr, text=f"{self.current_step + 1} / {total}",
                 font=("Segoe UI", 10),
                 bg=PURPLE_DARK, fg="#c4b5fd").pack(side="right", padx=20)

        # Progress bar
        pb = tk.Canvas(self._content, height=5, bg="#2d2d3d"
                       if "dark" in self.current_theme else "#e5e7eb",
                       highlightthickness=0)
        pb.pack(fill="x")
        pb.update_idletasks()
        w = pb.winfo_width() or APP_WIDTH
        pb.create_rectangle(0, 0, int(w * self.current_step / total), 5,
                             fill=PURPLE, outline="")

        # Body
        body = tk.Frame(self._content, bg=bg, padx=32, pady=20)
        body.pack(fill="both", expand=True)
        tk.Label(body, text=q["title"].upper(),
                 font=("Segoe UI", 9, "bold"),
                 bg=bg, fg=PURPLE).pack(anchor="w")
        tk.Label(body, text=q["prompt"],
                 font=("Segoe UI", 17, "bold"),
                 bg=bg, fg=self._fg(), wraplength=CONTENT_W - 80).pack(anchor="w", pady=(4, 18))

        if   q["type"] == "choice":       self._build_choice(body, q)
        elif q["type"] == "build_choice": self._build_silhouette_choice(body, q)
        elif q["type"] == "number":       self._build_number(body, q)
        elif q["type"] == "height":       self._build_height(body, q)

        if self.current_step > 0:
            bf = tk.Frame(self._content, bg=bg, pady=8)
            bf.pack(fill="x", side="bottom")
            self._button(bf, "← Back", self.go_back,
                         primary=False, width=10).pack(side="left", padx=32)

    def _build_choice(self, parent, q):
        self.choice_btns = {}
        for opt in q["options"]:
            btn = tk.Button(parent, text=opt,
                            font=("Segoe UI", 12),
                            bg=self._card_bg(), fg=self._fg(),
                            activebackground=PURPLE, activeforeground="white",
                            relief="flat", bd=0, anchor="w",
                            highlightbackground=PURPLE, highlightthickness=1,
                            padx=16, pady=10, cursor="hand2",
                            command=lambda o=opt: self._select_option(o, q))
            btn.pack(fill="x", pady=4)
            self.choice_btns[opt] = btn

    def _build_silhouette_choice(self, parent, q):
        self.choice_btns = {}
        grid = tk.Frame(parent, bg=parent.cget("bg"))
        grid.pack(fill="both", expand=True)
        for i, build in enumerate(q["options"]):
            cf = self._card(grid, cursor="hand2")
            cf.grid(row=0, column=i, padx=8, pady=4, sticky="nsew")
            grid.columnconfigure(i, weight=1)
            sil = tk.Canvas(cf, width=100, height=140,
                            bg=cf.cget("bg"), highlightthickness=0)
            sil.pack(pady=(12, 4))
            draw_silhouette(sil, build, 50, 8, color=MUTED)
            tk.Label(cf, text=build, font=("Segoe UI", 10, "bold"),
                     bg=cf.cget("bg"), fg=self._fg(),
                     wraplength=90, justify="center").pack(pady=(0, 10))
            def make_sel(b=build): return lambda e: self._select_silhouette(b, q)
            for widget in [cf, sil] + list(cf.winfo_children()):
                widget.bind("<Button-1>", make_sel())
            self.choice_btns[build] = cf

    def _select_silhouette(self, option, q):
        for opt, frame in self.choice_btns.items():
            selected = opt == option
            frame.configure(highlightthickness=3 if selected else 1,
                            bg=("#3b1f6e" if selected else self._card_bg())
                            if "dark" in self.current_theme
                            else (PURPLE_SOFT if selected else self._card_bg()))
            for child in frame.winfo_children():
                child.configure(bg=frame.cget("bg"))
                if isinstance(child, tk.Canvas):
                    child.delete("all")
                    draw_silhouette(child, opt, 50, 8,
                                   color=PURPLE if selected else MUTED)
        self.selected_value = option
        self.after(350, lambda: self._commit_choice(q))

    def _build_number(self, parent, q):
        unit = ""
        if q["field"] in ("weight", "weight_goal"):
            unit = "kg" if self.user.unit_system == "metric" else "lbs"
        lbl = f"{q['label']} ({unit})" if unit else q["label"]
        tk.Label(parent, text=lbl, font=("Segoe UI", 12),
                 bg=parent.cget("bg"), fg=self._fg()).pack(anchor="w")
        row = tk.Frame(parent, bg=parent.cget("bg"))
        row.pack(anchor="w", pady=(6, 0))
        self.number_var = tk.StringVar()
        e = tk.Entry(row, textvariable=self.number_var,
                     font=("Segoe UI", 14), bg=self._card_bg(), fg=self._fg(),
                     insertbackground=self._fg(), relief="flat",
                     highlightbackground=PURPLE, highlightthickness=1, width=14)
        e.pack(side="left", ipady=8, padx=(0, 12))
        e.focus()
        self._button(row, "Next →", lambda: self._commit_number(q),
                     width=10).pack(side="left")
        e.bind("<Return>", lambda _: self._commit_number(q))

    def _build_height(self, parent, q):
        bg = parent.cget("bg")
        if self.user.unit_system == "metric":
            tk.Label(parent, text="Height (cm)", font=("Segoe UI", 12),
                     bg=bg, fg=self._fg()).pack(anchor="w")
            row = tk.Frame(parent, bg=bg)
            row.pack(anchor="w", pady=(6, 0))
            self.height_var = tk.StringVar()
            e = tk.Entry(row, textvariable=self.height_var,
                         font=("Segoe UI", 14), bg=self._card_bg(), fg=self._fg(),
                         insertbackground=self._fg(), relief="flat",
                         highlightbackground=PURPLE, highlightthickness=1, width=10)
            e.pack(side="left", ipady=8, padx=(0, 12))
            e.focus()
            self._button(row, "Next →", self._commit_height_metric,
                         width=10).pack(side="left")
            e.bind("<Return>", lambda _: self._commit_height_metric())
        else:
            row = tk.Frame(parent, bg=bg)
            row.pack(anchor="w", pady=(6, 0))
            self.feet_var   = tk.StringVar()
            self.inches_var = tk.StringVar()
            for lbl, var in [("Feet", self.feet_var), ("Inches", self.inches_var)]:
                tk.Label(row, text=lbl, font=("Segoe UI", 12),
                         bg=bg, fg=self._fg()).pack(side="left", padx=(0, 4))
                tk.Entry(row, textvariable=var, font=("Segoe UI", 14),
                         bg=self._card_bg(), fg=self._fg(),
                         insertbackground=self._fg(), relief="flat",
                         highlightbackground=PURPLE, highlightthickness=1,
                         width=5).pack(side="left", ipady=8, padx=(0, 14))
            self._button(row, "Next →", self._commit_height_imperial,
                         width=10).pack(side="left")

    def _select_option(self, option, q):
        for opt, btn in self.choice_btns.items():
            btn.configure(bg=PURPLE if opt == option else self._card_bg(),
                          fg="white" if opt == option else self._fg())
        self.selected_value = option
        self.after(300, lambda: self._commit_choice(q))

    def _commit_choice(self, q):
        if not self.selected_value:
            return
        setattr(self.user, q["field"],
                q.get("store_as", {}).get(self.selected_value, self.selected_value))
        self._advance()

    def _commit_number(self, q):
        try:
            val = float(self.number_var.get())
        except ValueError:
            self._show_error("Please enter a valid number.")
            return
        if q["field"] == "_age_raw":
            a = int(val)
            if   14 <= a <= 17: self.user.age = "Minor"
            elif 18 <= a <= 29: self.user.age = "Adult"
            elif 30 <= a <= 39: self.user.age = "Mature"
            elif 40 <= a <= 49: self.user.age = "Capable"
            elif 50 <= a <= 64: self.user.age = "Parent"
            elif a >= 65:       self.user.age = "Still kickin'"
            else: self._show_error("Please enter an age of 14 or older."); return
        else:
            setattr(self.user, q["field"], val)
        self._advance()

    def _commit_height_metric(self):
        try:
            self.user.height = float(self.height_var.get()); self._advance()
        except ValueError:
            self._show_error("Please enter a valid number.")

    def _commit_height_imperial(self):
        try:
            self.user.height = float(int(self.feet_var.get())*12 +
                                     int(self.inches_var.get())); self._advance()
        except ValueError:
            self._show_error("Please enter valid feet and inches.")

    def _show_error(self, msg):
        for w in self._content.winfo_children():
            if getattr(w, "_err", False): w.destroy()
        lbl = tk.Label(self._content, text=f"⚠  {msg}",
                       font=("Segoe UI", 11), bg=self._bg(), fg="#ef4444")
        lbl._err = True
        lbl.pack(padx=32, anchor="w")

    def _advance(self):
        self.current_step  += 1
        self.selected_value = None
        if self.current_step >= len(QUESTIONS):
            self._finish()
        else:
            self.build_question_screen()

    def go_back(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.build_question_screen()

    def _finish(self):
        save_profile(self.user)
        self._show_sidebar()
        self.show_dashboard()

    # =========================================================================
    #  DASHBOARD
    # =========================================================================

    def show_dashboard(self):
        self._current_screen = self.show_dashboard
        self._clear_content()
        self._fade_in(self._content)
        self._highlight_nav("Home")

        wp   = generate_workout(self.user)
        mp   = generate_meal_plan(self.user)
        sk   = load_streak()
        bg   = self._bg()

        # Header
        hdr = tk.Frame(self._content, bg=PURPLE_DARK, height=56)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        hour = datetime.now().hour
        greet = "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"
        tk.Label(hdr, text=f"{greet} 👋", font=("Segoe UI", 15, "bold"),
                 bg=PURPLE_DARK, fg="white").pack(side="left", padx=20, pady=14)
        tk.Label(hdr, text=f"Goal: {self.user.goal}", font=("Segoe UI", 10),
                 bg=PURPLE_DARK, fg="#c4b5fd").pack(side="right", padx=20)

        # Cards
        grid = tk.Frame(self._content, bg=bg, padx=18, pady=14)
        grid.pack(fill="both", expand=True)
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        # Card 1 — Workout
        c1 = self._card(grid)
        c1.grid(row=0, column=0, padx=8, pady=8, sticky="nsew")
        tk.Label(c1, text="🏋️  TODAY'S WORKOUT", font=("Segoe UI", 9, "bold"),
                 bg=c1.cget("bg"), fg=PURPLE).pack(anchor="w", padx=14, pady=(14, 2))
        tk.Label(c1, text=wp["split"], font=("Segoe UI", 13, "bold"),
                 bg=c1.cget("bg"), fg=self._fg(), wraplength=200).pack(anchor="w", padx=14)
        if wp["days"]:
            d = wp["days"][0]
            tk.Label(c1, text=d["title"], font=("Segoe UI", 10),
                     bg=c1.cget("bg"), fg=PURPLE).pack(anchor="w", padx=14, pady=(6, 0))
            tk.Label(c1, text=",  ".join(d["exercises"][:3]) + "…",
                     font=("Segoe UI", 10), bg=c1.cget("bg"), fg=MUTED,
                     wraplength=200).pack(anchor="w", padx=14)
        self._button(c1, "View Full Plan →", self.show_results,
                     width=16).pack(anchor="w", padx=14, pady=12)

        # Card 2 — Calories
        c2 = self._card(grid)
        c2.grid(row=0, column=1, padx=8, pady=8, sticky="nsew")
        tk.Label(c2, text="🔥  DAILY CALORIES", font=("Segoe UI", 9, "bold"),
                 bg=c2.cget("bg"), fg=PURPLE).pack(anchor="w", padx=14, pady=(14, 2))
        tk.Label(c2, text=f"{mp['target_calories']} kcal",
                 font=("Segoe UI", 26, "bold"),
                 bg=c2.cget("bg"), fg=PURPLE).pack(anchor="w", padx=14)
        tk.Label(c2, text=mp["cal_note"], font=("Segoe UI", 10),
                 bg=c2.cget("bg"), fg=MUTED, wraplength=200).pack(anchor="w", padx=14, pady=(4, 2))
        tk.Label(c2, text=f"Macros: {mp['macro_note']}", font=("Segoe UI", 10),
                 bg=c2.cget("bg"), fg=MUTED, wraplength=200).pack(anchor="w", padx=14, pady=(0, 14))

        # Card 3 — Streak
        c3 = self._card(grid)
        c3.grid(row=1, column=0, padx=8, pady=8, sticky="nsew")
        tk.Label(c3, text="⚡  STREAK", font=("Segoe UI", 9, "bold"),
                 bg=c3.cget("bg"), fg=PURPLE).pack(anchor="w", padx=14, pady=(14, 2))
        self._streak_lbl = tk.Label(c3, text=f"{sk['current_streak']} days",
                 font=("Segoe UI", 26, "bold"), bg=c3.cget("bg"), fg=PURPLE)
        self._streak_lbl.pack(anchor="w", padx=14)
        self._best_lbl = tk.Label(c3, text=f"Best: {sk['longest_streak']} days",
                 font=("Segoe UI", 10), bg=c3.cget("bg"), fg=MUTED)
        self._best_lbl.pack(anchor="w", padx=14, pady=(2, 8))
        already = sk["last_logged"] == date.today().isoformat()
        self._log_btn = self._button(c3,
            "✔  Logged today" if already else "＋  Log Today's Workout",
            lambda: self._log_dash(sk), width=20)
        self._log_btn.pack(anchor="w", padx=14, pady=(0, 14))
        if already: self._log_btn.configure(bg=MUTED, state="disabled")

        # Card 4 — Quick Stats
        c4 = self._card(grid)
        c4.grid(row=1, column=1, padx=8, pady=8, sticky="nsew")
        tk.Label(c4, text="📊  QUICK STATS", font=("Segoe UI", 9, "bold"),
                 bg=c4.cget("bg"), fg=PURPLE).pack(anchor="w", padx=14, pady=(14, 6))
        prog       = load_progress()
        unit       = "kg" if self.user.unit_system == "metric" else "lbs"
        wlog       = prog["weight_log"]
        cur_weight = wlog[-1]["weight"] if wlog else self.user.weight
        for lbl, val in [("Workouts logged", str(len(prog["workout_log"]))),
                         ("Current weight",  f"{cur_weight} {unit}"),
                         ("Goal weight",     f"{self.user.weight_goal} {unit}"),
                         ("Diet",            self.user.diet)]:
            row = tk.Frame(c4, bg=c4.cget("bg"))
            row.pack(fill="x", padx=14, pady=2)
            tk.Label(row, text=lbl, font=("Segoe UI", 10), fg=MUTED,
                     bg=c4.cget("bg"), width=16, anchor="w").pack(side="left")
            tk.Label(row, text=val, font=("Segoe UI", 10, "bold"),
                     bg=c4.cget("bg"), fg=self._fg()).pack(side="left")
        tk.Frame(c4, bg=c4.cget("bg"), height=8).pack()

    def _log_dash(self, _):
        new = log_workout_today()
        self._streak_lbl.configure(text=f"{new['current_streak']} days")
        self._best_lbl.configure(text=f"Best: {new['longest_streak']} days")
        self._log_btn.configure(text="✔  Logged today", bg=MUTED, state="disabled")

    # =========================================================================
    #  PLAN RESULTS
    # =========================================================================

    def show_results(self):
        self._current_screen = self.show_results
        self._clear_content()
        self._fade_in(self._content)
        self._highlight_nav("My Plan")

        wp = generate_workout(self.user)
        mp = generate_meal_plan(self.user)
        bg = self._bg()

        hdr = tk.Frame(self._content, bg=PURPLE_DARK, height=56)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        tk.Label(hdr, text="📋  Your Fitness Plan", font=("Segoe UI", 14, "bold"),
                 bg=PURPLE_DARK, fg="white").pack(side="left", padx=20, pady=14)
        self._button(hdr, "💾 Save to File",
                     lambda: self._save_plan(wp, mp), width=14).pack(side="right", padx=20, pady=10)

        outer  = tk.Frame(self._content, bg=bg)
        outer.pack(fill="both", expand=True)
        cv     = tk.Canvas(outer, bg=bg, highlightthickness=0)
        sb     = tk.Scrollbar(outer, orient="vertical", command=cv.yview)
        cv.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        cv.pack(side="left", fill="both", expand=True)
        inner  = tk.Frame(cv, bg=bg, padx=24, pady=16)
        cv.create_window((0, 0), window=inner, anchor="nw")
        inner.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))

        self._sec(inner, "💪  Workout Plan")
        self._row(inner, "Split", wp["split"])
        for day in wp["days"]:
            self._sub(inner, day["title"])
            for ex in day["exercises"]: self._bul(inner, ex)
        self._sec(inner, "🎯  Goal Adjustments")
        for n in wp["goal_notes"]: self._bul(inner, n)
        if wp["zone_addons"]:
            self._sec(inner, "📍  Target Zone Add-ons")
            for a in wp["zone_addons"]:
                self._sub(inner, a["title"])
                for ex in a["exercises"]: self._bul(inner, ex)
        self._sec(inner, "🥗  Meal Plan")
        self._row(inner, "Target Calories", f"{mp['target_calories']} kcal/day")
        self._row(inner, "Adjustment",      mp["cal_note"])
        self._row(inner, "Macros",          mp["macro_note"])
        if mp["bmi_note"]: self._row(inner, "BMI Note", mp["bmi_note"])
        self._sub(inner, "Daily Meals")
        meals = mp["meals"]
        for k, v in [("Breakfast", meals["breakfast"]), ("Lunch", meals["lunch"]),
                     ("Dinner", meals["dinner"]),        ("Snack", meals["snack"])]:
            self._row(inner, k, v)
        if meals["note"]: self._row(inner, "Note", meals["note"])

    def _sec(self, p, t):
        tk.Label(p, text=t, font=("Segoe UI", 13, "bold"),
                 bg=p.cget("bg"), fg=PURPLE).pack(anchor="w", pady=(14, 2))
        tk.Frame(p, height=1, bg=PURPLE).pack(fill="x", pady=(0, 4))

    def _sub(self, p, t):
        tk.Label(p, text=t, font=("Segoe UI", 11, "bold"),
                 bg=p.cget("bg"), fg=self._fg()).pack(anchor="w", pady=(8, 2), padx=10)

    def _bul(self, p, t):
        tk.Label(p, text=f"  •  {t}", font=("Segoe UI", 10),
                 bg=p.cget("bg"), fg=self._fg()).pack(anchor="w", padx=22)

    def _row(self, p, lbl, val):
        r = tk.Frame(p, bg=p.cget("bg"))
        r.pack(fill="x", pady=2)
        tk.Label(r, text=f"{lbl}:", font=("Segoe UI", 10, "bold"),
                 bg=r.cget("bg"), fg=self._fg(), width=18, anchor="w").pack(side="left")
        tk.Label(r, text=val, font=("Segoe UI", 10),
                 bg=r.cget("bg"), fg=MUTED, wraplength=480, justify="left").pack(side="left")

    def _save_plan(self, wp, mp):
        lines = ["FITFORGE — YOUR PLAN\n" + "="*40 + "\n",
                 f"Split: {wp['split']}\n"]
        for d in wp["days"]:
            lines += [f"\n{d['title']}\n"] + [f"  - {e}\n" for e in d["exercises"]]
        lines += ["\nMEAL PLAN\n" + "="*40 + "\n",
                  f"Calories: {mp['target_calories']} kcal/day\n"]
        m = mp["meals"]
        lines += [f"Breakfast: {m['breakfast']}\n", f"Lunch: {m['lunch']}\n",
                  f"Dinner: {m['dinner']}\n",       f"Snack: {m['snack']}\n"]
        path = save_plan_txt("".join(lines))
        pop  = tb.Toplevel(self)
        pop.title("Saved"); pop.geometry("380x110")
        tk.Label(pop, text=f"✔  Saved to:\n{path}",
                 font=("Segoe UI", 11), wraplength=340).pack(pady=16)
        tb.Button(pop, text="OK", bootstyle="success", command=pop.destroy).pack()

    # =========================================================================
    #  PROGRESS
    # =========================================================================

    def show_progress(self):
        self._current_screen = self.show_progress
        self._clear_content()
        self._fade_in(self._content)
        self._highlight_nav("Progress")
        bg = self._bg()

        hdr = tk.Frame(self._content, bg=PURPLE_DARK, height=56)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        tk.Label(hdr, text="📈  Progress Tracking", font=("Segoe UI", 14, "bold"),
                 bg=PURPLE_DARK, fg="white").pack(side="left", padx=20, pady=14)

        tab_bar = tk.Frame(self._content, bg=self._card_bg(), height=44)
        tab_bar.pack(fill="x"); tab_bar.pack_propagate(False)
        self._ptabs = {}
        for lbl, key in [("Weight","weight"),("Workouts","workouts"),("Log Workout","log")]:
            btn = tk.Button(tab_bar, text=lbl, font=("Segoe UI", 11),
                            bg=self._card_bg(), fg=PURPLE,
                            activebackground=PURPLE, activeforeground="white",
                            relief="flat", bd=0, padx=20, cursor="hand2",
                            command=lambda k=key: self._ptab(k))
            btn.pack(side="left", fill="y")
            self._ptabs[key] = btn

        self._pc = tk.Frame(self._content, bg=bg, padx=20, pady=12)
        self._pc.pack(fill="both", expand=True)
        self._ptab("weight")

    def _ptab(self, tab):
        for k, b in self._ptabs.items():
            b.configure(bg=PURPLE if k==tab else self._card_bg(),
                        fg="white" if k==tab else PURPLE)
        for w in self._pc.winfo_children(): w.destroy()
        if   tab == "weight":   self._pt_weight()
        elif tab == "workouts": self._pt_workouts()
        elif tab == "log":      self._pt_log()

    def _pt_weight(self):
        p    = self._pc
        data = load_progress()
        log  = data["weight_log"]
        unit = "kg" if self.user.unit_system == "metric" else "lbs"

        ec = self._card(p)
        ec.pack(fill="x", pady=(0, 12))
        tk.Label(ec, text=f"Log today's weight ({unit})",
                 font=("Segoe UI", 11, "bold"),
                 bg=ec.cget("bg"), fg=self._fg()).pack(anchor="w", padx=14, pady=(12,4))
        row = tk.Frame(ec, bg=ec.cget("bg"))
        row.pack(anchor="w", padx=14, pady=(0, 12))
        self._wv = tk.StringVar()
        tk.Entry(row, textvariable=self._wv, font=("Segoe UI", 13),
                 bg=self._bg(), fg=self._fg(), insertbackground=self._fg(),
                 relief="flat", highlightbackground=PURPLE, highlightthickness=1,
                 width=10).pack(side="left", ipady=6, padx=(0,10))
        self._button(row, "Log", self._do_log_weight, width=8).pack(side="left")

        if not log:
            tk.Label(p, text="No entries yet. Log your first weight above.",
                     font=("Segoe UI", 11), bg=p.cget("bg"), fg=MUTED).pack(pady=30)
            return

        self._line_graph(p, [e["date"] for e in log], [e["weight"] for e in log],
                         unit, "Weight Over Time", self.user.weight_goal)
        tk.Label(p, text="Recent entries", font=("Segoe UI", 11, "bold"),
                 bg=p.cget("bg"), fg=self._fg()).pack(anchor="w", pady=(10,4))
        for e in reversed(log[-8:]):
            r = tk.Frame(p, bg=p.cget("bg"))
            r.pack(fill="x", pady=1)
            tk.Label(r, text=e["date"], font=("Segoe UI",10), fg=MUTED,
                     bg=p.cget("bg"), width=12).pack(side="left")
            tk.Label(r, text=f"{e['weight']} {unit}", font=("Segoe UI",10,"bold"),
                     bg=p.cget("bg"), fg=self._fg()).pack(side="left")

    def _do_log_weight(self):
        try:
            log_weight(float(self._wv.get())); self._ptab("weight")
        except ValueError:
            self._show_error("Please enter a valid number.")

    def _pt_workouts(self):
        p    = self._pc
        data = load_progress()
        log  = data["workout_log"]
        if not log:
            tk.Label(p, text="No workouts logged yet.",
                     font=("Segoe UI", 12), bg=p.cget("bg"), fg=MUTED).pack(pady=60)
            return
        from collections import Counter
        weeks = Counter()
        for e in log:
            weeks[datetime.strptime(e["date"],"%Y-%m-%d").strftime("%Y-W%W")] += 1
        sw = sorted(weeks.items())
        if len(sw) >= 2:
            self._bar_graph(p, [w[0] for w in sw], [w[1] for w in sw],
                            "Workouts", "Workouts Per Week")
        tk.Label(p, text="Recent Sessions", font=("Segoe UI",11,"bold"),
                 bg=p.cget("bg"), fg=self._fg()).pack(anchor="w", pady=(10,4))
        outer = tk.Frame(p, bg=p.cget("bg")); outer.pack(fill="both", expand=True)
        cv = tk.Canvas(outer, bg=p.cget("bg"), highlightthickness=0)
        sb = tk.Scrollbar(outer, orient="vertical", command=cv.yview)
        cv.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y"); cv.pack(side="left", fill="both", expand=True)
        inn = tk.Frame(cv, bg=p.cget("bg"))
        cv.create_window((0,0), window=inn, anchor="nw")
        inn.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
        for e in reversed(log[-12:]):
            card = self._card(inn); card.pack(fill="x", pady=4)
            tk.Label(card, text=e["date"], font=("Segoe UI",9), fg=MUTED,
                     bg=card.cget("bg")).pack(anchor="w", padx=12, pady=(8,0))
            tk.Label(card, text=e["day"], font=("Segoe UI",11,"bold"),
                     bg=card.cget("bg"), fg=self._fg()).pack(anchor="w", padx=12)
            tk.Label(card, text=",  ".join(f"{x['name']} {x['sets']}×{x['reps']}"
                                           for x in e["exercises"]),
                     font=("Segoe UI",9), fg=MUTED, bg=card.cget("bg"),
                     wraplength=560).pack(anchor="w", padx=12, pady=(0,8))

    def _pt_log(self):
        p  = self._pc
        wp = generate_workout(self.user)
        bg = p.cget("bg")
        tk.Label(p, text="Log a Workout Session", font=("Segoe UI",14,"bold"),
                 bg=bg, fg=self._fg()).pack(anchor="w", pady=(0,12))
        tk.Label(p, text="Which day did you train?", font=("Segoe UI",11),
                 bg=bg, fg=self._fg()).pack(anchor="w")
        days = [d["title"] for d in wp["days"]]
        self._day_var = tk.StringVar(value=days[0])
        tb.Combobox(p, textvariable=self._day_var, values=days,
                    state="readonly", bootstyle="secondary",
                    width=30).pack(anchor="w", pady=(4,16))
        tk.Label(p, text="Sets & reps:", font=("Segoe UI",11),
                 bg=bg, fg=self._fg()).pack(anchor="w")
        ef = tk.Frame(p, bg=bg); ef.pack(fill="x", pady=(4,12))
        self._exv = {}

        def populate(*_):
            for w in ef.winfo_children(): w.destroy()
            self._exv = {}
            sel  = self._day_var.get()
            day  = next((d for d in wp["days"] if d["title"]==sel), None)
            if not day: return
            for ex in day["exercises"]:
                r  = tk.Frame(ef, bg=bg); r.pack(fill="x", pady=3)
                sv = tk.StringVar(value="3"); rv = tk.StringVar(value="10")
                tk.Label(r, text=ex, font=("Segoe UI",11), bg=bg,
                         fg=self._fg(), width=22, anchor="w").pack(side="left")
                for lbl, var in [("Sets",sv),("Reps",rv)]:
                    tk.Label(r, text=f"{lbl}:", font=("Segoe UI",10),
                             bg=bg, fg=MUTED).pack(side="left", padx=(8,2))
                    tk.Entry(r, textvariable=var, width=4, font=("Segoe UI",11),
                             bg=self._card_bg(), fg=self._fg(),
                             insertbackground=self._fg(), relief="flat",
                             highlightbackground=PURPLE,
                             highlightthickness=1).pack(side="left", ipady=4)
                self._exv[ex] = (sv, rv)

        populate()
        self._day_var.trace_add("write", populate)
        self._button(p, "✔  Save Workout",
                     lambda: self._do_log_workout(wp), width=18).pack(anchor="w", pady=8)

    def _do_log_workout(self, wp):
        exercises = []
        for name, (sv, rv) in self._exv.items():
            try:
                exercises.append({"name":name,"sets":int(sv.get()),"reps":int(rv.get())})
            except ValueError:
                self._show_error(f"Invalid sets/reps for {name}."); return
        log_workout_session(wp["split"], self._day_var.get(), exercises)
        log_workout_today()
        pop = tb.Toplevel(self); pop.title("Saved"); pop.geometry("280x90")
        tk.Label(pop, text="✔  Workout saved!", font=("Segoe UI",13,"bold"),
                 fg=PURPLE).pack(pady=20)
        pop.after(1400, lambda: [pop.destroy(), self._ptab("workouts")])

    # ── Graphs ────────────────────────────────────────────────────────────────

    def _line_graph(self, parent, dates, values, ylabel, title, goal=None):
        try:
            import matplotlib; matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
            d  = "dark" in self.current_theme
            bg = "#1e1e2e" if d else "#ffffff"
            fg = "#e2e8f0" if d else "#1e293b"
            gc = "#2d2d3d" if d else "#e5e7eb"
            fig, ax = plt.subplots(figsize=(5.8, 2.4))
            fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
            ax.plot([x[5:] for x in dates], values, color=PURPLE,
                    linewidth=2.5, marker="o", markersize=5, markerfacecolor=PURPLE)
            if goal:
                ax.axhline(y=goal, color="#ef4444", linewidth=1,
                           linestyle="--", label=f"Goal: {goal}")
                ax.legend(facecolor=bg, labelcolor=fg, fontsize=8)
            ax.set_title(title, color=fg, fontsize=11, pad=8)
            ax.set_ylabel(ylabel, color=fg, fontsize=9)
            ax.tick_params(colors=fg, labelsize=8)
            ax.xaxis.set_tick_params(rotation=25)
            for sp in ax.spines.values(): sp.set_edgecolor(gc)
            ax.yaxis.grid(True, color=gc, linewidth=0.5)
            fig.tight_layout()
            FigureCanvasTkAgg(fig, master=parent).get_tk_widget().pack(fill="x", pady=(0,6))
            plt.close(fig)
        except Exception as e:
            tk.Label(parent, text=f"Graph unavailable: {e}",
                     bg=parent.cget("bg"), fg=MUTED).pack()

    def _bar_graph(self, parent, labels, values, ylabel, title):
        try:
            import matplotlib; matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
            d  = "dark" in self.current_theme
            bg = "#1e1e2e" if d else "#ffffff"
            fg = "#e2e8f0" if d else "#1e293b"
            gc = "#2d2d3d" if d else "#e5e7eb"
            fig, ax = plt.subplots(figsize=(5.8, 2.2))
            fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
            ax.bar(labels, values, color=PURPLE, width=0.5)
            ax.set_title(title, color=fg, fontsize=11, pad=8)
            ax.set_ylabel(ylabel, color=fg, fontsize=9)
            ax.tick_params(colors=fg, labelsize=8)
            ax.xaxis.set_tick_params(rotation=25)
            for sp in ax.spines.values(): sp.set_edgecolor(gc)
            ax.yaxis.grid(True, color=gc, linewidth=0.5)
            fig.tight_layout()
            FigureCanvasTkAgg(fig, master=parent).get_tk_widget().pack(fill="x", pady=(0,6))
            plt.close(fig)
        except Exception as e:
            tk.Label(parent, text=f"Graph unavailable: {e}",
                     bg=parent.cget("bg"), fg=MUTED).pack()

    # ── Restart ───────────────────────────────────────────────────────────────

    def _restart(self):
        self.user = UserProfile(); self.current_step = 0
        self._hide_sidebar(); self.build_question_screen()


# ============================================================================
#  ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    app = FitForge()
    app.mainloop()