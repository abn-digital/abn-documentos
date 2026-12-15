#!/usr/bin/env python3
"""Arma los ejemplos con cada una de las cuatro marcas: la guía en ejemplos/[marca].html y el catálogo de
slides en ejemplos/presentacion-[marca].html.

    python3 scripts/armar-ejemplos.py

Si una marca da error o aviso, sale con código 1: así lo usa también la revisión del repo.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "plugins" / "abn" / "skills"
# (skill, contenido de ejemplo, prefijo del archivo, argumentos extra)
EJEMPLOS = [("documento-abn", "ejemplo/guia.contenido.html", "", []),
            ("presentacion-abn", "ejemplo/catalogo.contenido.html", "presentacion-", ["--ejemplo"])]
MARCAS = ["abn-group", "abn-digital", "hike", "abn-studio"]


def main():
    (RAIZ / "ejemplos").mkdir(exist_ok=True)
    mal = False
    for skill, fuente, prefijo, extra in EJEMPLOS:
        texto = (SKILLS / skill / fuente).read_text(encoding="utf-8")
        for marca in MARCAS:
            con_marca = re.sub(r'<meta name="marca" content="[^"]*">', f'<meta name="marca" content="{marca}">', texto, count=1)
            with tempfile.TemporaryDirectory() as tmp:
                entrada = Path(tmp) / f"{prefijo}{marca}.contenido.html"
                entrada.write_text(con_marca, encoding="utf-8")
                salida = RAIZ / "ejemplos" / f"{prefijo}{marca}.html"
                r = subprocess.run([sys.executable, "-I", str(SKILLS / skill / "scripts" / "armar.py"), str(entrada), "-o", str(salida)] + extra,
                                   capture_output=True, text=True)
            print(r.stdout.strip() or r.stderr.strip())
            if r.returncode != 0 or "  · " in r.stdout:
                mal = True
                print(r.stderr.strip())
    sys.exit(1 if mal else 0)


if __name__ == "__main__":
    main()
