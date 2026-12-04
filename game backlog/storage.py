# Copyright (C) 2026 Hominis
# SPDX-License-Identifier: GPL-3.0-or-later

import json
from pathlib import Path

import json
from pathlib import Path

backlog_file = Path(__file__).with_name("game_backlog.json")


def load_backlog():
    try:
        with backlog_file.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return {
            "games": [],
            "wishlist": [],
            "known_genres": {}
        }


def save_backlog(games, wishlist, known_genres):
    with backlog_file.open("w", encoding="utf-8") as file:
        json.dump({
            "games": games,
            "wishlist": wishlist,
            "known_genres": known_genres
        }, file, indent=4)