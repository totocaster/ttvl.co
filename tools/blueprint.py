# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow"]
# ///
"""Draw a concept's blueprint: its model's visible edges on drafting paper.

    uv run tools/blueprint.py ~/path/to/model/blueprint.toml \
        static/visuals/concepts/2026-12-07-desk-camera-blueprint.png

Writes the light picture to the path given (blue lines on white paper with
a pale blue grid) and the dark one beside it with -dark before the
extension (light grey lines on dark grey paper). A concept names the light
one as `concept.blueprint`; the card finds the dark one by that name
(layouts/partials/card.html, docs/concepts.md).

Blender renders the lines (tools/blueprint-lines.py, Freestyle over
holdout materials), so it must be installed: /Applications/Blender.app, or
set BLENDER to its binary. The spec is a TOML file kept with the model,
not in this repository, since it names local paths:

    meshes = ["meshes/*.stl"]      # STL, OBJ, or glTF, relative to the spec
    target = [10, -10, 55]         # the point the camera looks at
    direction = [0.35, -1, -0.22]  # from the target toward the camera
    ortho = 290                    # the width of the view, in model units
    # lens = 50                    # a perspective camera instead
    # skip = ["screw"]             # parts whose names contain these
    # crease = 140                 # degrees; sharper folds draw a line
    # thin = 3.6                   # creases and borders, px at 1920
    # thick = 5.2                  # silhouettes and contours
    #
    # Copies side by side (the whole thing and its insides):
    # [[copies]]
    # right = -64                  # along the camera's right, model units
    # [[copies]]
    # right = 64
    # rotate = 78.5                # about Z, degrees
    # parts = ["Battery", "Board"] # mesh names without extension

Convert a STEP assembly to one STL per solid first, for example with
cadquery: uv run --with cadquery python, then importers.importStep and
exporters.export for each of shape.solids().
"""

import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

from PIL import Image, ImageDraw

SIZE = (1920, 1080)
# paper, minor grid, major grid (every fifth line), ink. Light: the line
# color is the --blueprint token's light value; dark: paper and ink step
# toward the dark ground, the grid fainter.
PAPER = {
    "light": ((255, 255, 255), (40, 104, 204, 24), (40, 104, 204, 52), (26, 76, 168)),
    "dark": ((38, 40, 43), (255, 255, 255, 14), (255, 255, 255, 30), (214, 218, 223)),
}


def blender() -> str:
    for candidate in (os.environ.get("BLENDER"), "/Applications/Blender.app/Contents/MacOS/Blender", shutil.which("blender")):
        if candidate and os.path.exists(candidate):
            return candidate
    sys.exit("blueprint: Blender not found; set BLENDER to its binary")


def paper(lines: Image.Image, mode: str) -> Image.Image:
    """Lay white-on-transparent lines on a sheet of grid paper."""
    ground, minor, major, ink = PAPER[mode]
    w, h = lines.size
    step = w / 40  # 24 px on a 960 px tile
    margin = step / 2  # the grid stops short of the edge, so a tile's frame stays one line
    width = max(1, round(w / 960))
    sheet = Image.new("RGBA", (w, h), ground + (255,))
    grid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(grid)
    # Center the major lines on the sheet.
    x0 = (w % (step * 5)) / 2
    y0 = (h % (step * 5)) / 2
    i, x = 0, x0
    while x < w:
        if margin <= x <= w - margin:
            draw.line([(x, margin), (x, h - margin)], fill=major if i % 5 == 0 else minor, width=width)
        x += step
        i += 1
    i, y = 0, y0
    while y < h:
        if margin <= y <= h - margin:
            draw.line([(margin, y), (w - margin, y)], fill=major if i % 5 == 0 else minor, width=width)
        y += step
        i += 1
    sheet = Image.alpha_composite(sheet, grid)
    stroke = Image.new("RGBA", (w, h), ink + (255,))
    stroke.putalpha(lines.split()[3])
    return Image.alpha_composite(sheet, stroke).convert("RGB")


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__.split("\n\n")[1])
    spec_path = Path(sys.argv[1]).expanduser().resolve()
    out = Path(sys.argv[2])
    spec = tomllib.loads(spec_path.read_text())
    files = []
    for pattern in spec["meshes"]:
        files += sorted(glob.glob(str(spec_path.parent / os.path.expanduser(pattern))))
    if not files:
        sys.exit(f"blueprint: no meshes match {spec['meshes']}")

    with tempfile.TemporaryDirectory() as tmp:
        job = dict(spec, files=files, size=list(spec.get("size", SIZE)), out=str(Path(tmp) / "lines.png"))
        job_path = Path(tmp) / "job.json"
        job_path.write_text(json.dumps(job))
        script = Path(__file__).with_name("blueprint-lines.py")
        result = subprocess.run(
            [blender(), "-b", "--factory-startup", "-P", str(script), "--", str(job_path)],
            capture_output=True, text=True,
        )
        if result.returncode or not Path(job["out"]).exists():
            sys.stderr.write(result.stdout[-2000:] + result.stderr[-2000:])
            sys.exit("blueprint: Blender failed")
        lines = Image.open(job["out"]).convert("RGBA")

    out.parent.mkdir(parents=True, exist_ok=True)
    dark = out.with_name(f"{out.stem}-dark{out.suffix}")
    paper(lines, "light").save(out, optimize=True)
    paper(lines, "dark").save(dark, optimize=True)
    print(out)
    print(dark)


if __name__ == "__main__":
    main()
