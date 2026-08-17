import os, random, urllib.parse

DIR = os.path.dirname(os.path.abspath(__file__))

from data import (
    ROOT, OUT_DIR, CURSOS, money, CAT_OVERRIDE,
    IA, IA_SOBRE, IA_APRENDERAS, IA_MODULOS, IA_LOCAL_POSTER,
    KARIN, KARIN_SOBRE, KARIN_APRENDERAS, KARIN_MODULOS,
    modules_html,
)
from informatica_data import INFORMATICA
from normativos_data import NORMATIVOS
from resto_data import RESTO, RESTO_TEASERS

def file_uri(path):
    return "file:///" + urllib.parse.quote(path.replace("\\", "/"), safe="/:")

# milo — the umine mascot, extracted from the brandbook (elementos gráficos, p.32)
MASCOT_POSES = ["wave", "happy", "thinking", "laptop", "search"]
SQUIGGLE_COLORS = ["#86b722", "#00b3e7", "#ffd322"]  # kiwi/cyan/lemon — read clearly on both navy and red
# small single-color scribble accents, brandbook-scale ("usos correctos": chica, en un espacio vacío)
SQUIGGLE_VARIANTS = [
    {"style": "top:56px;right:-26px;width:210px;height:210px;", "vb": "0 0 220 220",
     "d": "M20 130 C 40 60, 110 40, 100 100 C 92 150, 170 150, 160 90 C 155 55, 195 45, 200 20"},
    {"style": "bottom:64px;right:34px;width:170px;height:170px;", "vb": "0 0 170 170",
     "d": "M10 90 C 30 40, 80 30, 75 75 C 70 115, 130 110, 125 65 C 122 40, 155 30, 160 10"},
    {"style": "bottom:36px;right:-14px;width:190px;height:190px;", "vb": "0 0 190 190",
     "d": "M15 150 C 15 90, 70 100, 65 60 C 62 35, 120 35, 115 75 C 112 105, 170 100, 175 150"},
]
MASCOT_LAYOUTS = [
    {"left": 120, "top": 300, "width": 230},
    {"left": 95, "top": 275, "width": 250},
    {"left": 130, "top": 315, "width": 210},
    {"left": 105, "top": 290, "width": 240},
]

def mascot_asset(name):
    return file_uri(os.path.join(OUT_DIR, "assets", "mascot", f"{name}.png"))

# category colors light enough that white text/icons fail WCAG AA (measured contrast
# against #fff below 4:1) — these need navy text instead, same treatment already used
# for the yellow tiles on the categorías page (.on-lemon).
LIGHT_COLORS = {"#f4c84e", "#4eb0e1", "#49a69d", "#85b621", "#f19b41"}

def hd_class(k):
    return " on-light" if k["color"] in LIGHT_COLORS else ""

def _hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def _color_dist(a, b):
    ar, ag, ab = _hex_rgb(a)
    br, bg, bb = _hex_rgb(b)
    return ((ar - br) ** 2 + (ag - bg) ** 2 + (ab - bb) ** 2) ** 0.5

def ficha_hero_deco(codigo, bg_color):
    rng = random.Random(codigo)
    pose = rng.choice(MASCOT_POSES)
    # never pick a squiggle color that matches — or nearly matches — the hero background
    # (distance, not exact string equality: técnicas' #85b621 is visually the same kiwi as
    # the squiggle's #86b722 without being an exact hex match, and would be just as invisible)
    safe_colors = [c for c in SQUIGGLE_COLORS if _color_dist(c, bg_color) > 60] or SQUIGGLE_COLORS
    color = rng.choice(safe_colors)
    squig = rng.choice(SQUIGGLE_VARIANTS)
    layout = rng.choice(MASCOT_LAYOUTS)
    return f"""<img class="milo" style="left:{layout['left']}px;top:{layout['top']}px;width:{layout['width']}px" src="{mascot_asset(pose)}">
      <svg class="squiggle" style="{squig['style']}" viewBox="{squig['vb']}" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="{squig['d']}" stroke="{color}" stroke-width="12" stroke-linecap="round" opacity=".9"/>
      </svg>"""

