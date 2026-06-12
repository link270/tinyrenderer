from __future__ import annotations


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

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def get(self, x: int, y: int) -> float:
        if not self.in_bounds(x, y):
            raise IndexError(f"depth coordinate out of bounds: ({x}, {y})")
        return self.values[self._index(x, y)]

    def set(self, x: int, y: int, value: float) -> None:
        if not self.in_bounds(x, y):
            return
        self.values[self._index(x, y)] = value

    def _index(self, x: int, y: int) -> int:
        return y * self.width + x
