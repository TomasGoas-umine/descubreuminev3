import json, os

ROOT = r"c:\Users\Asus\Desktop\dev-umine\Umine\descubre-uminev2"
OUT_DIR = os.path.join(ROOT, "docu", "catalogo-2.0", "final")

with open(os.path.join(ROOT, "cursos.json"), encoding="utf-8") as f:
    _DATA = json.load(f)

CATS = _DATA["categorias"]
CURSOS = {c["codigo"]: c for c in _DATA["cursos"]}

def money(n):
    return "$" + f"{n:,}".replace(",", ".")

def cat(codigo):
    return CATS[CURSOS[codigo]["categoria"]]

# Color/icon scheme replicated (pixel-sampled) from the ORIGINAL print catalog
# (docu/catalogo_cursos_umine_escritorio_marzo_2026_online.pdf). This is the canonical
# source for every catalog-2.0 build script — do NOT read colors off cursos.json's
# `categorias` table, its color assignment doesn't match the original catalog (e.g.
# cursos.json has informatica=cyan, but the original print catalog uses red for it).
# pixel-sampled directly from the original print catalog (catalogo_cursos_umine_escritorio_
# marzo_2026_online.pdf), cross-checked against TWO independent sources within that same PDF —
# the "Categorías" index page (p.3) and each category's own detail-page header band — sampling
# many points per swatch and confirming a flat, non-gradient, repeatable color at each (see
# session notes: informática, ventas and salud had drifted noticeably from the original; the
# rest were within 1-3 rgb units and tightened to the exact sampled value).
CAT_OVERRIDE = {
    "normativos":     {"color": "#1d2a4e", "icon": "assignment",         "label": "cursos normativos",                      "short": "normativos"},
    "informatica":    {"color": "#cf4634", "icon": "devices",            "label": "informática y software",                 "short": "informática"},
    "transversales":  {"color": "#565f9b", "icon": "psychology",         "label": "competencias transversales",             "short": "transversales"},
    "ventas":         {"color": "#f4c84e", "icon": "storefront",         "label": "ventas y servicios",                     "short": "ventas"},
    "salud":          {"color": "#4eb0e1", "icon": "health_and_safety",  "label": "salud y prevención",                     "short": "salud"},
    "idiomas":        {"color": "#49a69d", "icon": "public",             "label": "academia de idiomas",                    "short": "idiomas"},
    "tecnicas":       {"color": "#85b621", "icon": "engineering",        "label": "competencias técnicas específicas",      "short": "técnicas"},
    "emprendimiento": {"color": "#f19b41", "icon": "volunteer_activism", "label": "emprendimiento y desarrollo personal",   "short": "emprendimiento"},
    "marketing":      {"color": "#245fa4", "icon": "campaign",           "label": "marketing digital",                      "short": "marketing"},
    "tablet":         {"color": "#1d2a4e", "icon": "tablet_mac",         "label": "cursos con tablet",                      "short": "tablet"},
}

def cat_override(codigo):
    return CAT_OVERRIDE[CURSOS[codigo]["categoria"]]

IA = CURSOS[1238084235]
IA_CAT = cat_override(1238084235)
KARIN = CURSOS[1238066146]
KARIN_CAT = cat_override(1238066146)

# real copy, transcribed verbatim from the existing per-course fichas
# (fichas/inteligencia-artificial-en-accion.pdf and fichas/ley-karin-para-lideres.pdf)
IA_SOBRE = ("Este curso transforma tu forma de trabajar integrando inteligencia artificial generativa de "
    "manera estratégica y ética en tu día a día profesional. A través de metodología práctica, aprenderás "
    "a construir prompts efectivos, seleccionar herramientas apropiadas (ChatGPT, Gemini, Copilot) y "
    "automatizar tareas repetitivas con verificación de fuentes.")
IA_APRENDERAS = ("Dominarás el uso estratégico de herramientas de IA generativa, identificando cuándo aplicar "
    "ChatGPT, Gemini o Copilot según las necesidades específicas de cada tarea. Construirás prompts "
    "estructurados que generen resultados precisos y profesionales, mientras implementas procesos de "
    "automatización que respetan la seguridad de datos. Desarrollarás un sistema personal de actualización "
    "continua en tecnologías emergentes, culminando con la creación de un asistente digital adaptado a tu "
    "contexto laboral.")
