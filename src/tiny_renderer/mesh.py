from __future__ import annotations

from dataclasses import dataclass

from tiny_renderer.math3d import Vec3


@dataclass
class Face:
    vertex_indices: tuple[int, int, int]


@dataclass
class Mesh:
    vertices: list[Vec3]
    faces: list[Face]
