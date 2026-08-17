import os, json
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter
from data import CURSOS, CAT_OVERRIDE

DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(DIR, "..", "final")
HTML = "file:///" + os.path.join(OUT_DIR, "catalogo-2.0-oficial.html").replace("\\", "/")
PDF = os.path.join(OUT_DIR, "catalogo-2.0-oficial.pdf")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(device_scale_factor=3)
    page.goto(HTML, wait_until="networkidle")
    page.pdf(path=PDF, print_background=True, prefer_css_page_size=True)
    browser.close()

with open(os.path.join(DIR, "_pagemap.json"), encoding="utf-8") as f:
    pm = json.load(f)

writer = PdfWriter(clone_from=PDF)

top = writer.add_outline_item("catálogo de cursos umine — muestra oficial", 0)
writer.add_outline_item("servicios incluidos / contacto", 1, parent=top)
writer.add_outline_item("categorías", 2, parent=top)

for cat in pm["categories"]:
    label = CAT_OVERRIDE[cat["key"]]["label"]
    cat_bm = writer.add_outline_item(f"vista rápida — {label}", cat["start"] - 1, parent=top)
    for codigo in cat["codes"]:
        title = CURSOS[int(codigo)]["title"] if isinstance(codigo, str) else CURSOS[codigo]["title"]
        cp = pm["course_pages"][str(codigo)]
        curso_bm = writer.add_outline_item(title, cp["ficha"] - 1, parent=cat_bm)
        if cp["n_contenido"] > 1:
            cont_bm = writer.add_outline_item("contenido del curso", cp["ficha"], parent=curso_bm)
            for i in range(1, cp["n_contenido"]):
                writer.add_outline_item(f"módulos — página {i+1}", cp["ficha"] + i, parent=cont_bm)
        else:
            writer.add_outline_item("contenido del curso", cp["ficha"], parent=curso_bm)

with open(PDF, "wb") as f:
    writer.write(f)

print("wrote", PDF, "| total pages:", pm["total_pages"])
