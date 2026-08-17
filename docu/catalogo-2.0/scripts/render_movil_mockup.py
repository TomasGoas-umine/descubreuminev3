from playwright.sync_api import sync_playwright
import os

DIR = os.path.dirname(os.path.abspath(__file__))
HTML = "file:///" + os.path.join(DIR, "catalogo-movil-mockup.html").replace("\\", "/")
PDF = os.path.join(DIR, "catalogo-movil-mockup.pdf")

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(HTML, wait_until="networkidle")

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
    # ficha: measure real content bottom (panel) vs the section's own declared height
    # (812 standard / 1180 tall) — reports both overflow (too tall) and slack (dead space)
    ficha_measure = page.evaluate("""
    () => {
      const out = []
      document.querySelectorAll('.det').forEach(sec => {
        const panel = sec.querySelector('.panel')
        const secRect = sec.getBoundingClientRect()
        const panelRect = panel.getBoundingClientRect()
        let maxBottom = 0
        panel.querySelectorAll('*').forEach(el => {
          const r = el.getBoundingClientRect()
          maxBottom = Math.max(maxBottom, (r.top - secRect.top) + r.height)
        })
        const pageHeight = secRect.height
        out.push({ id: sec.id, pageHeight: Math.round(pageHeight), contentBottom: Math.round(maxBottom), overflow: Math.round(maxBottom - pageHeight), tall: sec.classList.contains('tall') })
      })
      return out
    }
    """)
    print("catpage list overflow:", len(list_overflow), list_overflow)
    print("\nficha content vs page height:")
    for f in ficha_measure:
        flag = "OVERFLOW" if f["overflow"] > 0 else ("slack:" + str(-f["overflow"]))
        print(f"  {f['id']:24s} page={f['pageHeight']:5d} content={f['contentBottom']:5d} {flag} tall={f['tall']}")

    page.pdf(path=PDF, print_background=True, prefer_css_page_size=True)
    browser.close()

print("\nwrote", PDF)
