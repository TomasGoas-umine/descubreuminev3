from playwright.sync_api import sync_playwright
import os

DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(DIR, "..", "final")
HTML = "file:///" + os.path.join(OUT_DIR, "catalogo-movil.html").replace("\\", "/")
PDF = os.path.join(OUT_DIR, "catalogo-movil.pdf")

with sync_playwright() as p:
    browser = p.chromium.launch()
    # device_scale_factor > 1 makes Chromium rasterize CSS backgrounds/gradients (the cover's
    # navy gradient, the squiggle lines) at a higher native pixel density before embedding them
    # in the PDF — at the default 1x they're only as wide as the CSS page itself (375px), which
    # looks crisp on-screen but turns visibly pixelated the moment any viewer's thumbnail
    # generator (e.g. WhatsApp's PDF preview) zooms or resamples it.
    page = browser.new_page(device_scale_factor=3)
    page.goto(HTML, wait_until="networkidle", timeout=120000)

    list_overflow = page.evaluate("""
    () => {
      const out = []
      document.querySelectorAll('.catpage .list').forEach(list => {
        const rect = list.getBoundingClientRect()
        let maxBottom = 0
        Array.from(list.children).forEach(el => {
          const r = el.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - rect.top) + r.height)
        })
        const overflow = Math.round(maxBottom - rect.height)
        const sec = list.closest('section')
        if (overflow > 0) out.push({ id: sec.id, overflow, kind: list.parentElement.className })
      })
      return out
    }
    """)
    ficha_measure = page.evaluate("""
    () => {
      const out = []
      document.querySelectorAll('.det').forEach(sec => {
        const panel = sec.querySelector('.panel')
        const secRect = sec.getBoundingClientRect()
        let maxBottom = 0
        panel.querySelectorAll('*').forEach(el => {
          const r = el.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - secRect.top) + r.height)
        })
        const pageHeight = secRect.height
        out.push({ id: sec.id, pageHeight: Math.round(pageHeight), contentBottom: Math.round(maxBottom), overflow: Math.round(maxBottom - pageHeight) })
      })
      return out
    }
    """)
    ficha_overflow = [f for f in ficha_measure if f["overflow"] > 0]
    print("catpage list overflow:", len(list_overflow), list_overflow)
    print("ficha sections measured:", len(ficha_measure), "| OVERFLOW:", len(ficha_overflow))
    for f in ficha_overflow:
        print("  OVERFLOW", f)

    page.pdf(path=PDF, print_background=True, prefer_css_page_size=True)
    browser.close()

print("\nwrote", PDF)
