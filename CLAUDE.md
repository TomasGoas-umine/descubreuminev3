# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Single-page static catalog of umine's 2026 e-learning courses (81 courses, SENCE-eligible training in Chile). No build step, no dependencies, no tests. Deployed to AWS Amplify (`amplify.yml`: empty build, publishes the repo root as-is).

**Everything lives in `index.html`** — CSS (`<style>`, ~lines 11–249), markup (~250–357), and all JS + data (`<script>`, ~358–924). Sibling directories are static assets only: `fichas/` (per-course PDFs), `videos/` + `videos/posters/`, `docu/` (a standalone audit report, not part of the site).

## Running it

Open `index.html` in a browser, or serve the directory (`python3 -m http.server`) — video autoplay and `?lng=en` both work from `file://`, but use a server if testing anything fetch-like. No lint, no test suite.

## Architecture

Render is a plain top-down script, no framework. The bottom of the `<script>` is the entry point: `applyStaticI18n(); buildRail(); buildSidebar(); render();`.

**Data model** — three parallel constant tables keyed consistently; keep them in sync when adding a course:
- `CURSOS` (one long JSON array literal, ~line 615): `{codigo, title, categoria, horas, nivel, imputable, nuevo, description, pdf}`. `codigo` is the SENCE course code and the primary key everywhere.
- `CATS` — category id → `{label, short, icon, color}`. The color drives the card's generated brand art (`brandArt()`) when a course has no video.
- `MEDIA` — `codigo` → video/SCORM media. Keys prefixed `__` (e.g. `__podcast`, `__teaser`) are rail-only entries that aren't courses; they carry `linkTo` pointing at the real `codigo` whose drawer they open.

**Filtering** — `F = {cat, dur, niv, q}` is the single filter state. `aplicar()` applies it, `render()` redraws the grid, `buildSidebar()` redraws facet counts. Any state change calls both.

**i18n** — two-layer, and this is the part most likely to be gotten wrong:
1. Fixed UI strings live in `I18N.es` / `I18N.en`, read via `tt(key)`. `applyStaticI18n()` writes them into elements by id — so **any new user-visible string in the markup needs an id, an entry in both dictionaries, and a line in `applyStaticI18n()`**.
2. Course data is Spanish by default; English is a sparse override map `CURSOS_EN[codigo] = {title, description}` read via `tCurso(c, field)`. Category/duration/level labels have their own override maps (`CATS_LABEL_EN`, `CATS_SHORT_EN`, `DUR_LABEL_EN`, `NIV_LABEL_EN`) behind `catLabel()`/`catShort()`/`durLabel()`/`nivLabel()`. Never read `c.title`, `CATS[x].label`, etc. directly in render code — go through the accessors.

Language comes from `?lng=en`; `setLng()` reloads with the param.

**Video behavior** — cards lazy-load via IntersectionObserver (`wireVideos`, `wireRail`); `src` is only assigned on activation from `data-src`. `LITE` (reduced-motion / saveData / 2g) and `HOVER` gate autoplay and hover-preview. Preserve this when touching card rendering — the page ships several MB of video.

**Overlays** — the drawer (course detail, `openDrawer(codigo)`) and the lightbox (`openLB` / `openLBVideo`) both toggle `document.body.style.overflow`; the lightbox closing must not unlock scroll while the drawer is still open (`closeLB` already checks this).

## Conventions

- Lowercase display copy is intentional throughout (brand voice), including headings and buttons.
- Brand palette lives in `:root` custom properties: kiwi `#86b722`, cyan `#00b3e7`, yellow `#ffd322`, red `#e03728`.
- Course quote CTA points at `https://umine.com/contacto` (set in `openDrawer`), not a mailto.
- PDF paths in `CURSOS` are kebab-case slugs under `fichas/`; video posters are `videos/posters/<name>.jpg` mirroring `videos/<name>.mp4` (`posterOf()` assumes this).
