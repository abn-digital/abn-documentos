#!/usr/bin/env python3
"""Revisión de una presentación ABN ya armada, con Google Chrome o Chromium sin pantalla.

    python3 revisar.py deck.html

1. Abre la presentación con #revisar y lista lo que pisa el pie, se sale por la derecha o queda cortado.
2. Saca una captura de 1600×900 por slide en la carpeta "[nombre]-revision", al lado del HTML, y una hoja
   con todas juntas si está instalado Pillow (pip install pillow).
3. Imprime el PDF, una slide por página, al lado del HTML: deck.pdf.

Sale con código 1 si encontró problemas. Mirá las capturas igual: la revisión automática no ve todo.
Solo usa la biblioteca estándar de Python 3.8 o más nueva, más Chrome.
"""
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CHROMES = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
           "/Applications/Chromium.app/Contents/MacOS/Chromium",
           "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
           r"C:\Program Files\Google\Chrome\Application\chrome.exe",
           r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]


def chrome():
    for c in CHROMES:
        if Path(c).is_file() or shutil.which(c):
            return c if Path(c).is_file() else shutil.which(c)
    print("No encontré Google Chrome ni Chromium. Instalá Chrome y volvé a correr la revisión.")
    sys.exit(3)


def correr(bin_, args, timeout=90):
    with tempfile.TemporaryDirectory() as perfil:
        return subprocess.run([bin_, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                               f"--user-data-dir={perfil}", "--force-prefers-reduced-motion", "--window-size=1600,900"] + args,
                              capture_output=True, text=True, timeout=timeout)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    deck = Path(sys.argv[1]).resolve()
    if not deck.is_file():
        print(f"No existe {deck}")
        sys.exit(2)
    bin_ = chrome()
    url = deck.as_uri()
    n = len(re.findall(r'<section class="[^"]*\bslide\b', deck.read_text(encoding="utf-8")))

    # 1. desbordes
    r = correr(bin_, ["--virtual-time-budget=10000", "--dump-dom", url + "#revisar"])
    m = re.search(r'data-revision="([^"]*)"', r.stdout)
    if not m:
        print("La revisión no devolvió resultado: ¿la presentación se armó con armar.py?")
        sys.exit(2)
    problemas = json.loads(html.unescape(m.group(1)))

    # 2. capturas, de a seis por vez
    carpeta = deck.with_name(deck.stem + "-revision")
    carpeta.mkdir(exist_ok=True)
    capturas = []
    pendientes = list(range(1, n + 1))
    while pendientes:
        tanda, pendientes = pendientes[:6], pendientes[6:]
        procesos = []
        for i in tanda:
            png = carpeta / f"slide-{i:02d}.png"
            perfil = tempfile.mkdtemp()
            procesos.append((png, perfil, subprocess.Popen(
                [bin_, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={perfil}",
                 "--force-prefers-reduced-motion", "--window-size=1600,900", "--virtual-time-budget=6000",
                 f"--screenshot={png}", f"{url}#{i}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)))
        for png, perfil, p in procesos:
            p.wait(timeout=120)
            shutil.rmtree(perfil, ignore_errors=True)
            if png.is_file():
                capturas.append(png)
    try:
        from PIL import Image, ImageDraw
        W, H, cols = 640, 360, 3
        filas = (len(capturas) + cols - 1) // cols
        hoja = Image.new("RGB", (cols * W + (cols + 1) * 12, filas * H + (filas + 1) * 12), "#8A8F99")
        for j, png in enumerate(sorted(capturas)):
            x, y = 12 + (j % cols) * (W + 12), 12 + (j // cols) * (H + 12)
            hoja.paste(Image.open(png).convert("RGB").resize((W, H)), (x, y))
            ImageDraw.Draw(hoja).text((x + 8, y + 6), str(j + 1), fill="#E5484D")
        hoja.save(carpeta / "todas.png")
        hoja_txt = f" y {carpeta.name}/todas.png"
    except ImportError:
        hoja_txt = " (para la hoja con todas juntas: pip install pillow)"

    # 3. PDF
    pdf = deck.with_suffix(".pdf")
    correr(bin_, ["--virtual-time-budget=8000", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", url], timeout=180)
    paginas = len(re.findall(rb"/Type\s*/Page\b", pdf.read_bytes())) if pdf.is_file() else 0

    print(f"{n} slides | {len(capturas)} capturas en {carpeta.name}/{hoja_txt} | PDF {pdf.name}, {paginas} páginas")
    if paginas != n:
        print(f"  · el PDF tiene {paginas} páginas y la presentación {n} slides")
    for p in problemas:
        for x in p["problemas"]:
            print(f"  · slide {p['slide']}: {x}")
    if not problemas and paginas == n:
        print("Sin problemas automáticos. Mirá las capturas.")
    sys.exit(1 if problemas or paginas != n else 0)


if __name__ == "__main__":
    main()
