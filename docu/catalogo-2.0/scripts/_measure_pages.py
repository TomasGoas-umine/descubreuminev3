"""Measures the true natural content height of every variable-height page type
(category vista-rápida, ficha) regardless of the CSS-imposed .page height —
overflow:hidden clips paint, not layout, so getBoundingClientRect on children
still reports their real position even when visually cut off."""
from playwright.sync_api import sync_playwright
import os, json, sys

DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = sys.argv[1] if len(sys.argv) > 1 else "catalogo-movil-mockup.html"
HTML = "file:///" + os.path.join(DIR, FILENAME).replace("\\", "/")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(HTML, wait_until="networkidle")

    heights = page.evaluate("""
    () => {
      const out = {}

      document.querySelectorAll('.catpage').forEach(sec => {
        const secRect = sec.getBoundingClientRect()
        const list = sec.querySelector('.list')
        let maxBottom = 0
        Array.from(list.children).forEach(el => {
          const r = el.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - secRect.top) + r.height)
        })
        out[sec.id] = Math.round(maxBottom) + 46
      })

      const catnav = document.querySelector('#categorias')
      if (catnav) {
        const secRect = catnav.getBoundingClientRect()
        const grid = catnav.querySelector('.grid')
        let maxBottom = 0
        Array.from(grid.children).forEach(el => {
          const r = el.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - secRect.top) + r.height)
        })
        out['categorias'] = Math.round(maxBottom) + 46
      }

      // cover uses the static .page.tall size (not a per-build custom @page) so that
      // page 1 — the only page most PDF viewers ever generate a thumbnail from — has
      // the exact same MediaBox as the rest of the document, not a bespoke one-off
      // size. Still measured here (as "_cover_check", not "cover") purely to catch
      // overflow against that fixed 1180px budget, never to drive a dynamic page.
      const cover = document.querySelector('#cover')
      if (cover) {
        const secRect = cover.getBoundingClientRect()
        let maxBottom = 0
        cover.querySelectorAll('.top, .hero-wrap, .body, .stats, .foot').forEach(el => {
          const r = el.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - secRect.top) + r.height)
        })
        out['_cover_check'] = Math.round(maxBottom) + 8
      }

      document.querySelectorAll('.det').forEach(sec => {
        const secRect = sec.getBoundingClientRect()
        const panel = sec.querySelector('.panel')
        const foot = sec.querySelector('.pagefoot')
        let maxBottom = 0
        panel.querySelectorAll('*').forEach(el => {
          const r = el.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - secRect.top) + r.height)
        })
        if (foot) {
          const r = foot.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - secRect.top) + r.height)
        }
        out[sec.id] = Math.round(maxBottom) + 16
      })

      return out
    }
    """)
    print(json.dumps(heights))
    browser.close()
