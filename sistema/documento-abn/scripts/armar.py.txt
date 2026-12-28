#!/usr/bin/env python3
"""Arma un documento ABN de un solo archivo a partir del contenido que escribió Claude.

    python3 armar.py informe.contenido.html            -> informe.html
    python3 armar.py informe.contenido.html -o x.html  -> x.html

El contenido son solo las secciones (<section>...) y unas etiquetas <meta> con la marca, el título,
la descripción y el pie. Este script agrega el resto: la barra con el logo de la marca y el menú,
los colores, el favicon, el pie, el CSS y el JS del sistema, el calendario y las imágenes locales
dentro del archivo. Después revisa el resultado y frena si encuentra algo que no puede salir.

Solo usa la biblioteca estándar de Python 3.8 o más nueva.
"""
import argparse
import base64
import calendar
import datetime as dt
import html
import json
import mimetypes
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
SISTEMA = AQUI / "sistema"

META_RE = re.compile(r'<meta\s+name=(["\'])([\w-]+)\1\s+content=(["\'])(.*?)\3\s*/?>\s*', re.I | re.S)
SECTION_RE = re.compile(r"<section\b([^>]*)>", re.I)
CLASS_RE = re.compile(r'\bclass=(["\'])(.*?)\1', re.I | re.S)
ID_RE = re.compile(r'\bid=(["\'])(.*?)\1', re.I)
MENU_RE = re.compile(r'\bdata-menu=(["\'])(.*?)\1', re.I)
CAL_RE = re.compile(r'<div\s+class=(["\'])cal\1\s*>\s*<script\s+type=(["\'])application/json\2\s*>(.*?)</script>\s*</div>', re.I | re.S)
IMG_SRC_RE = re.compile(r'(<img\b[^>]*?\bsrc=)(["\'])(.*?)\2', re.I | re.S)

GLOBO = """<div class="globe" aria-hidden="true"><div class="g3">
      <i style="--i:0"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5"></i>
      <i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i><i style="--i:10"></i><i style="--i:11"></i>
      <b style="--w:100%;--z:0px"></b><b style="--w:86.6%;--z:calc(var(--gs) * .25)"></b><b style="--w:86.6%;--z:calc(var(--gs) * -.25)"></b>
    </div></div>"""

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto",
         "Septiembre", "Octubre", "Noviembre", "Diciembre"]

# Cosas que nunca pueden salir en un documento.
CREDENCIALES = [
    (r"AKIA[0-9A-Z]{16}", "una access key de AWS"),
    (r"AIza[0-9A-Za-z_\-]{35}", "una API key de Google"),
    (r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_\-]{20,}", "una API key de OpenAI o Anthropic"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}", "un token de GitHub"),
    (r"\bxox[abposr]-[A-Za-z0-9\-]{10,}", "un token de Slack"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "una clave privada"),
    (r"\beyJ[A-Za-z0-9_\-]{20,}\.[A-Za-z0-9_\-]{20,}\.[A-Za-z0-9_\-]{10,}", "un JWT o token de sesión"),
    (r"(?i)\b(password|contraseña|passwd|api[_-]?key|secret)\s*[:=]\s*\S{6,}", "algo con forma de contraseña o clave"),
]
PLACEHOLDERS = [r"\[TBD\]", r"\bTODO\b", r"(?i)a completar", r"(?i)lorem ipsum", r"\bXXX\b",
                r"Cliente Ejemplo", r'class=["\'][^"\']*\bgnote\b', r"\{\{|\}\}"]


def fallar(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(2)


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    if path.suffix.lower() == ".svg":
        mime = "image/svg+xml"
    if path.suffix.lower() == ".webp":
        mime = "image/webp"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def favicon(marca: dict) -> str:
    fav = marca["favicon"]
    if "archivo" in fav:
        return data_uri(SISTEMA / fav["archivo"])
    iso = (SISTEMA / "logos" / "abn-isotipo.svg").read_text()
    vb = re.search(r'viewBox="([^"]+)"', iso).group(1)
    d = re.search(r'<path d="([^"]+)"', iso).group(1)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{fav["isotipo"]}"/>'
           f'<svg x="13" y="12" width="38" height="40" viewBox="{vb}"><path fill="#fff" d="{d}"/></svg></svg>')
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# ---------- Colores de un cliente, si el documento los pide ----------

def _rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(c):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(x))) for x in c)


def _mix(a, b, t):
    """t de a y (1 - t) de b."""
    return [a[i] * t + b[i] * (1 - t) for i in range(3)]


