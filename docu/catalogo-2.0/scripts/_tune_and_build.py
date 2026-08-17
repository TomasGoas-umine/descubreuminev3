"""Two-pass mobile mockup build: pass 1 renders every variable-height page (category
vista-rápida, temario/módulos, ficha) at the default fixed size, purely to measure true
content height (overflow:hidden clips paint, not layout). Pass 2 rebuilds every such page
sized exactly to its own content — no whitespace, no clipping, whatever height that
page's real content needs."""
import subprocess, json, os, sys

DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(DIR)

import build_movil_mockup as BM

BM.build()

out = subprocess.run([sys.executable, "_measure_pages.py"], capture_output=True, text=True, cwd=DIR)
if out.returncode != 0:
    print(out.stdout, out.stderr)
    sys.exit(1)
heights = json.loads(out.stdout.strip().splitlines()[-1])
print("measured heights (with buffer):", heights)

BM.build(measured_heights=heights)

subprocess.run([sys.executable, "render_movil_mockup.py"], cwd=DIR)
