#!/usr/bin/env python3
"""Arma la guía de ejemplo con cada una de las cuatro marcas, en ejemplos/[marca].html.

    python3 scripts/armar-ejemplos.py

Si una marca da error o aviso, sale con código 1: así lo usa también la revisión del repo.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "plugins" / "abn" / "skills" / "documento-abn"
FUENTE = SKILL / "ejemplo" / "guia.contenido.html"
MARCAS = ["abn-group", "abn-digital", "hike", "abn-studio"]


def main():
    texto = FUENTE.read_text(encoding="utf-8")
    (RAIZ / "ejemplos").mkdir(exist_ok=True)
    mal = False
    for marca in MARCAS:
        con_marca = re.sub(r'<meta name="marca" content="[^"]*">', f'<meta name="marca" content="{marca}">', texto, count=1)
        with tempfile.TemporaryDirectory() as tmp:
            entrada = Path(tmp) / f"{marca}.contenido.html"
            entrada.write_text(con_marca, encoding="utf-8")
            salida = RAIZ / "ejemplos" / f"{marca}.html"
            r = subprocess.run([sys.executable, "-I", str(SKILL / "scripts" / "armar.py"), str(entrada), "-o", str(salida)],
                               capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip())
        if r.returncode != 0 or "  · " in r.stdout:
            mal = True
            print(r.stderr.strip())
    sys.exit(1 if mal else 0)


if __name__ == "__main__":
    main()
