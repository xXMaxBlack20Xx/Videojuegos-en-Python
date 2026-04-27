"""Compatibility launcher for the original project filename.

Run `python main.py` for the clean entry point, or keep using this file if
that is how the project was opened before.
"""

from main import HEIGHT, TITLE, WIDTH, draw, game, on_key_down, pgzrun, update


if __name__ == "__main__":
    pgzrun.go()
