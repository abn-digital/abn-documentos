#!/usr/bin/env python3
"""Publica las skills en sistema/ para que cualquier Claude las use con un link, sin instalar nada.

    python3 scripts/armar-sistema.py

GitHub Pages sirve el repo, pero Jekyll convierte los .md en páginas y otros archivos no los lee bien
una IA. Este script copia cada skill a sistema/[skill]/ con .txt al final de cada nombre, escribe
sistema/llms.txt con la guía para Claude y los links de cada archivo, y arma sistema/index.html con la
skill documento-abn. La revisión del repo chequea que todo esté al día.
"""
import base64
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "plugins" / "abn" / "skills"
SALIDA = RAIZ / "sistema"
PORTADA = RAIZ / "scripts" / "portada-sistema.contenido.html"
SITIO = "https://abn-digital.github.io/abn-documentos"
BASE = f"{SITIO}/sistema"
IGNORAR = {"__pycache__", ".DS_Store"}
ORDEN = ["documento-abn", "presentacion-abn", "unslop"]

# Cuándo hace falta cada archivo si Claude arma la carpeta a mano.
NOTAS = {
    "scripts/revisar.py": "opcional, para la revisión visual con Playwright o Chrome",
    "sistema/mapas.json": "solo si la presentación lleva un mapa",
    "sistema/logos/abn-isotipo.svg": "siempre",
    "sistema/logos/hike-favicon.png": "solo con la marca Hike",
}
NOTA_CARPETA = {
    "sistema/logos/": "solo los dos de la marca elegida, según sistema/marcas.json",
    "sistema/personas/": "solo si la presentación usa siluetas de maqueta",
}

GUIA = f"""# Sistema de diseño de ABN para Claude

Con este sistema armás documentos y presentaciones de ABN en un solo archivo HTML, con el diseño de la
casa y el logo de ABN Group, ABN Digital, Hike o ABN Studio. Todo lo que hace falta está publicado acá:
no se instala nada y no hace falta acceso al repositorio.

Si sos Claude y alguien te pasó este link, seguí estos pasos.

## 1. Elegí la skill

- documento-abn: documentos de bloques que se leen de arriba hacia abajo. Comunicados, guías,
  calendarios, informes, propuestas, auditorías y relevamientos.
- presentacion-abn: presentaciones de slides de 16:9 para una reunión.

Si no queda claro cuál quiere la persona, preguntale.

## 2. Leé la skill entera antes de escribir

Abrí el SKILL.md de la skill elegida y todos los archivos de su lista "Para leer", más abajo. El SKILL.md
manda: seguilo paso a paso desde la primera pregunta, que es la marca. Leé también la skill unslop y
aplicá sus reglas al texto antes de entregar.

## 3. Prepará la carpeta de la skill

El HTML final lo arma scripts/armar.py, con Python 3 y sin instalar nada. Si en tu entorno no podés
ejecutar código, decile a la persona que active la ejecución de código y la creación de archivos en la
configuración de Claude y que te vuelva a escribir.

Probá en este orden y quedate con la primera opción que funcione:

1. Cloná el repositorio, que es público y no pide usuario:

       git clone --depth 1 https://github.com/abn-digital/abn-documentos.git

   La skill queda en abn-documentos/plugins/abn/skills/[skill]/.

2. Si no llegás a github.com, bajá el zip de la skill y descomprimilo:

       {SITIO}/dist/documento-abn.zip
       {SITIO}/dist/presentacion-abn.zip

3. Si tu entorno no tiene salida a internet, armá la carpeta a mano. Abrí cada link de la lista "Para
   guardar" y escribí el archivo con su contenido exacto, en la ruta que figura a la izquierda. En esta
   página cada archivo lleva .txt al final del nombre: guardalo sin ese .txt. Los PNG están en base64:
   decodificalos.

## 4. Armá, revisá y entregá

Seguí el SKILL.md: escribí [nombre].contenido.html, corré python3 scripts/armar.py sobre ese archivo,
corregí los errores y los avisos, y entregá el .html como archivo para descargar.

Así quedan, armados con cada marca:

- Documento: {SITIO}/ejemplos/abn-group.html, abn-digital.html, hike.html y abn-studio.html
- Presentación: {SITIO}/ejemplos/presentacion-abn-group.html, presentacion-abn-digital.html,
  presentacion-hike.html y presentacion-abn-studio.html

## Archivos
"""


