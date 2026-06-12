from __future__ import annotations

from dataclasses import dataclass

from tiny_renderer.math3d import Mat4, Vec3


@dataclass
class Camera:
    position: Vec3
    target: Vec3
    up: Vec3
    fov_degrees: float
    aspect_ratio: float
    near: float
    far: float

    def view_matrix(self) -> Mat4:
        raise NotImplementedError("View matrix construction is intentionally left for you to implement.")

    def projection_matrix(self) -> Mat4:
        raise NotImplementedError("Projection matrix construction is intentionally left for you to implement.")