def _lum(c):
    f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = [x / 255 for x in c]
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def _contraste(a, b):
    la, lb = sorted([_lum(a), _lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _oscurecer_hasta(c, fondo, minimo):
    negro = [0, 0, 0]
    t = 1.0
    while _contraste(c, fondo) < minimo and t > 0.05:
        t -= 0.03
        c = _mix(c, negro, t / (t + 0.03))
    return c


def tokens_de_color(hexa: str) -> dict:
    if not re.fullmatch(r"#?[0-9A-Fa-f]{6}|#?[0-9A-Fa-f]{3}", hexa.strip()):
        fallar(f'el color "{hexa}" no es un hexadecimal como #E30613')
    blanco, negro = [255, 255, 255], [0, 0, 0]
    base = _rgb(hexa.strip())
    bloque = _oscurecer_hasta(base, blanco, 4.5)
    texto = _oscurecer_hasta(base, [245, 247, 251], 4.6)
    claro = _mix(base, blanco, 0.75)
    return {
        "--blue": _hex(bloque), "--blue-d": _hex(_mix(bloque, negro, 0.62)), "--blue-l": _hex(claro),
        "--blue-t": _hex(texto), "--hot": _hex(texto),
        "--blue-50": _hex(_mix(base, blanco, 0.07)), "--blue-100": _hex(_mix(base, blanco, 0.16)),
        "--glow-a": "rgba(%d,%d,%d,.72)" % tuple(round(x) for x in _mix(base, blanco, 0.85)),
        "--glow-b": "rgba(%d,%d,%d,.42)" % tuple(round(x) for x in _mix(base, blanco, 0.55)),
    }


# ---------- Calendario ----------

def _fecha(s, campo):
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        fallar(f'calendario: "{s}" en {campo} no es una fecha AAAA-MM-DD')


def calendario(datos: dict) -> str:
    try:
        desde = dt.date.fromisoformat(datos["desde"] + "-01")
        hasta = dt.date.fromisoformat(datos["hasta"] + "-01")
    except (KeyError, ValueError):
        fallar('calendario: "desde" y "hasta" son obligatorios, con formato AAAA-MM')
    rangos = []
    for r in datos.get("rangos", []):
        color = int(r.get("color", 1))
        if color not in (1, 2, 3):
            fallar("calendario: el color de un rango es 1, 2 o 3")
        rangos.append((_fecha(r["desde"], "rangos"), _fecha(r["hasta"], "rangos"), color, r["nombre"]))
    hitos = {_fecha(k, "hitos"): v for k, v in datos.get("hitos", {}).items()}
    feriados = {_fecha(k, "feriados"): v for k, v in datos.get("feriados", {}).items()}
    puntos = datos.get("puntos") or {}
    dias_punto = {_fecha(x, "puntos") for x in puntos.get("dias", [])}

    clave = []
    vistos = set()
    for _, _, color, nombre in rangos:
        if (nombre, color) not in vistos:
            vistos.add((nombre, color))
            clave.append(f'<span><i class="r{color}"></i>{html.escape(nombre)}</span>')
    if hitos:
        clave.append(f'<span><i class="h"></i>{html.escape(datos.get("nombre_hitos", "Hito"))}</span>')
    if feriados:
        clave.append(f'<span><i class="f">12</i>{html.escape(datos.get("nombre_feriados", "Feriado"))}</span>')
    if dias_punto:
        clave.append(f'<span><i class="v"></i>{html.escape(puntos.get("nombre", "Día marcado"))}</span>')

    meses = []
    m = desde
    n = 0
    while m <= hasta:
        celdas = "".join(f'<span class="wd">{w}</span>' for w in "LMMJVSD")
        celdas += '<span class="d e"></span>' * m.weekday()
        for dia in range(1, calendar.monthrange(m.year, m.month)[1] + 1):
            x = dt.date(m.year, m.month, dia)
            cls, tip = ["d"], []
            if x.weekday() >= 5:
                cls.append("we")
            for a, b, color, nombre in rangos:
                if a <= x <= b:
                    cls.append(f"r{color}")
                    tip.append(nombre)
                    break
            if x in feriados:
                cls.append("fer")
                tip.append(feriados[x])
            if x in hitos:
                cls.append("hit")
                tip.append(hitos[x])
            if x in dias_punto:
                cls.append("av")
                tip.append(puntos.get("nombre", "Día marcado"))
            t = f' title="{dia}: {html.escape("; ".join(tip))}"' if tip else ""
            celdas += f'<span class="{" ".join(cls)}"{t}>{dia}</span>'
        evs = sorted([(x, "h", t) for x, t in hitos.items() if (x.year, x.month) == (m.year, m.month)]
                     + [(x, "f", t) for x, t in feriados.items() if (x.year, x.month) == (m.year, m.month)])
        lis = "".join(f'<li class="{k}"><b>{x.day}</b><span>{html.escape(t)}</span></li>' for x, k, t in evs) \
            or '<li class="n"><b></b><span>Sin hitos ni feriados.</span></li>'
        titulo = MESES[m.month - 1] + (f" {m.year}" if desde.year != hasta.year else "")
        meses.append(f'<div class="mon" data-r style="--d:{n % 4}"><h4>{titulo}</h4>'
                     f'<div class="cg">{celdas}</div><ul class="ev">{lis}</ul></div>')
        m = dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
        n += 1
    return f'<div class="calkey" data-r>{"".join(clave)}</div>\n      <div class="cal">{"".join(meses)}</div>'


# ---------- Revisión ----------

def texto_visible(doc: str) -> str:
    s = re.sub(r"<(script|style)\b.*?</\1>", " ", doc, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return html.unescape(s)


def revisar(contenido: str, secciones: list, menu: list) -> tuple:
    errores, avisos = [], []
    texto = texto_visible(contenido)

    for patron, que in CREDENCIALES:
        if re.search(patron, contenido):
            errores.append(f"Hay {que} en el contenido. Sacala: un documento nunca lleva credenciales.")
    for patron in PLACEHOLDERS:
        mm = re.search(patron, contenido)
        if mm:
            errores.append(f'Quedó un placeholder o una nota de la plantilla: "{mm.group(0)}".')
    if re.search(r"<script\b", contenido, re.I):
        errores.append("El contenido trae un <script>. El único JS es el del sistema; el calendario va como JSON dentro de .cal.")
    if re.search(r"<style\b", contenido, re.I):
        errores.append("El contenido trae un <style>. El diseño ya está resuelto: usá los bloques de bloques.md.")
    if re.search(r'url\(\s*["\']?\s*(https?:|//)', contenido, re.I):
        errores.append("Hay un url() externo en un style. El documento tiene que funcionar solo.")
    if re.search(r"<(iframe|object|embed|form)\b", contenido, re.I):
        errores.append("El contenido trae un iframe, object, embed o form. No van en un documento.")
    for mm in re.finditer(r'\bon[a-z]+\s*=\s*(["\'])(.*?)\1', contenido, re.I):
        if mm.group(2).strip() != "printDoc()":
            errores.append(f"Hay un manejador de evento en línea ({mm.group(0)[:40]}). Solo se permite onclick=\"printDoc()\".")
    if re.search(r'(href|src)\s*=\s*(["\'])\s*javascript:', contenido, re.I):
        errores.append("Hay un link javascript:. No va.")
    if re.search(r'style=(["\'])[^"\']*grid-template-columns', contenido, re.I):
        errores.append("Hay grid-template-columns en un style en línea: le gana al PDF. Usá las clases del catálogo.")
    if re.search(r'loading=(["\'])lazy\1', contenido, re.I):
        errores.append('Hay loading="lazy": esas imágenes no salen en el PDF.')
    for mm in re.finditer(r'<(link|source|video|audio)\b[^>]*\b(href|src)=(["\'])https?://', contenido, re.I):
        errores.append(f"Hay un recurso externo ({mm.group(0)[:60]}...). El documento tiene que funcionar solo.")
    if re.search(r'<img\b[^>]*\bsrc=(["\'])https?://', contenido, re.I):
        avisos.append("Hay imágenes con URL externa: no se ven sin internet. Bajalas y referencialas por ruta local.")

    ids = ID_RE.findall(contenido)
    vistos = set()
    for _, i in ids:
        if i in vistos:
            errores.append(f'El id "{i}" está repetido.')
        vistos.add(i)

    if not any("hero" in c for c, _, _ in secciones):
        errores.append('Falta la sección de inicio: <section class="blue hero" id="inicio">.')
    hero = re.search(r'<section\b[^>]*class=(["\'])[^"\']*\bhero\b.*?</section>', contenido, re.S | re.I)
    if hero:
        h1 = re.search(r"<h1\b.*?</h1>", hero.group(0), re.S | re.I)
        if not h1:
            errores.append("El inicio no tiene <h1>. El h1 dice la conclusión o el mensaje principal.")
        elif len(texto_visible(h1.group(0)).split()) > 16:
            avisos.append("El h1 tiene más de 16 palabras. Que diga una sola idea.")
        stats = hero.group(0).count("<div><b>") if "hstats" in hero.group(0) else 3
        if stats != 3:
            avisos.append(f"El .hstats del inicio tiene {stats} números; el diseño es para tres.")

    azules = [s for s in secciones if "blue" in s[0].split()]
    if len(azules) != 3:
        avisos.append(f"Hay {len(azules)} bloques de color. El diseño pide tres: el inicio, uno en el medio y la ficha.")
    fondos = ["blue" if "blue" in c.split() else "soft" if "soft" in c.split() else "blanco" for c, _, _ in secciones]
    for a, b, s in zip(fondos, fondos[1:], secciones[1:]):
        if a == b:
            avisos.append(f'Dos secciones seguidas con fondo {a} (antes de "#{s[1]}"). Alterná blanco, soft y color.')
    if not 3 <= len(menu) <= 7:
        avisos.append(f"El menú tiene {len(menu)} entradas. Que tenga entre tres y siete, con data-menu en las secciones.")
    if re.search(r"(?i)\bconfidencial", texto):
        avisos.append('Dice "confidencial". Un documento que se comparte por link no lo es: usá el chip "Uso interno".')
    if "—" in texto:
        avisos.append("Hay rayas (—). El estilo de la casa usa punto, coma o dos puntos.")
    for mm in re.finditer(r"<table\b", contenido, re.I):
        antes = contenido[max(0, mm.start() - 120):mm.start()]
        if 'class="tw"' not in antes and "hist" not in contenido[mm.start():mm.start() + 40]:
            avisos.append("Hay una tabla fuera de .tw: en el celular no va a scrollear.")
            break
    return errores, avisos


# ---------- Armado ----------

def armar(entrada: Path, salida: Path) -> int:
    marcas = json.loads((SISTEMA / "marcas.json").read_text(encoding="utf-8"))
    fuente = entrada.read_text(encoding="utf-8")

    meta = {}
    for mm in META_RE.finditer(fuente):
        meta[mm.group(2).lower()] = html.unescape(mm.group(4).strip())
    cuerpo = META_RE.sub("", fuente).strip()
    cuerpo = re.sub(r"^<!--.*?-->\s*", "", cuerpo, flags=re.S)

    for campo in ("marca", "titulo", "descripcion", "pie"):
        if not meta.get(campo):
            fallar(f'falta <meta name="{campo}" content="..."> al principio del contenido')
    if meta["marca"] not in marcas:
        fallar(f'la marca "{meta["marca"]}" no existe. Opciones: {", ".join(marcas)}')
    marca = marcas[meta["marca"]]

    # Calendarios
    def cal(mm):
        try:
            return calendario(json.loads(mm.group(3)))
        except json.JSONDecodeError as e:
            fallar(f"el JSON de un calendario no es válido: {e}")

    cuerpo = CAL_RE.sub(cal, cuerpo)

    # Secciones: bloque de color, globo del inicio y menú
    secciones, menu = [], []

    def seccion(mm):
        attrs = mm.group(1)
        cm = CLASS_RE.search(attrs)
        clases = cm.group(2) if cm else ""
        im = ID_RE.search(attrs)
        sid = im.group(2) if im else ""
        mnu = MENU_RE.search(attrs)
        secciones.append((clases, sid, mnu.group(2) if mnu else None))
        if mnu and sid:
            menu.append((sid, mnu.group(2)))
        elif mnu:
            fallar(f'la sección con data-menu="{mnu.group(2)}" no tiene id')
        if "blue" in clases.split() and "data-nav" not in attrs:
            attrs += ' data-nav="blue"'
        tag = f"<section{attrs}>"
        if "hero" in clases.split():
            tag += "\n    " + GLOBO
        return tag

    cuerpo = re.sub(r'\s*<div class="globe".*?</div></div>', "", cuerpo, flags=re.S)
    cuerpo = SECTION_RE.sub(seccion, cuerpo)

    errores, avisos = revisar(cuerpo, secciones, menu)

    # Imágenes locales dentro del archivo, después de revisar el texto
    peso = 0
    faltan = []

    def incrustar(mm):
        nonlocal peso
        src = html.unescape(mm.group(3).strip())
        if re.match(r"(?i)(https?:|data:)", src):
            return mm.group(0)
        p = (entrada.parent / src).resolve()
        if not p.is_file():
            faltan.append(src)
            return mm.group(0)
        peso += p.stat().st_size
        return f"{mm.group(1)}{mm.group(2)}{data_uri(p)}{mm.group(2)}"

    cuerpo = IMG_SRC_RE.sub(incrustar, cuerpo)
    if faltan:
        errores.append("No encuentro estas imágenes (las rutas son relativas al archivo de contenido): " + ", ".join(faltan))
    if peso > 3_000_000:
        avisos.append(f"Las imágenes suman {peso / 1e6:.1f} MB. Pasalas a WebP de hasta 2000 px.")
    if errores:
        print("No armé el documento. Corregí esto en el contenido y volvé a correrlo:", file=sys.stderr)
        for e in errores:
            print(f"  ✗ {e}", file=sys.stderr)
        for a in avisos:
            print(f"  · {a}", file=sys.stderr)
        return 1

    tokens = dict(marca["tokens"])
    if meta.get("color"):
        tokens.update(tokens_de_color(meta["color"]))
    raiz = ":root{" + " ".join(f"{k}:{v};" for k, v in tokens.items()) + "}" if tokens else ""

    esc = lambda s: html.escape(s, quote=True)
    clase_logo = f' {marca["logo_clase"]}' if marca.get("logo_clase") else ""
    logo_bloque = data_uri(SISTEMA / marca["logo_bloque"])
    logo_claro = data_uri(SISTEMA / marca["logo_claro"])
    para = (f'\n      <span class="x">×</span>\n      <span class="cl">{esc(meta["para"])}</span>' if meta.get("para") else "")
    enlaces = "\n      ".join(f'<a href="#{esc(i)}">{esc(t)}</a>' for i, t in menu)
    anios = re.findall(r"\b(20\d\d)\b", meta["pie"])
    anio = anios[-1] if anios else dt.date.today().year
    pie = esc(meta["pie"])
    if not re.search(r"©", meta["pie"]):
        pie = esc(marca["pie"].format(anio=anio)) + " · " + pie

    doc = f"""<!DOCTYPE html>
<html lang="{esc(meta.get("idioma", "es"))}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(meta["titulo"])}</title>
<meta name="description" content="{esc(meta["descripcion"])}" />
<meta name="robots" content="noindex, nofollow" />
<meta name="generator" content="documento-abn" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="{esc(marca["nombre"])}" />
<meta property="og:locale" content="es_AR" />
<meta property="og:title" content="{esc(meta["titulo"])}" />
<meta property="og:description" content="{esc(meta["descripcion"])}" />
<link rel="icon" href="{favicon(marca)}" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300..600&family=Inter+Tight:wght@300..600&display=swap" rel="stylesheet" />
<style>
{(SISTEMA / "base.css").read_text(encoding="utf-8")}
/* Marca: {marca["nombre"]} */
{raiz}
</style>
</head>
<body>

<nav class="top" id="top" aria-label="Secciones">
  <div class="wrap">
    <a class="brand" href="#inicio">
      <img class="on-blue{clase_logo}" src="{logo_bloque}" alt="{esc(marca["nombre"])}" /><img class="on-light{clase_logo}" src="{logo_claro}" alt="{esc(marca["nombre"])}" />{para}
    </a>
    <div class="menu">
      {enlaces}
      <button class="pill" type="button" onclick="printDoc()"><i></i><span><span class="long">Descargar </span>PDF</span></button>
    </div>
  </div>
  <span class="prog" id="prog"></span>
</nav>

<main>

{cuerpo}

  <div class="wrap foot">
    <span>{pie}</span>
    <img class="{clase_logo.strip()}" src="{logo_claro}" alt="{esc(marca["nombre"])}" />
  </div>

</main>

<script>
{(SISTEMA / "base.js").read_text(encoding="utf-8")}
</script>
</body>
</html>
"""
    doc = doc.replace('<img class="" ', "<img ")
    salida.write_text(doc, encoding="utf-8")
    print(f"Listo: {salida}  ({len(doc.encode()) / 1024:.0f} KB, marca {marca['nombre']}, {len(secciones)} secciones)")
    print("Menú: " + " · ".join(t for _, t in menu))
    for a in avisos:
        print(f"  · {a}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Arma un documento ABN de un solo archivo.")
    ap.add_argument("contenido", help="archivo con las <meta> y las secciones, por ejemplo informe.contenido.html")
    ap.add_argument("-o", "--salida", help="archivo de salida (por defecto, el nombre sin .contenido)")
    a = ap.parse_args()
    entrada = Path(a.contenido)
    if not entrada.is_file():
        fallar(f"no existe {entrada}")
    if a.salida:
        salida = Path(a.salida)
    elif entrada.name.endswith(".contenido.html"):
        salida = entrada.with_name(entrada.name[: -len(".contenido.html")] + ".html")
    else:
        salida = entrada.with_name(entrada.stem + "-final.html")
    if salida.resolve() == entrada.resolve():
        fallar("la salida no puede pisar el contenido")
    sys.exit(armar(entrada, salida))


if __name__ == "__main__":
    main()
