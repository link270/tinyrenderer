from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int


@dataclass
class Vec2:
    x: float
    y: float


@dataclass
class Vec3:
    x: float
    y: float
    z: float


@dataclass
class Vec4:
    x: float
    y: float
    z: float
    w: float


@dataclass
class Mat4:
    rows: list[list[float]]


# TODO: addition/subtraction
# TODO: scalar multiplication
# TODO: dot product
# TODO: cross product
# TODO: normalization
# TODO: matrix multiplication
# TODO: viewport matrix
# TODO: model matrix
# TODO: view matrix
# TODO: projection matrix
