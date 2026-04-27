try:
    import pgzrun
    from pgzero.actor import Actor
except ModuleNotFoundError as exc:
    raise SystemExit(
        "Sleeping Dragons needs Pygame Zero. Install it with: "
        "python -m pip install -r requirements.txt"
    ) from exc

from sleeping_dragons.constants import HEIGHT, TITLE, WIDTH
from sleeping_dragons.game import SleepingDragonsGame

game = SleepingDragonsGame(Actor)


def draw():
    game.draw(screen)


def update(dt):
    game.update(dt, keyboard)


def on_key_down(key):
    if key in (keys.RETURN, keys.SPACE):
        game.confirm()
    elif key == keys.R:
        game.restart_level()
    elif key == keys.ESCAPE:
        game.open_menu()


if __name__ == "__main__":
    pgzrun.go()