IA_MODULOS = [
    ("1", "La revolución que está sucediendo frente a tus ojos", [
        "revoluciones invisibles: cómo pequeños cambios generan transformaciones masivas",
        "descubrimientos accidentales que abrieron camino a la ia actual",
        "por qué tu cerebro ya está preparado para trabajar con ia",
        "la ventaja invisible: cómo la ia nivela el campo de juego profesional",
    ]),
    ("2", "El arte de conversar con máquinas (y que te entiendan)", [
        "el poder del contexto en las interacciones con ia",
        "los cinco elementos clave de un buen prompt: rol, contexto, tarea, formato y restricciones",
        "la iteración como base de la mejora continua",
        "el rol humano: mantener el control y aplicar criterio crítico",
        "sesgos en los modelos y cómo detectarlos",
        "cómo enseñar a la ia tu propio estilo comunicacional",
    ]),
    ("3", "Conoce a tu nuevo equipo: las herramientas que van a cambiar tu forma de trabajar", [
        "chatgpt: versatilidad, fortalezas y limitaciones",
        "gemini: integración con google workspace",
        "microsoft copilot: ia dentro de word, excel, powerpoint, outlook y teams",
        "claude y perplexity: análisis de documentos y verificación con fuentes",
        "cómo elegir la herramienta correcta para cada tarea",
        "errores comunes en la adopción de herramientas de ia",
    ]),
    ("4", "De la teoría a la acción: transformando tu día a día con IA", [
        "identificación y automatización de tareas repetitivas",
        "escritura asistida: borradores y personalización humana",
        "análisis de datos accesible sin ser analista",
        "investigación eficiente con ia y verificación de fuentes",
    ]),
    ("5", "Las preguntas que todos tenemos (y nadie se atreve a hacer)", [
        "privacidad de datos y cómo proteger información sensible",
        "sesgos de la ia: culturales, de género y socioeconómicos",
        "verificación en la era de las alucinaciones convincentes",
    ]),
    ("6", "El cambio de mentalidad: aprender, desaprender y reaprender", [
        "el ciclo de vida acelerado de las habilidades tecnológicas",
        "neuroplasticidad y aprendizaje continuo en cualquier etapa de la vida",
        "cómo transformar el miedo en curiosidad y oportunidad",
        "diseño de un sistema personal de evolución continua",
    ]),
    ("7", "Mi primer copiloto: llevando la IA a una tarea real", [
        "identificación de una tarea laboral concreta ideal para comenzar",
        "diseño de un flujo de trabajo con ia aplicado a tu contexto",
        "iteración y refinamiento de tu primer copiloto digital",
        "evaluación de impacto y medición de resultados",
    ]),
]

KARIN_SOBRE = ("Descubre cómo crear un entorno laboral seguro y respetuoso con nuestro curso sobre prevención "
    "del acoso laboral y sexual. A través de contenido detallado y práctico, aprenderás a identificar, "
    "prevenir y manejar situaciones de acoso y violencia en el lugar de trabajo conforme a la Ley 21.643.")
KARIN_APRENDERAS = ("Aprenderás a identificar y gestionar el acoso laboral, sexual y la violencia en el trabajo, "
    "profundizando en las leyes y protocolos relevantes para asegurar un entorno seguro y respetuoso. "
    "Explorarás métodos prácticos para prevenir situaciones de acoso y cómo actuar eficazmente ante incidentes.")
KARIN_MODULOS = [
    ("1", "Acoso y violencia en el trabajo", [
        "fundamentos legales conforme a la ley 21.643",
        "definiciones de acoso laboral, acoso sexual y violencia en el trabajo",
        "modificaciones significativas introducidas por la ley",
        "identificación de comportamientos que constituyen acoso laboral y sexual",
        "ejemplos específicos de acoso laboral, acoso sexual y violencia en el trabajo",
        "errores comunes en el liderazgo",
        "mejores prácticas para manejar situaciones de acoso y violencia",
    ]),
    ("2", "Prevención y gestión de incidentes", [
        "guía para desarrollar protocolos de prevención y actuación",
        "definición de conductas inapropiadas y evaluación de riesgos",
        "medidas preventivas",
        "proceso de investigación y manejo de denuncias",
        "estructura de la investigación",
        "directrices para un correcto proceso de investigación",
        "comunicación de sanciones y medidas de resguardo",
        "resolución de conflictos y manejo de secuelas de acoso",
        "evaluación del ambiente laboral y mediación entre las partes",
        "fomento de una cultura de apertura y comunicación",
    ]),
]

IA_LOCAL_POSTER = "file:///" + os.path.join(ROOT, "videos", "posters", "ia_hiper.jpg").replace("\\", "/")
PIXAR_LOCAL_POSTER = "file:///" + os.path.join(ROOT, "videos", "posters", "pixar.jpg").replace("\\", "/")

def modules_html(modulos, css_class="mod"):
    cards = []
    for num, titulo, items in modulos:
        lis = "\n".join(f"<li>{it}</li>" for it in items)
        cards.append(f"""
        <div class="{css_class}">
          <div class="mod-hd"><span class="mod-num">{num}</span><h4>{titulo}</h4></div>
          <ul>{lis}</ul>
        </div>
        """)
    return "\n".join(cards)
