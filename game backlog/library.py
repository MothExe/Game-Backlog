# Copyright (C) 2026 Hominis
# SPDX-License-Identifier: GPL-3.0-or-later

from storage import load_backlog, save_backlog

data = load_backlog()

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

known_genres.update(data.get("known_genres", {}))


def add_game(name, score, genre, hours, status):
    game_entry = {
        "name": name,
        "score": score,
        "genre": genre,
        "hours": hours,
        "status": status
    }

    games.append(game_entry)
    save_backlog(games, wishlist, known_genres)


def add_to_wishlist(name):
    wishlist.append(name)
    save_backlog(games, wishlist, known_genres)