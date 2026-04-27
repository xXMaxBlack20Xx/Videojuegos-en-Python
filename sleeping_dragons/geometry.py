from __future__ import annotations

import math
from typing import Iterable

Point = tuple[float, float]
Rect = tuple[float, float, float, float]


def clamp(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(maximum, value))


def distance(a: Point, b: Point) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def rects_overlap(a: Rect, b: Rect) -> bool:
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by


def point_in_rect(point: Point, rect: Rect) -> bool:
    x, y = point
    rx, ry, rw, rh = rect
    return rx <= x <= rx + rw and ry <= y <= ry + rh


def rect_with_center(center: Point, width: float, height: float) -> Rect:
    return (center[0] - width / 2, center[1] - height / 2, width, height)


def collides_any(rect: Rect, blockers: Iterable[Rect]) -> bool:
    return any(rects_overlap(rect, blocker) for blocker in blockers)