INFORMATICA_CODES = [
    1238084235, 1238060887, 1238057720, 1238058441, 1238041287,
    1238042913, 1238058951, 1238044827, 1238041924,
]
NORMATIVOS_CODES = [
    1238066146, 1238044804, 1238077244, 1238031731, 1238052580,
    1238033067, 1238058608, 1238054590, 1238054583, 1238086452,
]
TRANSVERSALES_CODES = [
    1238043891, 1238086192, 1238087083, 1238044575, 1238040769,
    1238054620, 1238032261, 1238044802, 1238032260, 1238072596,
    1238072613, 1238058134, 1238058133, 1238053786, 1238054594,
    1238046305, 1238046658, 1238056889, 1238086724, 1238089561,
]
VENTAS_CODES = [
    1238044805, 1238046039, 1238052236, 1238055816, 1238053839, 1238056755,
]
SALUD_CODES = [
    1238032680, 1238041579, 1238037712, 1238058953, 1238073823,
    1238055726, 1238033781, 1238054635,
]
IDIOMAS_CODES = [1238045251, 1238045253, 1238045252, 1238043082]
TECNICAS_CODES = [
    1238039871, 1238057511, 1238031214, 1238041502, 1238042808,
    1238057002, 1238046563, 1238055729, 1238057301, 1238037710,
    1238042764, 1238042809, 1238042912, 1238031632,
]
EMPRENDIMIENTO_CODES = [1238041573, 1238039261, 1238039872, 1238042159]
MARKETING_CODES = [1238061072]
TABLET_CODES = [1238084577, 1238087803, 1238055317, 1238055318, 1238055319]

CATEGORIES = [
    ("normativos", NORMATIVOS_CODES),
    ("informatica", INFORMATICA_CODES),
    ("transversales", TRANSVERSALES_CODES),
    ("ventas", VENTAS_CODES),
    ("salud", SALUD_CODES),
    ("idiomas", IDIOMAS_CODES),
    ("tecnicas", TECNICAS_CODES),
    ("emprendimiento", EMPRENDIMIENTO_CODES),
    ("marketing", MARKETING_CODES),
    ("tablet", TABLET_CODES),
]

CATEGORY_INTRO = {
    "informatica": ("Las herramientas de productividad cambian todos los días. Mantén a tus colaboradores "
        "actualizados con nuestros cursos de informática y software — imputables a tu franquicia SENCE."),
    "normativos": ("Cumplimiento legal y prevención de riesgos, con la profundidad que exige cada normativa "
        "chilena — desde la Ley Karin hasta la Ley 16.744. Imputable a tu franquicia SENCE."),
    "transversales": ("Comunicación, liderazgo, feedback y gestión del cambio — las habilidades que hacen "
        "funcionar a un equipo, más allá del cargo de cada persona. Imputable a tu franquicia SENCE."),
    "ventas": ("Del primer contacto al cierre: gestión de ventas, servicio al cliente y omnicanalidad para "
        "equipos comerciales y de atención. Imputable a tu franquicia SENCE."),
    "salud": ("Prevención, primeros auxilios y bienestar laboral — cuidado real para equipos que trabajan "
        "en salud, terreno o cara al público. Imputable a tu franquicia SENCE."),
    "idiomas": ("Inglés y portugués para el mundo del trabajo, en los niveles que tu equipo realmente "
        "necesita. Imputable a tu franquicia SENCE."),
    "tecnicas": ("Gestión de proyectos, calidad, datos y herramientas operativas — competencias técnicas "
        "específicas para roles que exigen precisión. Imputable a tu franquicia SENCE."),
    "emprendimiento": ("Oficios y proyectos personales, de la idea al resultado: reciclaje, paisajismo, "
        "repostería y confección. Imputable a tu franquicia SENCE."),
    "marketing": ("Gestión de redes sociales para empresas que quieren una presencia digital consistente. "
        "Imputable a tu franquicia SENCE."),
    "tablet": ("Los cursos más pedidos, ahora con tablet incluida para que la capacitación no dependa de "
        "un computador. Imputable a tu franquicia SENCE."),
}

