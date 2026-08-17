import os, random, urllib.parse
from data import (
    ROOT, OUT_DIR, CURSOS, money, CAT_OVERRIDE,
    IA, IA_SOBRE, IA_APRENDERAS, IA_MODULOS, IA_LOCAL_POSTER,
    KARIN, KARIN_SOBRE, KARIN_APRENDERAS, KARIN_MODULOS,
)
from informatica_data import INFORMATICA
from normativos_data import NORMATIVOS
from resto_data import RESTO, RESTO_TEASERS

# reuse everything from the desktop build that isn't page-layout specific: categories,
# ficha filenames, content dispatch, teasers, photo selection, color/contrast logic.
import build_oficial as D

LIGHT_COLORS = D.LIGHT_COLORS
TEASERS = D.TEASERS
BAD_CROP_IMAGES = D.BAD_CROP_IMAGES
MASCOT_POSES = D.MASCOT_POSES
SQUIGGLE_COLORS = D.SQUIGGLE_COLORS
SQUIGGLE_VARIANTS = D.SQUIGGLE_VARIANTS

def file_uri(path):
    return "file:///" + urllib.parse.quote(path.replace("\\", "/"), safe="/:")

def hd_class(k):
    return " on-light" if k["color"] in LIGHT_COLORS else ""

def mascot_asset(name):
    return file_uri(os.path.join(OUT_DIR, "assets", "mascot", f"{name}.png"))

def ficha_hero_deco(codigo, bg_color):
    rng = random.Random(codigo)
    pose = rng.choice(MASCOT_POSES)
    safe_colors = [c for c in SQUIGGLE_COLORS if D._color_dist(c, bg_color) > 60] or SQUIGGLE_COLORS
    color = rng.choice(safe_colors)
    squig = rng.choice(SQUIGGLE_VARIANTS)
    # hero is 200px tall x 375px wide. The category/"curso nuevo" tags sit anchored to
    # the bottom corners (.catbadge/.newribbon) and are allowed to overlap the mascot —
    # a compact hero reads better than reserving a clean band just for the tags.
    layout = rng.choice([
        {"left": 195, "top": 48, "width": 130},
        {"left": 160, "top": 38, "width": 145},
        {"left": 205, "top": 52, "width": 120},
        {"left": 175, "top": 42, "width": 138},
    ])
    squig_layouts = [
        {"style": "top:14px;right:-16px;width:110px;height:110px;", "vb": "0 0 220 220"},
        {"style": "bottom:16px;right:14px;width:90px;height:90px;", "vb": "0 0 170 170"},
        {"style": "bottom:8px;right:-8px;width:100px;height:100px;", "vb": "0 0 190 190"},
    ]
    sq_layout = rng.choice(squig_layouts)
    d = squig["d"]
    return f"""<img class="milo" style="left:{layout['left']}px;top:{layout['top']}px;width:{layout['width']}px" src="{mascot_asset(pose)}">
      <svg class="squiggle" style="{sq_layout['style']}" viewBox="{sq_layout['vb']}" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="{d}" stroke="{color}" stroke-width="10" stroke-linecap="round" opacity=".9"/>
      </svg>"""

def photo_for(codigo):
    return D.photo_for(codigo)

def content_for(codigo):
    return D.content_for(codigo)

def card_desc(codigo):
    return D.card_desc(codigo)

def ficha_pdf_url(codigo):
    return D.ficha_pdf_url(codigo)

