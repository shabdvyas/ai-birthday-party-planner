"""AI Birthday Party Planner.

Builds a complete birthday plan - theme, budget split, food quantities,
games and a countdown timeline - matched to the birthday person's age,
guest count and total budget (in rupees).
Pure standard library.
"""

import math
from dataclasses import dataclass

THEMES = {
    "kids": ["Superhero", "Space Adventure", "Dinosaur World",
             "Under the Sea", "Magic School"],
    "teens": ["Neon Glow Party", "Gaming Arena", "Retro Bollywood",
              "Sports Stadium", "Movie Night"],
    "adults": ["Elegant Gold & Black", "Garden Brunch", "Retro 90s",
               "Travel Around the World", "Karaoke Night"],
    "seniors": ["Golden Memories", "Classic Tea Party",
                "Family Heritage", "Garden Picnic"],
}

GAMES = {
    "kids": ["Treasure hunt", "Musical chairs", "Balloon pop relay",
             "Pin the tail", "Pass the parcel"],
    "teens": ["Karaoke battle", "Photo-booth challenge",
              "Minute-to-win-it games", "Trivia quiz", "Dance-off"],
    "adults": ["Karaoke", "Birthday roast (kind!)", "Photo booth",
               "Team trivia", "Memory lane slideshow"],
    "seniors": ["Antakshari", "Memory sharing circle", "Tambola",
                "Old songs quiz", "Family photo session"],
}

# Budget share by category; food scales with guests, venue is fixed-ish.
BUDGET_SPLIT = {"Food & cake": 0.42, "Venue/decor": 0.24,
                "Entertainment": 0.14, "Return gifts": 0.10,
                "Photography": 0.06, "Contingency": 0.04}


def age_group(age: int) -> str:
    if age < 0:
        raise ValueError("age cannot be negative")
    return ("kids" if age <= 12 else "teens" if age <= 19
            else "adults" if age <= 59 else "seniors")


@dataclass
class PartyPlan:
    age: int
    group: str
    theme: str
    guests: int
    budget: float
    budget_breakdown: dict
    food: dict
    games: list
    timeline: list
    per_guest_cost: float


def food_quantities(guests: int, group: str) -> dict:
    """Scale food to guest count; kids eat ~60% of an adult portion."""
    factor = 0.6 if group == "kids" else 1.0
    return {
        "Cake (kg)": max(1, math.ceil(guests / 12)),
        "Main dishes (servings)": math.ceil(guests * 1.2 * factor),
        "Snacks (pieces)": math.ceil(guests * 6 * factor),
        "Cold drinks (litres)": round(guests * 0.4 * factor, 1),
        "Water (litres)": round(guests * 0.5, 1),
        "Ice cream cups": guests,
        "Plates & cups (sets)": math.ceil(guests * 1.15),
    }


def countdown_timeline(days_left: int) -> list:
    steps = [
        (14, "Fix budget, venue and guest list"),
        (10, "Send invitations (WhatsApp + call elders)"),
        (7, "Book cake, caterer and photographer"),
        (3, "Confirm guest count; buy decor and return gifts"),
        (1, "Charge camera, prepare playlist and games props"),
        (0, "Party day: decorate 2 hours early, cake cutting mid-party"),
    ]
    return [(d, task) for d, task in steps if d <= max(days_left, 0)] or \
           [(0, "Party day: decorate 2 hours early, cake cutting mid-party")]


def plan_party(age: int, guests: int, budget: float,
               theme_index: int = 0, days_left: int = 14) -> PartyPlan:
    if guests <= 0 or budget <= 0:
        raise ValueError("guests and budget must be positive")
    group = age_group(age)
    themes = THEMES[group]
    return PartyPlan(
        age=age, group=group,
        theme=themes[theme_index % len(themes)],
        guests=guests, budget=budget,
        budget_breakdown={k: round(budget * v)
                          for k, v in BUDGET_SPLIT.items()},
        food=food_quantities(guests, group),
        games=GAMES[group],
        timeline=countdown_timeline(days_left),
        per_guest_cost=round(budget / guests),
    )


def print_plan(plan: PartyPlan) -> None:
    print(f"\n=== {plan.age}th Birthday Plan ({plan.group}) ===")
    print(f"Theme: {plan.theme} | Guests: {plan.guests} | "
          f"Budget: Rs {plan.budget:,.0f} (Rs {plan.per_guest_cost:,}/guest)")
    print("\nBudget breakdown:")
    for item, amount in plan.budget_breakdown.items():
        print(f"  {item:<16} Rs {amount:>8,}")
    print("\nFood quantities:")
    for item, qty in plan.food.items():
        print(f"  {item:<26} {qty}")
    print("\nGames: " + ", ".join(plan.games))
    print("\nCountdown:")
    for days, task in plan.timeline:
        label = "Party day" if days == 0 else f"{days} days before"
        print(f"  {label:<16} {task}")


def demo():
    print("AI Birthday Party Planner - demo")
    print_plan(plan_party(age=10, guests=40, budget=25000, theme_index=1))
    print_plan(plan_party(age=16, guests=25, budget=15000, theme_index=0))
    print_plan(plan_party(age=70, guests=60, budget=50000, theme_index=0))


if __name__ == "__main__":
    demo()