def content_for(codigo):
    if codigo == 1238084235:
        return {"sobre": IA_SOBRE, "aprenderas": IA_APRENDERAS, "modulos": IA_MODULOS}
    if codigo == 1238066146:
        return {"sobre": KARIN_SOBRE, "aprenderas": KARIN_APRENDERAS, "modulos": KARIN_MODULOS}
    if INFORMATICA.get(codigo):
        return INFORMATICA[codigo]
    if NORMATIVOS.get(codigo):
        return NORMATIVOS[codigo]
    if RESTO.get(codigo):
        return RESTO[codigo]
    raise KeyError(f"sin contenido transcrito para el curso {codigo}")

# course thumbnails that are wide labeled diagrams/infographics rather than photos — any
# object-fit:cover crop into the portrait card slot cuts words in half. Fall back to the
# CSS brand pattern instead, same as courses with no image at all.
BAD_CROP_IMAGES = {
    1238042912,  # Design thinking — 5-icon horizontal process banner with text labels
    1238058953,  # IAAS — raw LMS "Bienvenido al curso... Comenzar" screenshot, not course art
    1238086192,  # Feedback en el día a día — video still with a burned-in caption that gets cut mid-word
}

def photo_for(codigo):
    c = CURSOS[codigo]
    if codigo == 1238084235:
        return IA_LOCAL_POSTER
    if codigo == 1238066146:  # Ley Karin para líderes has no image of its own —
        codigo = 1238086452   # reuse "Ley Karin para colaboradores" (same course family)
        c = CURSOS[codigo]
    if codigo in BAD_CROP_IMAGES:
        return None
    m = c.get("media") or {}
    if m.get("poster"):
        return "file:///" + os.path.join(ROOT, m["poster"]).replace("\\", "/")
    return c.get("image")

# live site domain — fichas/*.pdf is deployed there (confirmed 200 OK), so the "descargar
# esta ficha en pdf" button in the standalone catalog PDF resolves to a real public URL
# instead of a local file:// path that only ever worked on the machine that built it.
SITE_URL = "https://main.d11d2t82nbof5z.amplifyapp.com"

def ficha_pdf_url(codigo):
    pdf = CURSOS[codigo].get("pdf")
    return f"{SITE_URL}/{pdf}" if pdf else None

# ---------------------------------------------------------------- vista rápida cards
# short, punchy teaser per course for the vista-rápida card — distinct from the long
# "sobre el curso" paragraph used on the ficha page, so the card doesn't just show a
# paragraph truncated mid-sentence with an ellipsis.
TEASERS = {
    1238066146: "Lidera con las herramientas para prevenir, detectar y actuar frente al acoso laboral.",
    1238044804: "Equilibra tu vida laboral y personal con herramientas prácticas para el día a día.",
    1238077244: "Identifica, previene y actúa frente a riesgos laborales según la normativa vigente.",
    1238031731: "Prevención y protocolos de actuación frente a agresiones en el ámbito de la salud.",
    1238052580: "Seguridad laboral aplicada al retail: emergencias, extintores y ergonomía.",
    1238033067: "Reconoce y manipula extintores de forma segura según la normativa vigente.",
    1238058608: "Domina la legislación laboral chilena, de la contratación a la desvinculación.",
    1238054590: "Modelos de prevención del delito y compliance corporativo, según la ley chilena.",
    1238054583: "Estrategias y herramientas para liderar una cultura laboral verdaderamente inclusiva.",
    1238086452: "Reconoce, previene y actúa frente al acoso laboral con la Ley Karin.",
    1238084235: "Usos prácticos para potenciar tu trabajo con IA generativa.",
    1238060887: "Lleva tu manejo de datos en Excel al siguiente nivel con funciones avanzadas.",
    1238057720: "Domina Excel desde cero: interfaz, datos y fórmulas esenciales.",
    1238058441: "Funciones, gráficos y tablas dinámicas para un Excel más profesional.",
    1238041287: "Da tus primeros pasos en Power BI: instalación, carga de datos e informes.",
    1238042913: "Colabora en línea con todas las herramientas de Microsoft 365.",
    1238058951: "Coordina equipos, reuniones y documentos con Microsoft Teams.",
    1238044827: "Informes avanzados con Power Query, DAX y visualizaciones profesionales.",
    1238041924: "Modela y visualiza datos con mayor profundidad en Power BI.",
    **RESTO_TEASERS,
}