# ---------------------------------------------------------------- página 1: cover
# 100% vectorial — dos poses de Milo (la mascota de marca) + líneas squiggle, SIN fotografía
# (la foto de stock/IA usada antes se veía pixelada en el crop angosto de portada móvil,
# y un elemento raster ampliado siempre corre ese riesgo; vector nunca).
def cover_page():
    # 100% vectorial — sin ninguna imagen rasterizada (ni mascota ni logo como PNG), para
    # que la página 1 no dependa de compositing de imágenes en absoluto. El wordmark usa el
    # mismo patrón CSS que ya usa la portada de desktop (texto real, no <img>).
    return """
<section class="page tall" id="cover">
  <div class="top"><span class="wordmark white">um<span class="i">ı</span>ne</span></div>
  <div class="hero-wrap">
    <div class="dots"></div>
    <svg class="lines" viewBox="0 0 375 420" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M-20 120 C 60 70, 120 160, 200 110 S 340 60, 400 100" stroke="#00b3e7" stroke-width="5" stroke-linecap="round" opacity=".6"/>
      <path d="M-20 220 C 80 170, 140 260, 240 210 S 360 160, 400 200" stroke="#86b722" stroke-width="5" stroke-linecap="round" opacity=".5"/>
      <path d="M-20 320 C 80 270, 140 360, 240 310 S 360 260, 400 300" stroke="#ffd322" stroke-width="5" stroke-linecap="round" opacity=".45"/>
      <circle cx="400" cy="100" r="6" fill="#00b3e7" opacity=".8"/>
      <circle cx="-20" cy="220" r="6" fill="#86b722" opacity=".8"/>
      <circle cx="400" cy="300" r="6" fill="#ffd322" opacity=".8"/>
      <circle cx="70" cy="70" r="4" fill="#e03728" opacity=".7"/>
      <circle cx="310" cy="360" r="4" fill="#00b3e7" opacity=".6"/>
    </svg>
  </div>
  <div class="body">
    <h1>catálogo de<br>cursos SENCE</h1>
    <p>Utiliza tu franquicia tributaria SENCE para financiar un curso personalizado o el acceso a nuestro catálogo de primer nivel — 81 cursos, 10 categorías.</p>
    <div class="ctas">
      <a class="cta big" href="#categorias">ver categorías</a>
      <a class="cta ghost" href="https://umine.com/contacto">cursos a medida</a>
    </div>
  </div>
  <div class="stats">
    <div class="stat"><div class="n">+50 mil</div><div class="l">personas capacitadas cada año</div></div>
    <div class="stat"><div class="n">95%<span class="stars">★★★★★</span></div><div class="l">satisfacción de los participantes</div></div>
    <div class="stat"><div class="n">+70</div><div class="l">empresas top de Chile activas mes a mes</div></div>
    <div class="stat"><div class="n">81</div><div class="l">cursos SENCE disponibles hoy</div></div>
  </div>
  <div class="foot"><span>umine · SENCE</span><span>2026</span></div>
</section>"""

# ---------------------------------------------------------------- página 2: servicios
def servicios_page():
    return """
<section class="page svc" id="servicios">
  <div class="hd"><img class="m-logo" src="assets/logo.png" style="margin-bottom:16px;"><h1>Servicios<br>incluidos</h1></div>
  <div class="list">
    <div class="card">
      <h3><span class="material-icons-round">workspace_premium</span>Certificados</h3>
      <p>Al finalizar el curso, cada participante recibirá un certificado digital de realización o aprobación que acredita haber finalizado exitosamente el proceso de capacitación.</p>
    </div>
    <div class="card">
      <h3><span class="material-icons-round">fact_check</span>Reportería</h3>
      <p>Informamos sobre el avance y el rendimiento de los colaboradores mediante métricas semanales asociadas a ingresos, comportamientos y evaluaciones.</p>
    </div>
    <div class="card">
      <h3><span class="material-icons-round">support_agent</span>Soporte</h3>
      <p>Proporcionamos soporte técnico para usuarios y administradores vía e-mail a <b>soporte@umine.com</b> o llamando al teléfono <b>+56 2 2370 2778</b>.</p>
    </div>
  </div>
  <div class="pagefoot"><span class="brand"><img src="assets/logo.png"></span><span>02</span></div>
</section>"""

