from __future__ import annotations

from dataclasses import dataclass

from tiny_renderer.color import Color


@dataclass
class Texture:
    width: int
    height: int
    pixels: list[Color]

    @classmethod
    def load(cls, path: str) -> "Texture":
        raise NotImplementedError("Texture loading is intentionally left for you to implement.")

    def sample_nearest(self, u: float, v: float) -> Color:
        raise NotImplementedError("Nearest texture sampling is intentionally left for you to implement.")
