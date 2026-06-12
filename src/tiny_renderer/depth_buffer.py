from __future__ import annotations

from tiny_renderer.math3d import Point


class DepthBuffer:
    def __init__(self, width: int, height: int) -> None:
        if width <= 0:
            raise ValueError("width must be positive")
        if height <= 0:
            raise ValueError("height must be positive")

        self.width = width
        self.height = height
        self.values: list[float] = [float("inf") for _ in range(width * height)]

    def clear(self, value: float = float("inf")) -> None:
        self.values = [value for _ in range(self.width * self.height)]

    def in_bounds(self, point: Point) -> bool:
        return 0 <= point.x < self.width and 0 <= point.y < self.height

    def get(self, point: Point) -> float:
        if not self.in_bounds(point):
            raise IndexError(f"depth coordinate out of bounds: ({point.x}, {point.y})")
        return self.values[self._index(point)]

    def set(self, point: Point, value: float) -> None:
        if not self.in_bounds(point):
            return
        self.values[self._index(point)] = value

    def _index(self, point: Point) -> int:
        return point.y * self.width + point.x
