from __future__ import annotations

from tiny_renderer.mesh import Mesh


def load_obj(path: str) -> Mesh:
    """Load a tiny OBJ subset later: `v x y z` vertices and `f a b c` faces.

    Start by ignoring normals and UVs.
    """
    raise NotImplementedError("OBJ loading is intentionally left for you to implement.")
