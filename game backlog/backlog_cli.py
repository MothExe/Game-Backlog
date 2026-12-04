# Copyright (C) 2026 Hominis
# SPDX-License-Identifier: GPL-3.0-or-later

import json
from pathlib import Path

backlog_file = Path(__file__).with_name("game_backlog.json")

try:
    with backlog_file.open("r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    data = {"games": [], "wishlist": []}

games = data.get("games", [])
wishlist = data.get("wishlist", [])

valid_statuses = [
    "completed",
    "in progress",
    "not started",
    "on hold",
    "dropped",
    "mastered"
]

known_genres = {
    "action": "Action",
    "adventure": "Adventure",
    "rpg": "Role-Playing Game",
    "shooter": "Shooter",
    "strategy": "Strategy",
    "simulation": "Simulation",
    "sports": "Sports",
    "puzzle": "Puzzle",
    "platformer": "Platformer",
    "horror": "Horror"
}
#restore previously saved genres if they exist
known_genres.update(data.get("known_genres", {}))

#saves the library to json
def save_backlog():
    with backlog_file.open("w", encoding="utf-8") as file:
        json.dump({
            "games": games,
            "wishlist": wishlist,
            "known_genres": known_genres
        }, file, indent=4)

while True:
    game_name = input("Enter the name of a game (or type 'done' to finish): ").strip()

    if game_name.lower() == "done":
        break

    if not game_name:
        print("Invalid game name. Please enter a name.")
        continue

# Validate and safely convert score to an integer
    while True:
        try:
            score = int(input(f"Enter your score for {game_name} (0-10): "))
            if 0 <= score <= 10:
                break
            else:
                print("Score must be between 0 and 10.")
        except ValueError:
            print("Invalid input. Please enter an integer between 0 and 10.")

    # Validate and optionally add genre
    while True:
        genre = input(f"Enter the genre for {game_name}: ").strip().lower()

        if not genre or genre.isdigit():
            print("Invalid genre. Please enter a valid genre name.")
            continue

        if genre in known_genres:
            break

        confirm = input(
            f"'{genre}' is not a recognized genre. Do you want to add it anyway? (yes/no): "
        ).strip().lower()

        if confirm == "yes":
            known_genres[genre] = genre.capitalize()
            break

        print(f"Okay, try again. Known genres are: {', '.join(known_genres.keys())}")

    # Safely convert hours to a float
    while True:
        try:
            hours = float(input(f"Enter the number of hours you've played {game_name}: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number (e.g., 12.5 or 40).")

    # Validate status against your list
    while True:
        status = input(f"What's the status ({', '.join(valid_statuses)})? ").lower().strip()
        if status in valid_statuses:
            break
        print("Invalid status. Please choose one from the list.")

    game_entry = {
        "name": game_name,
        "score": score,
        "genre": genre,
        "hours": hours,
        "status": status
    }
    games.append(game_entry)
    save_backlog()
    print()

# adds a gamelist
print("---Add games you want to play---")
while True:
    wish_game = input("Enter the name of a game you want to play (or type 'done' to finish): ").strip()
    if wish_game.lower() == "done":
        break
    if wish_game: #prevents saving empty strings to the wishlist
        wishlist.append(wish_game)
        save_backlog()


print("--- Your Game Backlog ---")
for game in games:
    print(f"- {game['name']} ({game['genre']}) | Status: {game['status']} | Hours: {game['hours']} | Score: {game['score']}")

print("\n--- Your Game Wishlist ---")
for game in wishlist:
    print(f"- {game}")

