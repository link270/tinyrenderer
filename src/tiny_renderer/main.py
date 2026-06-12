from __future__ import annotations

from pathlib import Path

from tiny_renderer.rasterizer import *

from tiny_renderer.color import BLACK, BLUE, GREEN, RED, WHITE
from tiny_renderer.framebuffer import Framebuffer
from tiny_renderer.math3d import Point


points = [Point(32, 182), Point(128, 80), Point(140, 200)]


def main() -> None:
    framebuffer = Framebuffer(256, 256)
    framebuffer.clear(BLACK)

    framebuffer.set_pixel(points[0], RED)
    framebuffer.set_pixel(points[1], GREEN)
    framebuffer.set_pixel(points[2], BLUE)

    draw_line(framebuffer, points[0], points[1], RED)
    draw_line(framebuffer, points[1], points[2], GREEN)
    draw_line(framebuffer, points[2], points[0], BLUE)

    output_path = Path("output") / "framebuffer.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    framebuffer.save_png(str(output_path))

    print(f"Saved {output_path}")


if __name__ == "__main__":
    main()
