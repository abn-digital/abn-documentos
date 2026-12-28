#!/usr/bin/env python3
"""Revisión visual de un documento ABN ya armado. Opcional: necesita Playwright y Chrome o Chromium.

    python3 revisar.py informe.html

Abre el documento en seis anchos de pantalla y revisa que nada desborde, que el inicio entre en la
primera pantalla, que no haya texto cortado ni errores. Saca capturas y el PDF en una carpeta
"[nombre]-revision" al lado del documento. Mirá las capturas: la revisión automática no ve todo.

Si no tenés Playwright: pip install playwright && python3 -m playwright install chromium
"""
import sys
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("Falta Playwright. Instalalo con: pip install playwright && python3 -m playwright install chromium")
    sys.exit(3)

ANCHOS = [(390, 844), (768, 1024), (1024, 768), (1280, 720), (1440, 900), (1920, 1080)]
SIN_ANIMACION = "[data-r]{opacity:1!important;transform:none!important;transition:none!important}.g3{animation:none!important}"
CORTADOS = """() => [...document.querySelectorAll('main *')].filter(e => !e.children.length
  && e.scrollWidth > e.clientWidth + 1 && !e.closest('.tw,.code,.hist')
  && getComputedStyle(e).overflow !== 'visible').map(e => (e.className || e.tagName) + ': ' + e.textContent.trim().slice(0, 40))"""


def abrir_navegador(p):
    for canal in ("chrome", None):
        try:
            return p.chromium.launch(channel=canal) if canal else p.chromium.launch()
        except Exception:
            continue
    print("No encontré Chrome ni Chromium. Instalá uno con: python3 -m playwright install chromium")
    sys.exit(3)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    doc = Path(sys.argv[1]).resolve()
    if not doc.is_file():
        print(f"No existe {doc}")
        sys.exit(2)
    out = doc.with_name(doc.stem + "-revision")
    out.mkdir(exist_ok=True)
    for viejo in out.glob("pdf-*.png"):
        viejo.unlink()
    url = doc.as_uri()
    problemas, errores = [], []

    with sync_playwright() as p:
        b = abrir_navegador(p)
        for w, h in ANCHOS:
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.on("pageerror", lambda e: errores.append(f"error de JS: {e}"))
            pg.on("requestfailed", lambda r: errores.append(f"no cargó: {r.url[:80]}") if "fonts.g" not in r.url else None)
            pg.goto(url, wait_until="load")
            pg.wait_for_timeout(400)
            pg.add_style_tag(content=SIN_ANIMACION)
            ancho = pg.evaluate("document.documentElement.scrollWidth")
            fondo = pg.evaluate("document.querySelector('#inicio') ? document.querySelector('#inicio').getBoundingClientRect().bottom : 0")
            cortados = pg.evaluate(CORTADOS)
            linea = f"{w}x{h}: "
            linea += "sin desborde" if ancho <= w else f"DESBORDA ({ancho} px)"
            linea += " · inicio entra" if fondo <= h else f" · el inicio NO entra ({fondo:.0f} px de {h})"
            if cortados:
                linea += f" · texto cortado: {cortados[:3]}"
            print(linea)
            if ancho > w or fondo > h or cortados:
                problemas.append(linea)
            if w in (390, 1440):
                pg.screenshot(path=str(out / f"completo-{w}.png"), full_page=True, animations="disabled", timeout=90000)
                pg.screenshot(path=str(out / f"inicio-{w}.png"), animations="disabled", timeout=90000)
            pg.close()
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(url, wait_until="load")
        pg.emulate_media(media="print")
        pg.pdf(path=str(out / f"{doc.stem}.pdf"), format="A4", print_background=True)
        b.close()

    try:
        import fitz  # PyMuPDF, opcional: renderiza cada hoja del PDF para mirarla
        pdf = fitz.open(str(out / f"{doc.stem}.pdf"))
        for i, hoja in enumerate(pdf):
            hoja.get_pixmap(dpi=60).save(str(out / f"pdf-{i + 1:02d}.png"))
        print(f"PDF: {len(pdf)} hojas, renderizadas en pdf-NN.png")
    except ImportError:
        print("PDF generado. Para ver cada hoja como imagen, instalá PyMuPDF (pip install pymupdf).")

    for e in sorted(set(errores)):
        print(f"  ✗ {e}")
    print(f"Capturas y PDF en {out}")
    if problemas or errores:
        print("Hay problemas: revisalos antes de entregar.")
        sys.exit(1)
    print("Sin problemas automáticos. Mirá las capturas igual.")


if __name__ == "__main__":
    main()
