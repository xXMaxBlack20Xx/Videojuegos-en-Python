from __future__ import annotations

import math
from typing import Any

from .constants import (
    COLOR_DANGER,
    COLOR_DRAGON_AWAKE,
    COLOR_DRAGON_SLEEP,
    COLOR_DRAGON_WING,
    COLOR_GOLD,
    COLOR_NEST,
    COLOR_WARNING,
    HEIGHT,
    HERO_INVULNERABLE_SECONDS,
    HERO_SPEED,
    HERO_SPRINT_SPEED,
    SCREEN_BOUNDS_PADDING,
    STAMINA_DRAIN_PER_SECOND,
    STAMINA_RECOVERY_PER_SECOND,
    WAKE_WARNING_SECONDS,
    WIDTH,
)
from .geometry import Point, Rect, clamp, collides_any, distance, rect_with_center, rects_overlap
from .levels import LairSpec

SLEEPING = "sleeping"
WARNING = "warning"
AWAKE = "awake"


def actor_rect(actor: Any) -> Rect:
    return rect_with_center((actor.x, actor.y), actor.width, actor.height)


def key_down(keyboard: Any, *names: str) -> bool:
    return any(bool(getattr(keyboard, name, False)) for name in names)


class Hero:
    def __init__(self, actor: Any, start_pos: Point):
        self.actor = actor
        self.start_pos = start_pos
        self.stamina = 1.0
        self.invulnerable_timer = 0.0
        self.is_sprinting = False

    @property
    def pos(self) -> Point:
        return (self.actor.x, self.actor.y)

    @property
    def rect(self) -> Rect:
        return actor_rect(self.actor)

    @property
    def is_invulnerable(self) -> bool:
        return self.invulnerable_timer > 0

    def respawn(self) -> None:
        self.actor.pos = self.start_pos
        self.invulnerable_timer = HERO_INVULNERABLE_SECONDS
        self.stamina = max(self.stamina, 0.55)

    def update(self, dt: float, keyboard: Any, walls: tuple[Rect, ...]) -> None:
        if self.invulnerable_timer > 0:
            self.invulnerable_timer = max(0.0, self.invulnerable_timer - dt)

        dx = int(key_down(keyboard, "right", "d")) - int(key_down(keyboard, "left", "a"))
        dy = int(key_down(keyboard, "down", "s")) - int(key_down(keyboard, "up", "w"))

        if dx == 0 and dy == 0:
            self.is_sprinting = False
            self._recover_stamina(dt)
            return

        length = math.hypot(dx, dy)
        dx /= length
        dy /= length

        wants_sprint = key_down(keyboard, "space", "lshift", "rshift")
        self.is_sprinting = wants_sprint and self.stamina > 0.05
        speed = HERO_SPRINT_SPEED if self.is_sprinting else HERO_SPEED

        if self.is_sprinting:
            self.stamina = max(0.0, self.stamina - STAMINA_DRAIN_PER_SECOND * dt)
        else:
            self._recover_stamina(dt)

        self._move_axis(dx * speed * dt, 0, walls)
        self._move_axis(0, dy * speed * dt, walls)

    def _recover_stamina(self, dt: float) -> None:
        self.stamina = min(1.0, self.stamina + STAMINA_RECOVERY_PER_SECOND * dt)

    def _move_axis(self, dx: float, dy: float, walls: tuple[Rect, ...]) -> None:
        old_pos = self.actor.pos
        self.actor.x += dx
        self.actor.y += dy

        half_width = self.actor.width / 2
        half_height = self.actor.height / 2
        self.actor.x = clamp(
            self.actor.x,
            half_width + SCREEN_BOUNDS_PADDING,
            WIDTH - half_width - SCREEN_BOUNDS_PADDING,
        )
        self.actor.y = clamp(
            self.actor.y,
            half_height + SCREEN_BOUNDS_PADDING,
            HEIGHT - half_height - SCREEN_BOUNDS_PADDING,
        )

        if collides_any(self.rect, walls):
            self.actor.pos = old_pos

    def draw(self, screen: Any) -> None:
        if self.is_invulnerable and int(self.invulnerable_timer * 12) % 2 == 0:
            return

        self.actor.draw()
        bar_width = 44
        bar_x = int(self.actor.x - bar_width / 2)
        bar_y = int(self.actor.y + self.actor.height / 2 + 8)
        screen.draw.filled_rect((bar_x, bar_y, bar_width, 5), (29, 32, 35))
        screen.draw.filled_rect((bar_x, bar_y, int(bar_width * self.stamina), 5), COLOR_GOLD)


