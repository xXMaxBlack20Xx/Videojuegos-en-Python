from __future__ import annotations

import textwrap
from typing import Any

from .constants import (
    COLOR_EXIT_LOCKED,
    COLOR_EXIT_OPEN,
    COLOR_FLOOR,
    COLOR_GOLD,
    COLOR_GRID,
    COLOR_HUD,
    COLOR_MUTED_TEXT,
    COLOR_TEXT,
    COLOR_WALL,
    COLOR_WALL_EDGE,
    EGG_LOSS_ON_HIT,
    HEIGHT,
    HUD_HEIGHT,
    STARTING_LIVES,
    WIDTH,
)
from .entities import Hero, Lair
from .geometry import rects_overlap
from .levels import LEVELS, LevelSpec

MENU = "menu"
LEVEL_INTRO = "level_intro"
PLAYING = "playing"
LEVEL_COMPLETE = "level_complete"
GAME_OVER = "game_over"
VICTORY = "victory"


class SleepingDragonsGame:
    def __init__(self, actor_factory: Any):
        self.actor_factory = actor_factory
        self.state = MENU
        self.level_index = 0
        self.level: LevelSpec = LEVELS[0]
        self.hero: Hero | None = None
        self.lairs: list[Lair] = []
        self.lives = STARTING_LIVES
        self.level_eggs = 0
        self.total_eggs = 0
        self.last_hit_penalty = 0

    def start_new_run(self) -> None:
        self.lives = STARTING_LIVES
        self.total_eggs = 0
        self.level_index = 0
        self._load_level(0)
        self.state = LEVEL_INTRO

    def confirm(self) -> None:
        if self.state in (MENU, GAME_OVER, VICTORY):
            self.start_new_run()
        elif self.state == LEVEL_INTRO:
            self.state = PLAYING
        elif self.state == LEVEL_COMPLETE:
            next_index = self.level_index + 1
            if next_index >= len(LEVELS):
                self.state = VICTORY
            else:
                self._load_level(next_index)
                self.state = LEVEL_INTRO

    def restart_level(self) -> None:
        if self.state == PLAYING:
            self.total_eggs -= self.level_eggs
            self._load_level(self.level_index)

    def open_menu(self) -> None:
        self.state = MENU

    def update(self, dt: float, keyboard: Any) -> None:
        if self.state != PLAYING or self.hero is None:
            return

        self.hero.update(dt, keyboard, self.level.walls)
        for lair in self.lairs:
            lair.update(dt)
            collected = lair.collect_if_touching(self.hero.rect)
            if collected:
                self.level_eggs += collected
                self.total_eggs += collected

        if self._hero_caught():
            self._handle_hit()
            return

        exit_is_open = self.level_eggs >= self.level.target_eggs
        if exit_is_open and rects_overlap(self.hero.rect, self.level.exit_rect):
            self.state = LEVEL_COMPLETE

    def draw(self, screen: Any) -> None:
        if self.state == MENU:
            self._draw_menu(screen)
            return

        self._draw_level(screen)
        if self.state == LEVEL_INTRO:
            self._draw_center_panel(
                screen,
                f"Level {self.level_index + 1}",
                self.level.story,
                "Press Enter when ready",
            )
        elif self.state == LEVEL_COMPLETE:
            self._draw_center_panel(
                screen,
                "Route cleared",
                f"{self.level.name} secured with {self.level_eggs} eggs.",
                "Press Enter to continue",
            )
        elif self.state == GAME_OVER:
            self._draw_center_panel(
                screen,
                "Caught in the lair",
                f"The dragons reclaimed the clutch. Total eggs: {self.total_eggs}.",
                "Press Enter to try again",
            )
        elif self.state == VICTORY:
            self._draw_center_panel(
                screen,
                "The clan survives",
                f"You escaped every nest with {self.total_eggs} eggs.",
                "Press Enter for a new run",
            )

    def _load_level(self, level_index: int) -> None:
        self.level_index = level_index
        self.level = LEVELS[level_index]
        hero_actor = self.actor_factory("vikingo", pos=self.level.start_pos)
        self.hero = Hero(hero_actor, self.level.start_pos)
        self.lairs = [Lair(spec, self.actor_factory) for spec in self.level.lairs]
        self.level_eggs = 0
        self.last_hit_penalty = 0

    def _hero_caught(self) -> bool:
        if self.hero is None or self.hero.is_invulnerable:
            return False
        return any(lair.dragon.can_attack(self.hero.pos) for lair in self.lairs)

    def _handle_hit(self) -> None:
        if self.hero is None:
            return

        self.lives -= 1
        self.last_hit_penalty = min(EGG_LOSS_ON_HIT, self.level_eggs)
        self.level_eggs -= self.last_hit_penalty
        self.total_eggs -= self.last_hit_penalty

        if self.lives <= 0:
            self.state = GAME_OVER
        else:
            self.hero.respawn()

    def _draw_menu(self, screen: Any) -> None:
        self._draw_background(screen, COLOR_FLOOR, COLOR_GRID)
        screen.draw.text("Sleeping Dragons", fontsize=64, center=(WIDTH / 2, 142), color=COLOR_GOLD)
        screen.draw.text(
            "Egg Heist",
            fontsize=36,
            center=(WIDTH / 2, 198),
            color=COLOR_TEXT,
        )
        screen.draw.text(
            "A hungry clan sends one viking through guarded nests before dawn.",
            fontsize=28,
            center=(WIDTH / 2, 282),
            color=COLOR_TEXT,
        )
        screen.draw.text(
            "Steal enough eggs, return to the open exit, and survive four lairs.",
            fontsize=24,
            center=(WIDTH / 2, 326),
            color=COLOR_MUTED_TEXT,
        )
        screen.draw.text(
            "Arrow keys or WASD move. Hold Space or Shift to sprint.",
            fontsize=22,
            center=(WIDTH / 2, 450),
            color=COLOR_MUTED_TEXT,
        )
        screen.draw.text("Press Enter", fontsize=28, center=(WIDTH / 2, 512), color=COLOR_GOLD)

    def _draw_level(self, screen: Any) -> None:
        self._draw_background(screen, self.level.floor_color, self.level.grid_color)
        self._draw_exit(screen)
        self._draw_walls(screen)

        for lair in self.lairs:
            lair.draw(screen)

        if self.hero is not None:
            self.hero.draw(screen)

        self._draw_hud(screen)

    def _draw_background(
        self,
        screen: Any,
        floor_color: tuple[int, int, int],
        grid_color: tuple[int, int, int],
    ) -> None:
        screen.clear()
        screen.draw.filled_rect((0, 0, WIDTH, HEIGHT), floor_color)
        for x in range(0, WIDTH, 64):
            screen.draw.line((x, 0), (x, HEIGHT), grid_color)
        for y in range(0, HEIGHT, 64):
            screen.draw.line((0, y), (WIDTH, y), grid_color)

    def _draw_walls(self, screen: Any) -> None:
        for wall in self.level.walls:
            x, y, width, height = wall
            screen.draw.filled_rect(wall, COLOR_WALL)
            screen.draw.rect((x + 2, y + 2, width - 4, height - 4), COLOR_WALL_EDGE)

    def _draw_exit(self, screen: Any) -> None:
        is_open = self.level_eggs >= self.level.target_eggs
        color = COLOR_EXIT_OPEN if is_open else COLOR_EXIT_LOCKED
        screen.draw.filled_rect(self.level.exit_rect, color)
        screen.draw.rect(self.level.exit_rect, COLOR_GOLD if is_open else COLOR_WALL_EDGE)
        label = "OPEN" if is_open else "LOCK"
        x, y, width, height = self.level.exit_rect
        screen.draw.text(label, fontsize=16, center=(x + width / 2, y + height / 2), color=COLOR_TEXT)

    def _draw_hud(self, screen: Any) -> None:
        screen.draw.filled_rect((0, 0, WIDTH, HUD_HEIGHT), COLOR_HUD)
        level_text = f"{self.level_index + 1}/{len(LEVELS)}  {self.level.name}"
        eggs_text = f"Eggs {self.level_eggs}/{self.level.target_eggs}"
        lives_text = f"Lives {self.lives}"
        total_text = f"Total {self.total_eggs}"
        screen.draw.text(level_text, fontsize=24, pos=(18, 16), color=COLOR_TEXT)
        screen.draw.text(eggs_text, fontsize=24, center=(WIDTH / 2 - 70, HUD_HEIGHT / 2), color=COLOR_GOLD)
        screen.draw.text(lives_text, fontsize=24, center=(WIDTH / 2 + 120, HUD_HEIGHT / 2), color=COLOR_TEXT)
        screen.draw.text(total_text, fontsize=24, pos=(WIDTH - 150, 16), color=COLOR_MUTED_TEXT)

    def _draw_center_panel(self, screen: Any, title: str, subtitle: str, prompt: str) -> None:
        panel = (190, 190, 580, 240)
        screen.draw.filled_rect(panel, (18, 20, 23))
        screen.draw.rect(panel, COLOR_GOLD)
        screen.draw.text(title, fontsize=44, center=(WIDTH / 2, 248), color=COLOR_GOLD)
        self._draw_wrapped_text(screen, subtitle, WIDTH / 2, 304, 52, 24, COLOR_TEXT)
        screen.draw.text(prompt, fontsize=24, center=(WIDTH / 2, 382), color=COLOR_MUTED_TEXT)

    def _draw_wrapped_text(
        self,
        screen: Any,
        text: str,
        center_x: float,
        start_y: float,
        max_chars: int,
        fontsize: int,
        color: tuple[int, int, int],
    ) -> None:
        lines = textwrap.wrap(text, width=max_chars) or [text]
        for index, line in enumerate(lines[:3]):
            screen.draw.text(line, fontsize=fontsize, center=(center_x, start_y + index * 30), color=color)
