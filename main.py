"""Price Check: write the bundled scene to /output/entry.png.

The bounty gate accepts a complete PNG or JPEG at exactly 1024x1024 and
at most 1 MiB, so this program validates the bundled JPEG's framing and
size before copying its bytes to the output path unchanged.
"""

from pathlib import Path

MAX_BYTES = 1_048_576
JPEG_START = b"\xff\xd8"
JPEG_END = b"\xff\xd9"


def main() -> None:
    scene = Path(__file__).resolve().parent / "scene.jpg"
    if not scene.is_file():
        raise FileNotFoundError(f"missing bundled scene: {scene}")
    data = scene.read_bytes()
    if not data.startswith(JPEG_START) or not data.endswith(JPEG_END):
        raise ValueError("scene.jpg is not a complete JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError("scene.jpg exceeds the 1 MiB gate")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    if output.read_bytes() != data:
        raise IOError("written entry does not match the bundled scene")


if __name__ == "__main__":
    main()