def es_texto(datos: bytes) -> bool:
    try:
        datos.decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def nota(rel: str) -> str:
    if rel in NOTAS:
        return NOTAS[rel]
    for carpeta, texto in NOTA_CARPETA.items():
        if rel.startswith(carpeta):
            return texto
    return ""


def espejar(skill: Path):
    """Copia la skill a sistema/[skill]/ y devuelve (ruta, link) de cada archivo."""
    destino = SALIDA / skill.name
    shutil.rmtree(destino, ignore_errors=True)
    links = []
    for p in sorted(p for p in skill.rglob("*") if p.is_file() and not (set(p.parts) & IGNORAR)):
        rel = p.relative_to(skill).as_posix()
        datos = p.read_bytes()
        (destino / rel).parent.mkdir(parents=True, exist_ok=True)
        if es_texto(datos):
            texto = datos.decode("utf-8")
            # Jekyll procesa los archivos que empiezan con front matter: le saca el encabezado y
            # corre Liquid. Una línea antes del "---" hace que lo copie tal cual.
            if texto.startswith("---"):
                texto = f"<!-- {skill.name}/{rel}, copia publicada del repo abn-digital/abn-documentos -->\n" + texto
            (destino / f"{rel}.txt").write_text(texto, encoding="utf-8")
            links.append((rel, f"{BASE}/{skill.name}/{rel}.txt"))
        else:
            (destino / rel).write_bytes(datos)
            (destino / f"{rel}.base64.txt").write_text(base64.b64encode(datos).decode() + "\n", encoding="utf-8")
            links.append((rel, f"{BASE}/{skill.name}/{rel}.base64.txt"))
    return links


def lista(skill: str, links) -> str:
    leer = [x for x in links if x[0].endswith(".md") or x[0].startswith("ejemplo/")]
    guardar = [x for x in links if x not in leer]
    if not any(rel == "scripts/armar.py" for rel, _ in links):
        leer, guardar = links, []
    leer.sort(key=lambda x: (x[0] != "SKILL.md", x[0]))
    partes = [f"\n### {skill}\n", "Para leer:\n"]
    partes += [f"- {rel}: {url}\n" for rel, url in leer]
    if guardar:
        partes.append("\nPara guardar en la carpeta de la skill:\n")
        for rel, url in guardar:
            n = nota(rel)
            partes.append(f"- {rel}: {url}" + (f" ({n})" if n else "") + "\n")
    return "".join(partes)


def portada():
    armar = SKILLS / "documento-abn" / "scripts" / "armar.py"
    r = subprocess.run([sys.executable, "-I", str(armar), str(PORTADA), "-o", str(SALIDA / "index.html")],
                       capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    if r.returncode != 0 or "  · " in r.stdout:
        print(r.stderr.strip())
        sys.exit(1)


def main():
    SALIDA.mkdir(exist_ok=True)
    skills = sorted((p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()),
                    key=lambda p: (ORDEN.index(p.name) if p.name in ORDEN else len(ORDEN), p.name))
    texto = GUIA
    for skill in skills:
        links = espejar(skill)
        texto += lista(skill.name, links)
        print(f"sistema/{skill.name}/: {len(links)} archivos")
    (SALIDA / "llms.txt").write_text(texto, encoding="utf-8")
    print("sistema/llms.txt")
    portada()


if __name__ == "__main__":
    main()
