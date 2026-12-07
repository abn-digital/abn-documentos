#!/usr/bin/env python3
"""Arma dist/documento-abn.zip, la skill sola para subirla a mano a claude.ai.

    python3 scripts/empaquetar.py

El zip es reproducible (fechas y permisos fijos), así la revisión del repo puede chequear que esté al día.
"""
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / "plugins" / "abn" / "skills" / "documento-abn"
SALIDA = RAIZ / "dist" / "documento-abn.zip"
IGNORAR = {"__pycache__", ".DS_Store"}


def main():
    SALIDA.parent.mkdir(exist_ok=True)
    archivos = sorted(p for p in SKILL.rglob("*") if p.is_file() and not (set(p.parts) & IGNORAR))
    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in archivos:
            info = zipfile.ZipInfo(str(Path("documento-abn") / p.relative_to(SKILL)), date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes(), compresslevel=9)
    print(f"{SALIDA.relative_to(RAIZ)}: {len(archivos)} archivos, {SALIDA.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