class Dragon:
    def __init__(self, spec: LairSpec):
        self.pos = spec.dragon_pos
        self.sleep_seconds = spec.sleep_seconds
        self.awake_seconds = spec.awake_seconds
        self.alert_radius = spec.alert_radius
        self.state = SLEEPING
        self.timer = min(spec.initial_sleep_offset, max(0.0, self.sleep_seconds - 0.1))

    @property
    def is_awake(self) -> bool:
        return self.state == AWAKE

    @property
    def is_warning(self) -> bool:
        return self.state == WARNING

    def update(self, dt: float) -> None:
        self.timer += dt

        if self.state == SLEEPING and self.timer >= self.sleep_seconds:
            self.state = WARNING
            self.timer = 0.0
        elif self.state == WARNING and self.timer >= WAKE_WARNING_SECONDS:
            self.state = AWAKE
            self.timer = 0.0
        elif self.state == AWAKE and self.timer >= self.awake_seconds:
            self.state = SLEEPING
            self.timer = 0.0

    def can_attack(self, hero_pos: Point) -> bool:
        return self.is_awake and distance(self.pos, hero_pos) <= self.alert_radius

    def draw(self, screen: Any) -> None:
        x, y = self.pos
        if self.is_awake:
            screen.draw.circle((x, y), int(self.alert_radius), COLOR_DANGER)
        elif self.is_warning:
            screen.draw.circle((x, y), int(self.alert_radius), COLOR_WARNING)

        body = COLOR_DRAGON_AWAKE if self.is_awake else COLOR_DRAGON_SLEEP
        if self.is_warning:
            body = COLOR_WARNING

        screen.draw.line((x - 24, y + 2), (x - 68, y - 28), COLOR_DRAGON_WING)
        screen.draw.line((x - 68, y - 28), (x - 58, y + 26), COLOR_DRAGON_WING)
        screen.draw.line((x - 58, y + 26), (x - 24, y + 2), COLOR_DRAGON_WING)
        screen.draw.line((x + 24, y + 2), (x + 68, y - 28), COLOR_DRAGON_WING)
        screen.draw.line((x + 68, y - 28), (x + 58, y + 26), COLOR_DRAGON_WING)
        screen.draw.line((x + 58, y + 26), (x + 24, y + 2), COLOR_DRAGON_WING)
        screen.draw.filled_circle((x, y), 29, body)
        screen.draw.filled_circle((x - 20, y + 9), 21, body)
        screen.draw.filled_circle((x + 20, y + 9), 21, body)
        screen.draw.line((x - 13, y - 24), (x - 25, y - 42), COLOR_GOLD)
        screen.draw.line((x + 13, y - 24), (x + 25, y - 42), COLOR_GOLD)

        eye_color = (255, 225, 96) if self.is_awake else (25, 31, 34)
        screen.draw.filled_circle((x - 10, y - 4), 4, eye_color)
        screen.draw.filled_circle((x + 10, y - 4), 4, eye_color)
        if not self.is_awake and not self.is_warning:
            screen.draw.text("Z", fontsize=20, center=(x + 34, y - 34), color=(204, 220, 226))


class Lair:
    EGG_IMAGES = {1: "one-egg", 2: "two-eggs", 3: "three-eggs"}

    def __init__(self, spec: LairSpec, actor_factory: Any):
        self.spec = spec
        self.dragon = Dragon(spec)
        self.egg_actor = actor_factory(self.EGG_IMAGES[spec.egg_count], pos=spec.egg_pos)
        self.hidden_timer = 0.0

    @property
    def egg_visible(self) -> bool:
        return self.hidden_timer <= 0

    def update(self, dt: float) -> None:
        self.dragon.update(dt)
        if self.hidden_timer > 0:
            self.hidden_timer = max(0.0, self.hidden_timer - dt)

    def collect_if_touching(self, hero_rect: Rect) -> int:
        if self.egg_visible and rects_overlap(hero_rect, actor_rect(self.egg_actor)):
            self.hidden_timer = self.spec.egg_hide_seconds
            return self.spec.egg_count
        return 0

    def draw(self, screen: Any) -> None:
        self._draw_nest(screen)
        if self.egg_visible:
            self.egg_actor.draw()
        else:
            remaining = str(max(1, math.ceil(self.hidden_timer)))
            screen.draw.text(remaining, fontsize=18, center=self.egg_actor.pos, color=COLOR_GOLD)
        self.dragon.draw(screen)

    def _draw_nest(self, screen: Any) -> None:
        x, y = self.egg_actor.pos
        x = int(x)
        y = int(y)
        screen.draw.filled_circle((x, y + 4), 34, (74, 52, 36))
        screen.draw.circle((x, y + 4), 35, COLOR_NEST)
