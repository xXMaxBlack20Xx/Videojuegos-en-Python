from __future__ import annotations

from dataclasses import dataclass

from .geometry import Point, Rect


@dataclass(frozen=True)
class LairSpec:
    egg_count: int
    egg_pos: Point
    dragon_pos: Point
    sleep_seconds: float
    awake_seconds: float
    alert_radius: float
    egg_hide_seconds: float = 3.0
    initial_sleep_offset: float = 0.0


@dataclass(frozen=True)
class LevelSpec:
    name: str
    story: str
    target_eggs: int
    start_pos: Point
    exit_rect: Rect
    lairs: tuple[LairSpec, ...]
    walls: tuple[Rect, ...] = ()
    floor_color: tuple[int, int, int] = (48, 52, 56)
    grid_color: tuple[int, int, int] = (62, 66, 70)


LEVELS: tuple[LevelSpec, ...] = (
    LevelSpec(
        name="The Quiet Burrow",
        story="The first clutch is lightly guarded, but every footstep still matters.",
        target_eggs=6,
        start_pos=(105, 320),
        exit_rect=(22, 260, 58, 120),
        floor_color=(48, 52, 56),
        grid_color=(65, 69, 73),
        walls=(
            (250, 62, 30, 205),
            (250, 372, 30, 206),
            (520, 0, 30, 175),
            (520, 275, 30, 365),
        ),
        lairs=(
            LairSpec(1, (410, 150), (715, 135), 5.6, 2.0, 142),
            LairSpec(2, (430, 500), (725, 485), 6.4, 2.2, 152, 3.4, 1.8),
            LairSpec(3, (790, 315), (850, 315), 4.8, 1.8, 132, 3.8, 2.4),
        ),
    ),
    LevelSpec(
        name="The Ember Gallery",
        story="The nests sit deeper now, past old walls that split the safe paths.",
        target_eggs=9,
        start_pos=(105, 320),
        exit_rect=(22, 260, 58, 120),
        floor_color=(54, 47, 49),
        grid_color=(74, 63, 61),
        walls=(
            (184, 0, 30, 260),
            (184, 382, 30, 258),
            (385, 105, 32, 425),
            (636, 0, 32, 220),
            (636, 330, 32, 310),
            (745, 205, 125, 30),
        ),
        lairs=(
            LairSpec(1, (315, 120), (290, 260), 4.8, 2.1, 150),
            LairSpec(2, (515, 515), (548, 382), 5.2, 2.4, 160, 3.1, 1.5),
            LairSpec(3, (815, 115), (845, 340), 4.4, 2.3, 170, 3.5, 2.3),
            LairSpec(2, (815, 520), (760, 470), 5.8, 2.0, 145, 3.0, 3.1),
        ),
    ),
    LevelSpec(
        name="The Frost Vault",
        story="Cold stone echoes wake the dragons faster than fire.",
        target_eggs=12,
        start_pos=(105, 320),
        exit_rect=(22, 260, 58, 120),
        floor_color=(43, 56, 67),
        grid_color=(55, 73, 84),
        walls=(
            (170, 96, 210, 28),
            (170, 516, 210, 28),
            (365, 210, 30, 220),
            (535, 88, 30, 210),
            (535, 385, 30, 190),
            (690, 210, 150, 30),
            (690, 400, 150, 30),
        ),
        lairs=(
            LairSpec(1, (450, 110), (250, 220), 4.2, 2.2, 148),
            LairSpec(2, (455, 530), (250, 440), 4.7, 2.5, 155, 3.0, 1.2),
            LairSpec(3, (625, 315), (790, 315), 4.0, 2.6, 172, 3.4, 2.0),
            LairSpec(3, (865, 120), (860, 505), 5.0, 2.1, 155, 3.5, 3.4),
        ),
    ),
    LevelSpec(
        name="The Heart Nest",
        story="The matriarch's chamber holds the eggs that can save the clan.",
        target_eggs=16,
        start_pos=(105, 320),
        exit_rect=(22, 260, 58, 120),
        floor_color=(50, 45, 61),
        grid_color=(68, 60, 83),
        walls=(
            (160, 90, 30, 460),
            (305, 0, 30, 235),
            (305, 340, 30, 300),
            (455, 115, 30, 410),
            (615, 0, 30, 250),
            (615, 360, 30, 280),
            (765, 110, 30, 420),
        ),
        lairs=(
            LairSpec(2, (248, 116), (250, 520), 4.1, 2.4, 158),
            LairSpec(1, (390, 565), (385, 110), 3.8, 2.6, 155, 2.8, 1.0),
            LairSpec(3, (548, 105), (545, 525), 4.3, 2.7, 174, 3.3, 1.8),
            LairSpec(2, (705, 545), (705, 105), 3.9, 2.5, 166, 3.0, 2.8),
            LairSpec(3, (875, 318), (875, 318), 5.3, 2.8, 188, 3.6, 3.3),
        ),
    ),
)
