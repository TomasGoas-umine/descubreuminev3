import os
import re
import build_movil as M
import build_oficial as D
from data import CAT_OVERRIDE, CURSOS

DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(DIR, "..", "final")

PER_PAGE = 5


def apply_page_heights(pages_html, heights):
    """Sizes each variable-height section (catpage/det) to its own real content, via a
    per-section named @page rule — same 96dpi conversion the desktop build already uses,
    just applied per-section instead of globally."""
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

    for cat_key, codes in D.CATEGORIES:
        html, n_pages = M.category_pages_mobile(cat_key, codes, page_cursor, PER_PAGE)
        pages.append(html)
        page_cursor += n_pages

    # una sola página por curso — sin páginas de temario/módulos: el detalle completo
    # se accede vía el botón "descargar ficha completa" (link a la ficha real en la web)
    course_pages = {}
    for cat_key, codes in D.CATEGORIES:
        k = CAT_OVERRIDE[cat_key]
        for codigo in codes:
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

    with open(os.path.join(OUT_DIR, "catalogo-movil.html"), "w", encoding="utf-8") as f:
        f.write(html)

    total_courses = sum(len(codes) for _, codes in D.CATEGORIES)
    print("wrote catalogo-movil.html —", total_pages, "pages —", total_courses, "cursos en", len(D.CATEGORIES), "categorías")
    return course_pages


if __name__ == "__main__":
    build()
