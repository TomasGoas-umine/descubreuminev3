# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Single-page static catalog of umine's 2026 e-learning courses (81 courses, SENCE-eligible training in Chile). No build step, no dependencies, no tests. Deployed to AWS Amplify (`amplify.yml`: empty build, publishes the repo root as-is).

`index.html` holds the CSS (`<style>`, ~lines 11–249), markup (~251–357), and all JS logic (`<script>`, ~358–833). Course data itself lives in `cursos.json`, fetched at runtime — nothing about courses or categories is embedded in `index.html`. Sibling directories are static assets: `fichas/` (per-course PDFs), `videos/` + `videos/posters/`. `docu/` holds internal docs that are not part of the site — an i18n/security audit report (`auditoria-i18n-seguridad.html`) plus an unrelated PDF-catalog subproject (`catalogo-2.0/`, with its own scripts/backups/assets).

## Running it

Opening `index.html` by double-click (`file://`) breaks the page: it fetches `cursos.json` on load, and browsers block that fetch under `file://` (CORS), so the course grid never renders. Serve the directory instead — `python3 -m http.server` (or any local Apache/XAMPP root) — then open it over `http://`. No lint, no test suite; verify by loading in a browser.

## Architecture

No framework. `applyStaticI18n()` runs synchronously at the bottom of the script to translate fixed UI strings — it doesn't depend on course data. Everything else waits on `fetch('cursos.json')`: only once that resolves does the `.then()` callback populate `CATS`, `CATS_LABEL_EN`/`CATS_SHORT_EN`, `MEDIA`, `CURSOS`, `CURSOS_EN`, `counts`/`maxc`, and call `buildRail(); buildSidebar(); render();`. A `.catch()` shows a "couldn't load courses" message in the grid if the fetch fails. After the first render, a few `console.warn` sanity checks fire (grid card count should be 81, sidebar counts should sum to 81, `MEDIA.__podcast`/`__teaser` should exist) — useful tripwires if `cursos.json` is edited and something stops lining up.

**Data model** — `cursos.json` has three top-level keys; keep them in sync when adding a course:
- `cursos`: 81 objects, `{codigo, title, categoria, horas, nivel, imputable, nuevo, description, pdf, image, media?, en?}`. `codigo` is the SENCE course code and the primary key everywhere. `image` is a fallback thumbnail URL (all 81 courses have one), used when a course has no `media`. At fetch time, `media` and `en` are stripped off each course into their own runtime tables — the `CURSOS` array that drives the grid only carries the base fields, and is sorted so courses with `MEDIA` come first.
- `categorias`: category id → `{label, short, icon, color, labelEn, shortEn}`. The ES fields become `CATS[id]`; the EN fields are split out into `CATS_LABEL_EN`/`CATS_SHORT_EN`. `color` drives the card's generated brand art (`brandArt()`) when a course has no media.
- `MEDIA` (`codigo` → media) isn't a JSON key — it's assembled at fetch time from every course's `media` field, plus `railExtras` (an array, each item keyed by its own `key`, e.g. `__podcast`, `__teaser`). Those `__`-prefixed entries are rail-only tiles that aren't courses; they carry `linkTo` pointing at the real `codigo` whose drawer they open.

**Filtering** — `F = {cat, dur, niv, q}` is the single filter state. `aplicar()` applies it, `render()` redraws the grid, `buildSidebar()` redraws facet counts. Any state change calls both.

**i18n** — two-layer, and this is the part most likely to be gotten wrong:
1. Fixed UI strings live in `I18N.es` / `I18N.en`, read via `tt(key)`. `applyStaticI18n()` writes them into elements by id — so **any new user-visible string in the markup needs an id, an entry in both dictionaries, and a line in `applyStaticI18n()`**.
2. Course data is Spanish by default; English is a sparse override read via `tCurso(c, field)` from `CURSOS_EN[codigo] = {title, description}`, built at fetch time from each course's `en` field in `cursos.json`. Category label overrides come from `cursos.json`'s `labelEn`/`shortEn` (`CATS_LABEL_EN`/`CATS_SHORT_EN`); duration/level label overrides are hardcoded in `index.html` (`DUR_LABEL_EN`, `NIV_LABEL_EN`), since the `DUR`/`NIV` bucket definitions themselves are constants in the script, not part of `cursos.json`. All four go behind `catLabel()`/`catShort()`/`durLabel()`/`nivLabel()`. Never read `c.title`, `CATS[x].label`, etc. directly in render code — go through the accessors.

Language comes from `?lng=en`. `setLng()` does **not** reload the page — it sets `LNG`, updates the URL via `history.replaceState`, and re-runs `applyStaticI18n(); render(); buildSidebar(); buildRail();` in place.

**Video behavior** — cards lazy-load via IntersectionObserver (`wireVideos`, `wireRail`); `src` is only assigned on activation from `data-src`. `LITE` (reduced-motion / saveData / 2g) disables the observer-driven autoplay entirely; `HOVER` gates the separate hover-preview behavior. Preserve this when touching card rendering — the page ships several MB of video.

**Overlays** — the drawer (course detail, `openDrawer(codigo)`) and the lightbox (`openLB` / `openLBVideo`) both toggle `document.body.style.overflow`; the lightbox closing must not unlock scroll while the drawer is still open (`closeLB` already checks this).

## Conventions

- Lowercase display copy is intentional throughout (brand voice), including headings and buttons.
- Brand palette lives in `:root` custom properties: kiwi `#86b722`, cyan `#00b3e7` (var `--sky`), yellow `#ffd322` (var `--lemon`), red `#e03728` (var `--candy`). Spacing/sizing values are not tokenized — they're hardcoded per rule.
- Course quote CTA points at `https://umine.com/contacto` (set in `openDrawer`), not a mailto.
- PDF paths in `cursos.json` are kebab-case slugs under `fichas/`; video posters are `videos/posters/<name>.jpg` mirroring `videos/<name>.mp4` (`posterOf()` assumes this).
