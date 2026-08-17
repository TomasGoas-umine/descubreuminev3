"""Same two-pass technique as _tune_and_build.py, scaled to the full 81-course /
10-category mobile catalog. Pass 1 renders every variable-height page at the default
fixed size purely to measure true content height. Pass 2 rebuilds every such page
sized exactly to its own content."""
import subprocess, json, os, sys

DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(DIR)

import build_movil_full as BM

BM.build()

out = subprocess.run([sys.executable, "_measure_pages.py", os.path.join("..", "final", "catalogo-movil.html")],
                      capture_output=True, text=True, cwd=DIR, timeout=180)
if out.returncode != 0:
    print(out.stdout, out.stderr)
    sys.exit(1)
heights = json.loads(out.stdout.strip().splitlines()[-1])
cover_check = heights.pop("_cover_check", None)
print("measured heights (with buffer) for", len(heights), "sections")
if cover_check is not None:
    flag = "OVERFLOW" if cover_check > 1180 else "ok"
    print(f"cover content check: {cover_check}px vs 1180px fixed budget ({flag})")

BM.build(measured_heights=heights)

subprocess.run([sys.executable, "render_movil_full.py"], cwd=DIR, timeout=300)