def card_desc(codigo):
    return TEASERS.get(codigo, content_for(codigo)["sobre"])

def course_card(codigo, k):
    c = CURSOS[codigo]
    photo = photo_for(codigo)
    cat_color = k["color"]
    badge = ('<span class="cc-new"><span class="material-icons-round">auto_awesome</span>nuevo</span>'
             if c.get("nuevo") else "")
    img_html = (f'<img src="{photo}"/>' if photo else
                f'<div class="cc-pattern" style="background:{cat_color}"><span class="material-icons-round">{k["icon"]}</span></div>')
    return f"""
    <div class="cc">
      <div class="cc-img">{img_html}{badge}</div>
      <div class="cc-body">
        <div class="cc-top">
          <span class="cc-cat" style="color:{cat_color}"><span class="material-icons-round">{k['icon']}</span>{k['label']}</span>
          <h3>{c['title']}</h3>
          <p>{card_desc(codigo)}</p>
        </div>
        <div class="cc-foot">
          <div class="cc-meta">
            <span class="h"><span class="material-icons-round">schedule</span>{c['horas']} h</span>
            <span class="h"><span class="material-icons-round">tag</span>{c['codigo']}</span>
          </div>
          <div class="cc-price" style="color:{cat_color}">{money(c['imputable'])}</div>
          <div class="cc-actions">
            <a class="cc-btn{' on-light' if cat_color in LIGHT_COLORS else ''}" style="background:{cat_color}" href="#curso-{codigo}">detalles<span class="material-icons-round">north_east</span></a>
            <a class="cc-btn2" href="https://umine.com/contacto" target="_blank">cotizar<span class="material-icons-round">forward_to_inbox</span></a>
          </div>
        </div>
      </div>
    </div>
    """

COURSE_CAT_PAGE = {}  # codigo -> anchor id of the vista-rápida chunk it lives on

def category_pages(cat_key, codes, first_page_num, per_page=6):
    k = CAT_OVERRIDE[cat_key]
    chunks = [codes[i:i + per_page] for i in range(0, len(codes), per_page)]
    out = []
    for i, chunk in enumerate(chunks):
        page_num = first_page_num + i
        anchor = f"cat-{cat_key}" if i == 0 else f"cat-{cat_key}-{i+1}"
        for codigo in chunk:
            COURSE_CAT_PAGE[codigo] = anchor
        cards = "\n".join(course_card(c, k) for c in chunk)
        # always "categoría" — "cursos de {título}" reads fine on its own, but breaks into
        # a disconnected phrase once a page indicator is inserted between it and the h2
        # title below it ("cursos de · página 1 de 2" / "informática y software"). "categoría"
        # works as a standalone breadcrumb label either way, and still avoids the earlier
        # "cursos de cursos normativos" redundancy since it never repeats "cursos".
        eyebrow = "categoría"
        if len(chunks) > 1:
            eyebrow += f" · página {i+1} de {len(chunks)}"
        # header is pixel-identical on every page of a category: same title, same
        # description — the ONLY thing that ever differs between page 1 and a
        # continuation page is the page indicator appended to the eyebrow line.
        head = f"""
  <div class="hd{hd_class(k)}" style="background:{k['color']}">
    <span class="icn material-icons-round">{k['icon']}</span>
    <div class="in">
      <div class="eyebrow">{eyebrow}</div>
      <h2>{k['label']}</h2>
      <p>{CATEGORY_INTRO[cat_key]}</p>
    </div>
  </div>"""
        out.append(f"""
<section class="page catpage" id="{anchor}">
  {head}
  <div class="toppills">
    <a class="pillbtn light" href="#categorias"><span class="material-icons-round">grid_view</span>categorías</a>
  </div>
  <div class="grid g6">
    {cards}
  </div>
  <div class="pagefoot"><span class="brand"><img src="assets/logo.png"> · {len(codes)} cursos de {k['short']}</span><span>{page_num:02d}</span></div>
</section>""")
    return "\n".join(out), len(chunks)

