## Sleeping Dragons: Egg Heist

Sleeping Dragons is a Pygame Zero stealth game about a viking stealing eggs
from guarded dragon nests. The original prototype has been refactored into a
small package with level data, collision helpers, entities, and one clean
runtime entry point.

### What changed

- Four handcrafted levels with different wall layouts, dragon timings, and egg targets.
- A title screen, level-complete flow, game-over state, and victory ending.
- Sprint stamina, respawn invulnerability, egg loss on capture, and an exit that opens only after the level target is met.
- All included PNG assets are now available through the Pygame Zero `images/` folder.
- Game logic is split into modules under `sleeping_dragons/` and covered by lightweight tests that do not require Pygame Zero.

### Run

```bash
python -m pip install -r requirements.txt
python main.py
```

The old filename still works as a compatibility launcher:

```bash
python "dragons(Juego completo).py"
```

### Controls

- Arrow keys or WASD: move
- Space or Shift: sprint
- Enter: start or continue
- R: restart the current level
- Escape: return to the menu

### Test

```bash
python -m unittest discover -s tests
```
