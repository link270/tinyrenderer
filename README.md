# tiny_python_renderer

A tiny educational software rasterizer scaffold inspired by `ssloy/tinyrenderer`.

This project uses https://github.com/ssloy/tinyrenderer as a learning guide and point of reference, but the renderer code here is intentionally left for you to implement yourself in Python.

This project is intentionally plain. It avoids graphics APIs and high-level rendering libraries so the important rendering work can be implemented manually while learning. Pillow is used only for writing PNG image files; image encoding is not the renderer.

The first goal is only to generate an image file by manually setting pixels in a framebuffer.

## Setup

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
python -m tiny_renderer.main
```

On macOS or Linux, activate the virtual environment with:

```sh
source .venv/bin/activate
```

## Learning Roadmap

1. framebuffer / pixels
2. lines
3. wireframe triangles
4. filled triangles
5. barycentric coordinates
6. z-buffer
7. simple OBJ loading
8. camera and projection
9. flat/Gouraud-style lighting
10. texture sampling
11. perspective-correct interpolation

The important algorithm TODOs are intentionally left blank for you to implement manually.
