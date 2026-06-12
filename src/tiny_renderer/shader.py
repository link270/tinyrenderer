from __future__ import annotations

from dataclasses import dataclass

from tiny_renderer.color import Color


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
    def vertex(self, vertex_input: VertexInput) -> VertexOutput:
        raise NotImplementedError("Vertex shader behavior is intentionally left for you to implement.")

    def fragment(self, fragment_input: FragmentInput) -> Color:
        raise NotImplementedError("Fragment shader behavior is intentionally left for you to implement.")
