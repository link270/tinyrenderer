from __future__ import annotations

from PIL import Image

from tiny_renderer.color import BLACK, Color
from tiny_renderer.math3d import Point


class Framebuffer:
    def __init__(self, width: int, height: int, clear_color: Color | None = None) -> None:
        if width <= 0:
            raise ValueError("width must be positive")
        if height <= 0:
            raise ValueError("height must be positive")

        self.width = width
        self.height = height
        self.pixels: list[Color] = [clear_color or BLACK for _ in range(width * height)]

    def clear(self, color: Color) -> None:
        self.pixels = [color for _ in range(self.width * self.height)]

    def in_bounds(self, point: Point) -> bool:
        return 0 <= point.x < self.width and 0 <= point.y < self.height

    def set_pixel(self, point: Point, color: Color) -> None:
        if not self.in_bounds(point):
            return
        self.pixels[self._index(point)] = color

    def get_pixel(self, point: Point) -> Color:
        if not self.in_bounds(point):
            raise IndexError(f"pixel coordinate out of bounds: ({point.x}, {point.y})")
        return self.pixels[self._index(point)]

    def save_png(self, path: str) -> None:
        image = Image.new("RGBA", (self.width, self.height))

        for y in range(self.height):
            pillow_y = self.height - 1 - y
            for x in range(self.width):
                image.putpixel((x, pillow_y), self.get_pixel(Point(x, y)).to_rgba_tuple())

        image.save(path)

    def _index(self, point: Point) -> int:
        return point.y * self.width + point.x
