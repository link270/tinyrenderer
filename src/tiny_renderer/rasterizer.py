from __future__ import annotations

from tiny_renderer.color import Color
from tiny_renderer.framebuffer import Framebuffer
from tiny_renderer.math3d import Point

import numpy as np


def draw_line(framebuffer: Framebuffer, point_x: Point, point_y: Point, color: Color) -> None:
    ax = point_x.x
    bx = point_y.x
    ay = point_x.y
    by = point_y.y

    is_steep = abs(ax-bx) < abs(ay-by)
    if (is_steep):
        ax, ay = ay, ax
        bx, by = by, bx

    if (ax > bx):
        ax, bx = bx, ax
        ay, by = by, ay    

    for x in range(ax, bx):
        t = (x-ax) / (bx - ax)
        y = round(ay + (by - ay) * t)

        if (is_steep):
            framebuffer.set_pixel(Point(y, x), color)
        else:
            framebuffer.set_pixel(Point(x, y), color)


def draw_triangle_wireframe(
    framebuffer: Framebuffer,
    p0: Point,
    p1: Point,
    p2: Point,
    color: Color,
) -> None:
    """Implement wireframe triangle drawing later after line drawing exists."""
    raise NotImplementedError("Wireframe triangle drawing is intentionally left for you to implement.")


def draw_triangle_filled(
    framebuffer: Framebuffer,
    p0: Point,
    p1: Point,
    p2: Point,
    color: Color,
) -> None:
    """Implement filled triangle rasterization manually later."""
    raise NotImplementedError("Filled triangle rasterization is intentionally left for you to implement.")


def barycentric(p: Point, a: Point, b: Point, c: Point) -> tuple[float, float, float]:
    """Implement barycentric coordinate calculation manually later."""
    raise NotImplementedError("Barycentric coordinates are intentionally left for you to implement.")
