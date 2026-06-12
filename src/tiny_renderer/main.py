from __future__ import annotations

from pathlib import Path

from tiny_renderer.color import BLACK, BLUE, GREEN, RED, WHITE
from tiny_renderer.framebuffer import Framebuffer


def main() -> None:
    framebuffer = Framebuffer(256, 256)
    framebuffer.clear(BLACK)

    framebuffer.set_pixel(16, 16, WHITE)
    framebuffer.set_pixel(32, 48, RED)
    framebuffer.set_pixel(128, 128, GREEN)
    framebuffer.set_pixel(224, 200, BLUE)

    output_path = Path("output") / "framebuffer.png"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    framebuffer.save_png(str(output_path))

    print(f"Saved {output_path}")


if __name__ == "__main__":
    main()