# ---------------------------------------------------------------- ficha + contenido
def ficha_page(codigo, k, content, page_num):
    c = CURSOS[codigo]
    pdf_url = ficha_pdf_url(codigo)
    download_btn = (f'<a class="cta outline" href="{pdf_url}" target="_blank">'
        f'<span class="material-icons-round">download</span>descargar esta ficha en pdf</a>'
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
    # ficha hero always uses milo (the brand mascot) + a small vector squiggle accent,
    # never a photo — the source course photos are small platform thumbnails that
    # pixelate when blown up this large; mascot/svg are always crisp at any size.
    # brandbook rule ("usos correctos de los elementos"): the line accent stays SMALL,
    # single-color, tucked in an empty corner — never a big multi-line motif that
    # competes with the mascot or the title.
    hero = f"""<div class="cc-pattern big" style="background:{k['color']}">
      {ficha_hero_deco(codigo, k['color'])}
    </div>"""
    back_anchor = COURSE_CAT_PAGE.get(codigo, "categorias")
    return f"""
<section class="page det" id="curso-{codigo}">
  <div class="toppills">
    <a class="pillbtn light" href="#{back_anchor}"><span class="material-icons-round">arrow_back</span>volver a todos los cursos</a>
    <a class="pillbtn light" href="#categorias"><span class="material-icons-round">grid_view</span>categorías</a>
  </div>
  <div class="hero">
    {hero}
    <div class="diag"></div>
    <span class="catbadge" style="color:{k['color']}"><span class="material-icons-round">{k['icon']}</span>{k['label']}</span>
    {newribbon}
  </div>
  <div class="panel" style="--CATCOLOR:{k['color']}">
    <span class="eyebrow" style="color:{k['color']}"><span class="material-icons-round">{k['icon']}</span>{k['label']} · código sence {codigo}</span>
    <h1>{c['title']}</h1>
    <p class="lead">{c['description']}</p>
    <div class="chips">
      <div class="chip"><span class="l"><span class="material-icons-round">schedule</span>duración</span><span class="v">{c['horas']} h</span></div>
      <div class="chip"><span class="l"><span class="material-icons-round">trending_up</span>nivel</span><span class="v">{c['nivel']}</span></div>
      <div class="chip hl{hd_class(k)}" style="--CATCOLOR:{k['color']}"><span class="l"><span class="material-icons-round">payments</span>imputable sence</span><span class="v">{money(c['imputable'])}</span></div>
    </div>
    <div class="cols">
      <div class="col">
        <h3 style="--CATCOLOR:{k['color']}"><span class="material-icons-round">info</span>sobre el curso</h3>
        <p class="txt">{content['sobre']}</p>
        <h3 style="--CATCOLOR:{k['color']}"><span class="material-icons-round">flag</span>qué aprenderás</h3>
        <p class="txt">{content['aprenderas']}</p>
      </div>
      <div class="col">
        <h3 style="--CATCOLOR:{k['color']}"><span class="material-icons-round">movie</span>modalidad</h3>
        <div class="modebox">
          <div class="m1" style="--CATCOLOR:{k['color']}"><span class="material-icons-round">{modalidad_icon}</span>{modalidad_title}</div>
          <p>{modalidad_desc}</p>
        </div>
        <a class="seemore" style="--CATCOLOR:{k['color']}" href="#contenido-{codigo}">
          <span class="t">contenido del curso<span>{len(content['modulos'])} {'módulo' if len(content['modulos']) == 1 else 'módulos'} · temario completo</span></span>
          <span class="material-icons-round">arrow_forward</span>
        </a>
        <div class="ctarow">
          <a class="cta big" href="https://umine.com/contacto"><span class="material-icons-round">forward_to_inbox</span>contáctanos</a>
          {download_btn}
        </div>
      </div>
    </div>
  </div>
  <div class="pagefoot"><span class="brand"><img src="assets/{'logo.png' if k['color'] in LIGHT_COLORS else 'logo_white.png'}"></span><span>{page_num:02d}</span></div>
</section>"""

MODULES_PER_PAGE = 4  # only used for courses with >6 módulos (paginate 2x2 instead of shrinking)

def ncols_for(nmod):
    # always 2 columns (never 3): narrower columns force more line-wraps per module
    # card, which makes rows taller, not shorter — this is what caused module cards to
    # overflow onto the page footer for high-bullet-count modules. 2 columns matches the
    # already-safe paginated (>6 módulos) case.
    return 2

# courses whose módulos, though ≤6, carry an unusually high total bullet volume — dense
# enough that even at 2 columns the module cards overflow the page into the footer.
# identified by measuring actual rendered content height (_measure_mod_overflow.py),
# not by module count alone, since bullet density varies a lot course to course.
FORCE_PAGINATE = {1238086192, 1238086724, 1238089561, 1238073823, 1238058608, 1238057720}

def contenido_pages(codigo, k, content, first_page_num):
    c = CURSOS[codigo]
    modulos = content["modulos"]
    nmod = len(modulos)
    if nmod > 6:
        chunks = [modulos[i:i + MODULES_PER_PAGE] for i in range(0, nmod, MODULES_PER_PAGE)]
    elif codigo in FORCE_PAGINATE:
        # dense-content courses that are force-paginated despite having ≤6 módulos (measured
        # overflow, not module count) — chunking by MODULES_PER_PAGE=4 wouldn't actually split
        # them, so split roughly in half instead.
        per_page = max(1, (nmod + 1) // 2)
        chunks = [modulos[i:i + per_page] for i in range(0, nmod, per_page)]
    else:
        chunks = [modulos]
    ncols = ncols_for(nmod)
    out = []
    for i, chunk in enumerate(chunks):
        page_num = first_page_num + i
        page_id = f"contenido-{codigo}" if i == 0 else f"contenido-{codigo}-{i+1}"
        page_hint = f" · página {i+1} de {len(chunks)}" if len(chunks) > 1 else ""
        nav_extra = ""
        if i + 1 < len(chunks):
            nav_extra = f'<a class="pillbtn light" href="#contenido-{codigo}-{i+2}"><span class="material-icons-round">arrow_forward</span>más módulos</a>'
        elif len(chunks) > 1:
            nav_extra = f'<a class="pillbtn light" href="#contenido-{codigo}"><span class="material-icons-round">arrow_back</span>primeros módulos</a>'
        out.append(f"""
<section class="page modpage" id="{page_id}">
  <div class="hd{hd_class(k)}" style="background:{k['color']}">
    <div class="in">
      <span class="eyebrow">{k['label']} · código sence {codigo}</span>
      <h2>contenido del curso — {c['title']}</h2>
      <p>temario completo · {nmod} {'módulo' if nmod == 1 else 'módulos'}{page_hint}</p>
    </div>
  </div>
  <div class="toppills">
    <a class="pillbtn light" href="#curso-{codigo}"><span class="material-icons-round">arrow_back</span>volver a la ficha</a>
    {nav_extra}
    <a class="pillbtn light" href="#{COURSE_CAT_PAGE.get(codigo,'categorias')}"><span class="material-icons-round">apps</span>volver a todos los cursos</a>
    <a class="pillbtn light" href="#categorias"><span class="material-icons-round">grid_view</span>categorías</a>
  </div>
  <div class="cols3" style="--CATCOLOR:{k['color']};--COLS:{ncols}">
    {modules_html(chunk)}
  </div>
  <div class="pagefoot"><span class="brand"><img src="assets/logo.png"></span><span>{page_num:02d}</span></div>
</section>""")
    return "\n".join(out), len(chunks)

def section_divider_page(page_num, n_courses, n_categories):
    return f"""
<section class="page divider" id="fichas-detalladas">
  <svg class="dg-lines" viewBox="0 0 1280 720" fill="none" xmlns="http://www.w3.org/2000/svg">
    <path d="M-40 620 C 200 560, 300 690, 560 630 S 900 550, 1320 610" stroke="#86b722" stroke-width="6" stroke-linecap="round" opacity=".5"/>
    <path d="M-40 660 C 240 610, 320 720, 620 670 S 980 600, 1320 655" stroke="#ffd322" stroke-width="6" stroke-linecap="round" opacity=".35"/>
    <path d="M-40 100 C 220 40, 300 170, 600 110 S 950 40, 1320 100" stroke="#00b3e7" stroke-width="6" stroke-linecap="round" opacity=".4"/>
  </svg>
  <div class="dg-inner">
    <span class="dg-eyebrow">catálogo completo</span>
    <h1>fichas detalladas</h1>
    <p>a partir de aquí: el detalle completo de cada uno de los {n_courses} cursos — sobre el curso, qué aprenderás y el temario completo — agrupados por las {n_categories} categorías que acabas de ver.</p>
  </div>
  <div class="pagefoot"><span class="brand"><img src="assets/logo_white.png"></span><span>{page_num:02d}</span></div>
</section>"""

# ---------------------------------------------------------------- assemble
category_pages_html = []
category_page_counts = {}
page_cursor = 4
for cat_key, codes in CATEGORIES:
    html, n_pages = category_pages(cat_key, codes, page_cursor)
    category_pages_html.append(html)
    category_page_counts[cat_key] = {"start": page_cursor, "n_pages": n_pages}
    page_cursor += n_pages
category_pages_html = "\n".join(category_pages_html)

total_courses = sum(len(codes) for _, codes in CATEGORIES)
detail_pages = [section_divider_page(page_cursor, total_courses, len(CATEGORIES))]
page_cursor += 1

course_pages = {}  # codigo -> {"ficha": pagenum, "n_contenido": n}
for cat_key, codes in CATEGORIES:
    k = CAT_OVERRIDE[cat_key]
    for codigo in codes:
        content = content_for(codigo)
        ficha_pagenum = page_cursor
        detail_pages.append(ficha_page(codigo, k, content, page_cursor)); page_cursor += 1
        contenido_html, n_contenido = contenido_pages(codigo, k, content, page_cursor)
        detail_pages.append(contenido_html); page_cursor += n_contenido
        course_pages[codigo] = {"ficha": ficha_pagenum, "n_contenido": n_contenido}

course_detail_html = "\n".join(detail_pages)
total_pages = page_cursor - 1

with open(os.path.join(DIR, "oficial-template.html"), encoding="utf-8") as f:
    template = f.read()

html = (template
    .replace("__COVER_HERO_PHOTO__", IA_LOCAL_POSTER)
    .replace("__COVER_CARD_PHOTO__", IA_LOCAL_POSTER)
    .replace("__CATEGORY_PAGES__", category_pages_html)
    .replace("__COURSE_DETAIL_PAGES__", course_detail_html)
)

out_path = os.path.join(OUT_DIR, "catalogo-2.0-oficial.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html)

print("wrote", out_path)
_total_cursos = sum(len(codes) for _, codes in CATEGORIES)
print(f"total pages: {total_pages}  ({_total_cursos} cursos en {len(CATEGORIES)} categorías)")

import json as _json
with open(os.path.join(DIR, "_pagemap.json"), "w", encoding="utf-8") as f:
    _json.dump({
        "categories": [{"key": ck, "codes": codes, **category_page_counts[ck]} for ck, codes in CATEGORIES],
        "course_pages": course_pages,
        "total_pages": total_pages,
    }, f)
