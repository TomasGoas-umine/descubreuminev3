# AGENTS.md

## Project

Static single-page catalog site for **umine** (SENCE-eligible e-learning, Chile). No framework, no build step, no dependencies. Pure HTML + inline CSS + inline vanilla JS in `index.html`.

## Dev workflow

- **Serve locally**: XAMPP Apache at `http://localhost/CORE_UMINE/Sin%20título/`
- **Alternative**: `python3 -m http.server 8087` then open `http://localhost:8087`
- **Do NOT open `index.html` with double-click** — `file://` blocks `fetch()` (CORS), so courses won't load
- **Deploy**: AWS Amplify (`amplify.yml`) — zero build phase, serves all static files from root
- **No tests, no lint, no typecheck** — verify by loading in browser

## Architecture

- **`index.html`**: HTML structure + all CSS (inline `<style>`) + all JS (inline `<script>`)
- **`cursos.json`**: course data, categories, media map, and rail extras — fetched at runtime via `fetch('cursos.json')`
  - `categorias`: 10 thematic areas with ES/EN labels, colors, icons
  - `cursos`: 81 course objects with `codigo` (SENCE code), `title`, `description`, `en` (English override), `media`, `pdf`
  - `railExtras`: special tiles (`__podcast`, `__teaser`) that appear in the carousel but aren't standalone courses
- **i18n**: UI strings in `I18N` dict (`es`/`en`) inside `index.html`. Course title/description translations in `cursos.json` under each course's `en` field (fallback to Spanish if missing).
- **PDFs**: course datasheets in `fichas/` — filenames are URL-slugs matching course names, not SENCE codes.

## Conventions

- `text-transform: lowercase` is set globally on `body` — UI text renders lowercase by design; use `.nolow` class to opt out.
- Font: Montserrat (Google Fonts) + Material Icons Round.
- CSS custom properties in `:root` control all colors and spacing.
- All CSS and JS is inline in `index.html` — do not extract to separate files.

## File layout

```
index.html          ← app shell (HTML + CSS + JS)
cursos.json         ← course data (fetched at runtime)
videos/*.mp4        ← course preview videos
videos/posters/     ← video poster images
fichas/*.pdf        ← course datasheets (slug-based filenames)
docu/               ← internal docs
amplify.yml         ← AWS Amplify deploy config
```
