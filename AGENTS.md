# AGENTS.md

## Project

Static single-page catalog site for **umine** (SENCE-eligible e-learning, Chile). No framework, no build step, no dependencies. Pure HTML + inline CSS + inline vanilla JS in `index.html`; course data lives in `cursos.json`, loaded via `fetch()` at runtime.

## Dev workflow

- **Serve locally**: XAMPP Apache at `http://localhost/CORE_UMINE/Sin%20título/`
- **Alternative**: `python3 -m http.server 8087` then open `http://localhost:8087`
- **Do NOT open `index.html` with double-click** — `file://` blocks the `fetch('cursos.json')` call (CORS), so the course grid stays empty
- **Deploy**: AWS Amplify (`amplify.yml`) — zero build phase, serves all static files from root
- **No tests, no lint, no typecheck** — verify by loading in browser

## Architecture

- **`index.html`**: HTML structure + all CSS (inline `<style>`) + all JS (inline `<script>`). `applyStaticI18n()` runs immediately on load; `buildRail()`/`buildSidebar()`/`render()` only run after `cursos.json` finishes loading (inside the `fetch().then()`), and a `.catch()` shows an error message in the grid if the fetch fails.
- **`cursos.json`**: course and category data, fetched at runtime via `fetch('cursos.json')`
  - `categorias`: 10 thematic areas, each `{label, short, icon, color, labelEn, shortEn}`
  - `cursos`: 81 course objects — `codigo` (SENCE code), `title`, `description`, `categoria`, `horas`, `nivel`, `imputable`, `nuevo`, `pdf`, `image` (fallback thumbnail, every course has one), optional `media` (per-course video/SCORM info) and `en` (English override for `title`/`description`)
  - `railExtras`: special tiles (`__podcast`, `__teaser`), each keyed by its own `key`, that appear in the carousel but aren't standalone courses — they link to a real course via `linkTo`
- **i18n**: UI strings in `I18N` dict (`es`/`en`) inside `index.html`. Course title/description translations come from each course's `en` field in `cursos.json` (fallback to Spanish if missing); category labels come from `labelEn`/`shortEn` in `cursos.json`; duration/level label translations are hardcoded in `index.html` (`DUR_LABEL_EN`, `NIV_LABEL_EN`), since the duration/level buckets themselves aren't part of `cursos.json`.
- **PDFs**: course datasheets in `fichas/` — filenames are URL-slugs matching course names, not SENCE codes.

## Conventions

- `text-transform: lowercase` is set globally on `body` — UI text renders lowercase by design; use `.nolow` class to opt out.
- Font: Montserrat (Google Fonts) + Material Icons Round.
- CSS custom properties in `:root` control brand colors, font, and header height — spacing/sizing values are hardcoded per rule, not tokenized.
- All CSS and JS is inline in `index.html` — do not extract to separate files.

## File layout

```
index.html          ← app shell (HTML + CSS + JS)
cursos.json         ← course + category data (fetched at runtime)
videos/*.mp4        ← course preview videos
videos/posters/     ← video poster images
fichas/*.pdf        ← course datasheets (slug-based filenames)
docu/               ← internal docs (audit report + unrelated catalogo-2.0 PDF subproject) — not part of the site
amplify.yml         ← AWS Amplify deploy config
```
