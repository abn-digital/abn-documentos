#!/usr/bin/env python3
"""Arma un zip por skill en dist/, para subirlas a mano a claude.ai.

    python3 scripts/empaquetar.py

Cada zip lleva la carpeta de la skill como raíz (dist/documento-abn.zip -> documento-abn/SKILL.md).
Son reproducibles (fechas y permisos fijos), así la revisión del repo puede chequear que estén al día.
"""
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "plugins" / "abn" / "skills"
DIST = RAIZ / "dist"
IGNORAR = {"__pycache__", ".DS_Store"}


def empaquetar(skill: Path):
    salida = DIST / f"{skill.name}.zip"
    archivos = sorted(p for p in skill.rglob("*") if p.is_file() and not (set(p.parts) & IGNORAR))
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in archivos:
            info = zipfile.ZipInfo(str(Path(skill.name) / p.relative_to(skill)), date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes(), compresslevel=9)
    print(f"{salida.relative_to(RAIZ)}: {len(archivos)} archivos, {salida.stat().st_size / 1024:.0f} KB")


def main():
    DIST.mkdir(exist_ok=True)
    for skill in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()):
        empaquetar(skill)


if __name__ == "__main__":
    main()
