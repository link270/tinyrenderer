from __future__ import annotations

from dataclasses import dataclass


@dataclass
class VertexInput:
    pass


@dataclass
class VertexOutput:
    pass


@dataclass
class FragmentInput:
    pass


class BaseShader:
    def vertex(self, vertex_input):
        raise NotImplementedError("Vertex shader behavior is intentionally left for you to implement.")

    def fragment(self, fragment_input):
        raise NotImplementedError("Fragment shader behavior is intentionally left for you to implement.")