# ---------------------------------------------------------------- página 3: categorías
def categorias_page():
    tiles = []
    for cat_key, k in CAT_OVERRIDE.items():
        cls = "cat-tile" + hd_class(k)
        words = k["label"].split(" ")
        mid = max(1, len(words) // 2 + len(words) % 2)
        line1, line2 = " ".join(words[:mid]), " ".join(words[mid:])
        tiles.append(
            f'<a class="{cls}" style="background:{k["color"]}" href="#cat-{cat_key}">'
            f'<span class="material-icons-round">{k["icon"]}</span>'
            f'<b>{line1}<br>{line2}</b></a>'
        )
    return f"""
<section class="page catnav" id="categorias">
  <div class="hd">
    <img class="m-logo" src="assets/logo.png">
    <h1 style="margin-top:16px;">Categorías</h1>
    <p>Nuestros cursos divididos por temáticas — toca la categoría para más detalles.</p>
  </div>
  <div class="grid">
    {''.join(tiles)}
  </div>
  <div class="pagefoot"><span class="brand"><img src="assets/logo.png"></span><span>03</span></div>
</section>"""

# ---------------------------------------------------------------- vista rápida de categoría
COURSE_CAT_PAGE = {}

def course_card_mobile(codigo, k):
    c = CURSOS[codigo]
    photo = photo_for(codigo)
    cat_color = k["color"]
    badge = ('<span class="m-cc-new"><span class="material-icons-round">auto_awesome</span>nuevo</span>'
             if c.get("nuevo") else "")
    img_html = (f'<img src="{photo}"/>' if photo else
                f'<div class="m-cc-pattern" style="background:{cat_color}"><span class="material-icons-round">{k["icon"]}</span></div>')
    btn_light = " on-light" if cat_color in LIGHT_COLORS else ""
    return f"""
    <div class="m-cc">
      <div class="m-cc-img">{img_html}{badge}</div>
      <div class="m-cc-body">
        <span class="m-cc-cat" style="color:{cat_color}"><span class="material-icons-round">{k['icon']}</span>{k['label']}</span>
        <h3>{c['title']}</h3>
        <div class="m-cc-foot">
          <div class="m-cc-meta">
            <span class="h"><span class="material-icons-round">schedule</span>{c['horas']} h</span>
          </div>
          <div class="m-cc-price" style="color:{cat_color}">{money(c['imputable'])}</div>
        </div>
        <a class="m-cc-btn{btn_light}" style="background:{cat_color};margin-top:8px;justify-content:center;" href="#curso-{codigo}">detalles<span class="material-icons-round">north_east</span></a>
      </div>
    </div>"""

def category_pages_mobile(cat_key, codes, first_page_num, per_page):
    """per_page is a starting guess — mobile pagination is verified/tuned empirically
    (measured DOM overflow), same approach used for the desktop build."""
    k = CAT_OVERRIDE[cat_key]
    chunks = [codes[i:i + per_page] for i in range(0, len(codes), per_page)]
    out = []
    for i, chunk in enumerate(chunks):
        page_num = first_page_num + i
        anchor = f"cat-{cat_key}" if i == 0 else f"cat-{cat_key}-{i+1}"
        for codigo in chunk:
            COURSE_CAT_PAGE[codigo] = anchor
        cards = "\n".join(course_card_mobile(c, k) for c in chunk)
        eyebrow = "categoría"
        if len(chunks) > 1:
            eyebrow += f" · página {i+1} de {len(chunks)}"
        out.append(f"""
<section class="page catpage" id="{anchor}">
  <div class="hd{hd_class(k)}" style="background:{k['color']}">
    <span class="icn material-icons-round">{k['icon']}</span>
    <div class="in">
      <div class="eyebrow">{eyebrow}</div>
      <h2>{k['label']}</h2>
      <p>{D.CATEGORY_INTRO[cat_key]}</p>
    </div>
  </div>
  <div class="list">
    {cards}
  </div>
  <div class="pagefoot"><span class="brand"><img src="assets/logo.png"> · {len(codes)} cursos de {k['short']}</span><span>{page_num:02d}</span></div>
</section>""")
    return "\n".join(out), len(chunks)

# ---------------------------------------------------------------- ficha
# a single continuous page per ficha (hero + everything below) — merged per design-panel
# recommendation instead of the earlier artificial "página 1/2" split. Most courses fit the
# standard 812px page comfortably at this larger type scale; a small set of longer courses
# (module-heavy or long copy) use the taller ".page.tall" variant instead, same escape-valve
# pattern already proven on the desktop build (FORCE_PAGINATE / measured overflow).
TALL_FICHAS = set()  # populated by the mockup/full build script after measuring overflow

def ficha_page_mobile(codigo, k, content, page_num):
    c = CURSOS[codigo]
    pdf_url = ficha_pdf_url(codigo)
    download_btn = (f'<a class="cta outline" href="{pdf_url}" target="_blank">'
        f'<span class="material-icons-round">download</span>descargar ficha completa</a>'
        if pdf_url else "")
    if codigo == 1238084235:
        modalidad_icon, modalidad_title, modalidad_desc = (
            "smart_display", "video ia hiperrealista",
            "producción audiovisual propia de estudio umine, autogestionado y disponible on-demand.")
    elif (CURSOS[codigo].get("media") or {}).get("scorm"):
        modalidad_icon, modalidad_title, modalidad_desc = (
            "touch_app", "scorm interactivo",
            "curso autogestionado con casos y checkpoints de comprensión, sin necesidad de video.")
    else:
        modalidad_icon, modalidad_title, modalidad_desc = (
            "laptop_mac", "e-learning interactivo",
            "curso autogestionado con checkpoints de comprensión en cada módulo, disponible on-demand.")
    newribbon = ('<span class="newribbon"><span class="material-icons-round">auto_awesome</span>curso nuevo</span>'
                 if c.get("nuevo") else "")
    hero = f"""<div class="cc-pattern-wrap" style="position:absolute;inset:0;background:{k['color']}">
      {ficha_hero_deco(codigo, k['color'])}
    </div>"""
    back_anchor = COURSE_CAT_PAGE.get(codigo, "categorias")
    page_cls = "page det" + (" tall" if codigo in TALL_FICHAS else "")

    return f"""
<section class="{page_cls}" id="curso-{codigo}">
  <div class="pill-back"><a class="pillbtn light" href="#{back_anchor}"><span class="material-icons-round">arrow_back</span>volver</a></div>
  <div class="pill-cats"><a class="pillbtn light" href="#categorias"><span class="material-icons-round">grid_view</span>categorías</a></div>
  <div class="hero">
    {hero}
    <span class="catbadge" style="color:{k['color']}"><span class="material-icons-round">{k['icon']}</span>{k['label']}</span>
    {newribbon}
  </div>
  <div class="panel" style="--CATCOLOR:{k['color']}">
    <span class="eyebrow" style="color:{k['color']}"><span class="material-icons-round">{k['icon']}</span>código sence {codigo}</span>
    <h1>{c['title']}</h1>
    <p class="lead">{c['description']}</p>
    <div class="chips">
      <div class="chip"><span class="l"><span class="material-icons-round">schedule</span>duración</span><span class="v">{c['horas']} h</span></div>
      <div class="chip"><span class="l"><span class="material-icons-round">trending_up</span>nivel</span><span class="v">{c['nivel']}</span></div>
      <div class="chip hl{hd_class(k)}" style="--CATCOLOR:{k['color']}"><span class="l"><span class="material-icons-round">payments</span>imputable</span><span class="v">{money(c['imputable'])}</span></div>
    </div>
    <div class="col">
      <h3 style="--CATCOLOR:{k['color']}"><span class="material-icons-round">info</span>sobre el curso</h3>
      <p class="txt">{content['sobre']}</p>
    </div>
    <div class="col">
      <h3 style="--CATCOLOR:{k['color']}"><span class="material-icons-round">flag</span>qué aprenderás</h3>
      <p class="txt">{content['aprenderas']}</p>
    </div>
    <div class="col">
      <h3 style="--CATCOLOR:{k['color']}"><span class="material-icons-round">movie</span>modalidad</h3>
      <div class="modebox">
        <div class="m1" style="--CATCOLOR:{k['color']}"><span class="material-icons-round">{modalidad_icon}</span>{modalidad_title}</div>
        <p>{modalidad_desc}</p>
      </div>
    </div>
    <div class="ctarow">
      {download_btn}
      <a class="cta" href="https://umine.com/contacto"><span class="material-icons-round">forward_to_inbox</span>contáctanos</a>
    </div>
  </div>
  <div class="pagefoot" style="position:relative;left:0;right:0;bottom:0;padding:0 22px 32px;"><span class="brand"><img src="assets/logo.png"></span><span>{page_num:02d}</span></div>
</section>"""

