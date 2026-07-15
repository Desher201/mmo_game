from random import choice

first = [
    "Dark",
    "Shadow",
    "Iron",
    "Blood",
    "Storm",
    "Night",
    "Frost",
    "Fire",
    "Black",
    "Silver",
    "Golden",
    "Death",
    "Demon",
    "Dragon",
    "Ghost",
    "Void",
    "Thunder",
    "Steel",
    "Ash",
    "Moon"
]

second = [
    "Blade",
    "Fang",
    "Heart",
    "Claw",
    "Hunter",
    "Slayer",
    "Wolf",
    "Knight",
    "Reaper",
    "Walker",
    "Bringer",
    "Breaker",
    "Rider",
    "Lord",
    "King",
    "Soul",
    "Eye",
    "Strike",
    "Shield",
    "Whisper"
]


def generate_name() -> str:
    return f"{choice(first)} {choice(second)}"

