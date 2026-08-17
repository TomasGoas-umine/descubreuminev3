import os
import re
import build_movil as M
from data import CAT_OVERRIDE, CURSOS

DIR = os.path.dirname(os.path.abspath(__file__))

NORMATIVOS_CODES = [
    1238066146, 1238044804, 1238077244, 1238031731, 1238052580,
    1238033067, 1238058608, 1238054590, 1238054583, 1238086452,
]
INFORMATICA_CODES = [
    1238084235, 1238060887, 1238057720, 1238058441, 1238041287,
    1238042913, 1238058951, 1238044827, 1238041924,
]
TRANSVERSALES_CODES = [
    1238043891, 1238086192, 1238087083, 1238044575, 1238040769,
    1238054620, 1238032261, 1238044802, 1238032260, 1238072596,
    1238072613, 1238058134, 1238058133, 1238053786, 1238054594,
    1238046305, 1238046658, 1238056889, 1238086724, 1238089561,
]

PER_PAGE = 5

SAMPLE_FICHAS = [1238066146, 1238084235, 1238086192, 1238044805]


def apply_page_heights(pages_html, heights):
    """Sizes each variable-height section (catpage/modpage/det) to its own real
    content, via a per-section named @page rule — same 96dpi conversion the
    desktop build already uses, just applied per-section instead of globally.
    Sections not in `heights` keep their default fixed .page/.page.tall size."""
    extra_style = []
    for sid, h in heights.items():
        page_name = "p" + re.sub(r"[^a-zA-Z0-9]", "", sid)
        pattern = f'id="{sid}">'
        replacement = f'id="{sid}" style="height:{h}px;page:{page_name};">'
        if pattern not in pages_html:
            continue
        pages_html = pages_html.replace(pattern, replacement, 1)
        pt = round(h * 0.75, 2)
        extra_style.append(f"@page {page_name} {{ size: 281.25pt {pt}pt; margin: 0; }}\n")
    return pages_html, "".join(extra_style)


def build(measured_heights=None):
    pages = []
    page_cursor = 1

    pages.append(M.cover_page()); page_cursor += 1
    pages.append(M.servicios_page()); page_cursor += 1
    pages.append(M.categorias_page()); page_cursor += 1

    for cat_key, codes in [("normativos", NORMATIVOS_CODES), ("informatica", INFORMATICA_CODES), ("transversales", TRANSVERSALES_CODES)]:
        html, n_pages = M.category_pages_mobile(cat_key, codes, page_cursor, PER_PAGE)
        pages.append(html)
        page_cursor += n_pages

    # una sola página por curso — sin páginas de temario/módulos: el detalle completo
    # se accede vía el botón "descargar ficha completa" (link a la ficha real en la web)
    course_pages = {}
    for codigo in SAMPLE_FICHAS:
        k = CAT_OVERRIDE[CURSOS[codigo]["categoria"]]
        content = M.content_for(codigo)
        ficha_pagenum = page_cursor
        pages.append(M.ficha_page_mobile(codigo, k, content, page_cursor))
        page_cursor += 1
        course_pages[codigo] = {"ficha": ficha_pagenum}

    total_pages = page_cursor - 1
    pages_html = "\n".join(pages)

    extra_style = ""
    if measured_heights:
        pages_html, extra_style = apply_page_heights(pages_html, measured_heights)

    with open(os.path.join(DIR, "movil-template.html"), encoding="utf-8") as f:
        template = f.read()

    html = template.replace("__PAGES__", pages_html)
    if extra_style:
        html = html.replace("</style>", extra_style + "</style>")

    with open(os.path.join(DIR, "catalogo-movil-mockup.html"), "w", encoding="utf-8") as f:
        f.write(html)

    print("wrote catalogo-movil-mockup.html —", total_pages, "pages")
    print("sample fichas:", {c: course_pages[c]["ficha"] for c in SAMPLE_FICHAS})
    return course_pages


if __name__ == "__main__":
    build()
