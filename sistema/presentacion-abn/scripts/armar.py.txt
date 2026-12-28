#!/usr/bin/env python3
"""Arma una presentación ABN de un solo archivo a partir del contenido que escribió Claude.

    python3 armar.py deck.contenido.html            -> deck.html
    python3 armar.py deck.contenido.html -o x.html  -> x.html

El contenido son unas etiquetas <meta> (marca, título y descripción) y las slides, cada una en un
<section class="slide">. Este script agrega el resto: el logo y el número de cada slide, los colores de la
marca, el favicon, el visor (flechas, pantalla completa, #n en la dirección), el CSS y el JS del sistema,
los gráficos, los mapas y las fotos dentro del archivo. Después revisa el resultado y frena si encuentra
algo que no puede salir.

Solo usa la biblioteca estándar de Python 3.8 o más nueva.
"""
import argparse
import base64
import html
import json
import math
import mimetypes
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent.parent
SISTEMA = AQUI / "sistema"
esc = html.escape

META_RE = re.compile(r'<meta\s+name=(["\'])([\w-]+)\1\s+content=(["\'])(.*?)\3\s*/?>\s*', re.I | re.S)
SLIDE_RE = re.compile(r"<section\b([^>]*)>(.*?)</section>", re.I | re.S)
JSON_RE = r'\s*<script\s+type=["\']application/json["\']\s*>(.*?)</script>\s*'
GRAFICO_RE = re.compile(r'<figure\b([^>]*\bclass=(["\'])[^"\']*\bgrafico\b[^"\']*\2[^>]*)>' + JSON_RE + r'</figure>', re.I | re.S)
MAPA_RE = re.compile(r'<figure\b([^>]*\bclass=(["\'])[^"\']*\bmapa\b[^"\']*\2[^>]*)>' + JSON_RE + r'((?:\s*<template\b.*?</template>)*)\s*</figure>', re.I | re.S)
FOTO_RE = re.compile(r'(<[a-z]+\b[^>]*?)\sdata-foto=(["\'])(.*?)\2([^>]*>)', re.I | re.S)
IMG_SRC_RE = re.compile(r'(<img\b[^>]*?\bsrc=)(["\'])(.*?)\2', re.I | re.S)
REVEAL_RE = re.compile(r'<[a-z][a-z0-9]*\b[^>]*\sdata-r(?=[\s>/=])[^>]*>', re.I)

def attr(nombre, texto):
    m = re.search(r'\b' + nombre + r'=(["\'])(.*?)\1', texto, re.I | re.S)
    return m.group(2) if m else None


GLOBO = ('<div class="globo" aria-hidden="true"><div class="g3">' + "".join(f'<i style="--i:{i}"></i>' for i in range(12)) +
         '<b style="--w:100%;--z:0px"></b><b style="--w:86.6%;--z:calc(var(--gs) * .25)"></b>'
         '<b style="--w:86.6%;--z:calc(var(--gs) * -.25)"></b></div></div>')

# Cosas que nunca pueden salir en una presentación.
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
PROHIBIDO = [(r"<script\b", "un <script> que no es de un gráfico ni de un mapa"), (r"<style\b", "un <style>: los estilos van en el sistema"),
             (r"<iframe\b|<object\b|<embed\b", "un iframe, object o embed"), (r"<link\b", "un <link>"),
             (r"\son[a-z]+\s*=", "un atributo on...= con código"), (r"javascript:", "un link javascript:"),
             (r"<section\b", "una <section> adentro de otra slide")]
PLACEHOLDERS = [r"\[TBD\]", r"\bTODO\b", r"(?i)a completar", r"(?i)lorem ipsum", r"\bXXX\b", r"(?i)nombre apellido",
                r"(?i)datos de ejemplo", r"\{\{|\}\}"]


def fallar(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(2)


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    if path.suffix.lower() == ".svg":
        mime = "image/svg+xml"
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


def ancho_logo(path: Path, alto=22) -> int:
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', path.read_text()).group(1).split()]
    return round(alto * vb[2] / vb[3])


# ---------- números: 12,5k · 2,4M · 8,6% ----------
def num(x, formato="k"):
    if formato == "%":
        return f"{x:.1f}".replace(".", ",").replace(",0", "") + "%"
    if formato == "n":
        return f"{x:,.0f}".replace(",", ".")
    a = abs(x)
    if a >= 1e6:
        t = f"{a / 1e6:.2f}".rstrip("0").rstrip(".").replace(".", ",") + "M"
    elif a >= 1000:
        t = f"{a / 1000:.1f}".replace(".", ",").replace(",0", "") + "k"
    else:
        t = f"{a:g}".replace(".", ",")
    return ("−" if x < 0 else "") + t


def paso(ymax):
    crudo = ymax / 5
    mag = 10 ** math.floor(math.log10(crudo)) if crudo > 0 else 1
    return next(p * mag for p in (1, 2, 2.5, 5, 10) if p * mag >= crudo)


def f1(x):
    return f"{x:.1f}"


ESTILOS = {1: ["fuerte"], 2: ["suave", "fuerte"], 3: ["gris", "suave", "fuerte"]}


def estilos(series):
    base = ESTILOS.get(len(series), ["gris"] * (len(series) - 2) + ["suave", "fuerte"])
    return [s.get("estilo") or base[i] for i, s in enumerate(series)]


def cabecera(d, series, est):
    ley = "".join(f'<span><i class="{e}"></i>{esc(s["nombre"])}</span>' for s, e in zip(series, est) if s.get("nombre") and len(series) > 1)
    if d.get("linea"):
        ley += f'<span><i class="linea"></i>{esc(d["linea"].get("leyenda", "Referencia"))}</span>'
    if not ley and not d.get("rotulo"):
        return ""
    return (f'<div class="grafico-cab"><span class="rotulo">{esc(d.get("rotulo", ""))}</span>'
            + (f'<div class="leyenda">{ley}</div>' if ley else "") + "</div>")


def columnas(d):
    et, series, fmt = d["etiquetas"], d["series"], d.get("formato", "k")
    n = len(et)
    for s in series:
        if len(s["valores"]) != n:
            fallar(f'el gráfico de columnas tiene {n} etiquetas y la serie "{s.get("nombre", "")}" tiene {len(s["valores"])} valores')
    est = estilos(series)
    tot = [sum(s["valores"][i] for s in series) for i in range(n)]
    pocas, linea, sub = n <= 6, d.get("linea"), d.get("sub")
    W = 1384
    ML, MR, MT = 80, 190 if linea else 20, 46 if pocas else 30
    MB = 48 + (30 if sub else 0) + (8 if pocas else 0)
    H = d.get("alto", 430 if pocas else 300)
    ymax = max(tot + [linea["valor"] if linea else 0]) * 1.14 or 1
    Y = lambda v: MT + (1 - v / ymax) * (H - MT - MB)
    s = ""
    p, v = paso(ymax), 0
    while v <= ymax:
        s += f'<text class="ax" x="{ML - 14}" y="{f1(Y(v) + 5)}" text-anchor="end">{num(v, fmt) if v else "0"}</text>'
        if v:
            s += f'<line class="grid" x1="{ML}" x2="{W - MR}" y1="{f1(Y(v))}" y2="{f1(Y(v))}"/>'
        v += p
    s += f'<line class="base" x1="{ML}" x2="{W - MR}" y1="{f1(Y(0))}" y2="{f1(Y(0))}"/>'
    slot = (W - ML - MR) / n
    bw = min(170, slot * .56)
    g = " grande" if pocas else ""
    for i in range(n):
        x = ML + (i + .5) * slot
        s += f'<g style="--i:{i}">'
        acc, ult = 0, max((j for j, se in enumerate(series) if se["valores"][i] > 0), default=-1)
        for j, se in enumerate(series):
            val = se["valores"][i]
            if val <= 0:
                continue
            arriba, abajo = Y(acc + val), Y(acc)
            alto = max(0, abajo - arriba - (2 if acc > 0 else 0))
            rx = ' rx="4"' if j == ult else ""
            s += f'<rect class="{est[j]}" x="{f1(x - bw / 2)}" y="{f1(arriba)}" width="{f1(bw)}" height="{f1(alto)}"{rx}/>'
            acc += val
        s += f'<text class="t val{g}" x="{f1(x)}" y="{f1(Y(tot[i]) - 14)}" text-anchor="middle">{esc(num(tot[i], fmt))}</text>'
        s += f'<text class="nom{g}" x="{f1(x)}" y="{f1(Y(0) + 30)}" text-anchor="middle">{esc(str(et[i]))}</text>'
        if sub:
            s += f'<text class="sub" x="{f1(x)}" y="{f1(Y(0) + 58)}" text-anchor="middle">{esc(str(sub[i]))}</text>'
        s += "</g>"
    if linea:
        yl = Y(linea["valor"])
        s += (f'<line class="linea" x1="{ML}" x2="{W - MR + 12}" y1="{f1(yl)}" y2="{f1(yl)}"/>'
              f'<text class="linea-t" x="{W - MR + 22}" y="{f1(yl + 5)}">{esc(linea.get("texto", ""))}</text>')
    alt = esc(d.get("alt") or d.get("rotulo") or "Gráfico de columnas")
    return cabecera(d, series, est) + f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">{s}</svg>'


def barras(d):
    series, filas, fmt = d.get("series") or [{"nombre": ""}], d["filas"], d.get("formato", "k")
    est = estilos(series)
    tot = [sum(f["valores"]) for f in filas]
    mx = d.get("max") or max(tot) or 1
    s = ""
    for f, t in zip(filas, tot):
        if len(f["valores"]) != len(series):
            fallar(f'la fila "{f["nombre"]}" tiene {len(f["valores"])} valores y el gráfico tiene {len(series)} series')
        seg = "".join(f'<i class="{e}" style="--w:{v / mx * 100:.2f}%"></i>' for v, e in zip(f["valores"], est) if v > 0)
        extra = f'<small>{esc(str(f["extra"]))}</small>' if f.get("extra") is not None else ""
        s += (f'<div class="fila{" destacada" if f.get("destacada") else ""}"><span class="fila-n">{esc(f["nombre"])}</span>'
              f'<span class="fila-b">{seg}</span><span class="fila-v"><b>{esc(num(t, fmt))}</b>{extra}</span></div>')
    return cabecera(d, series, est) + f'<div class="barras">{s}</div>'


def grafico(m):
    attrs, crudo = m.group(1), m.group(3)
    try:
        d = json.loads(crudo)
    except json.JSONDecodeError as e:
        fallar(f"el JSON de un gráfico no es válido: {e}")
    tipo = attr("data-tipo", attrs) or "columnas"
    if tipo not in ("columnas", "barras"):
        fallar(f'data-tipo="{tipo}": los gráficos son "columnas" o "barras"')
    return f"<figure{attrs}>{columnas(d) if tipo == 'columnas' else barras(d)}</figure>"


# ---------- mapas ----------
MAPAS = None


def mapa(m, slide_html, extras):
    global MAPAS
    if MAPAS is None:
        MAPAS = json.loads((SISTEMA / "mapas.json").read_text(encoding="utf-8"))
    attrs, crudo, templates = m.group(1), m.group(3), m.group(4) or ""
    cual = attr("data-mapa", attrs) or "mundo"
    if cual not in ("mundo", "america"):
        fallar(f'data-mapa="{cual}": los mapas son "mundo" o "america"')
    try:
        d = json.loads(crudo)
    except json.JSONDecodeError as e:
        fallar(f"el JSON de un mapa no es válido: {e}")
    M = MAPAS[cual]
    formas = {f["iso"]: f for f in M["formas"]}
    valores = d.get("valores", {})
    for iso in valores:
        if iso not in formas:
            fallar(f'el mapa "{cual}" no tiene el país "{iso}". Usá el código ISO de dos letras (AR, MX, ES…).')
    activo = d.get("activo")
    if activo and activo not in valores:
        fallar(f'el país activo "{activo}" no está en los valores del mapa')
    unidad = d.get("unidad", "")
    u1, u2 = (unidad.split(",") + [unidad])[:2] if unidad else ("", "")
    rangos = d.get("rangos", [3, 8, 14])

    def nivel(v):
        return 1 + next((i for i, r in enumerate(rangos) if v <= r), len(rangos))

    s = ""
    for f in M["formas"]:
        v = valores.get(f["iso"])
        if v is None:
            s += f'<path class="pa" d="{f["d"]}"/>'
            continue
        txt = f'{f["nombre"]}' + (f', {num(v, "n")} {u1 if v == 1 else u2}' if unidad else "")
        s += (f'<path class="pa n{min(nivel(v), 4)}{" on" if f["iso"] == activo else ""}" data-p="{f["iso"]}" data-n="{esc(f["nombre"])}" '
              f'data-v="{num(v, "n")}" data-cx="{f["cx"]}" data-cy="{f["cy"]}" d="{f["d"]}"><title>{esc(txt)}</title></path>')
    if activo:
        a, r = formas[activo], (7, 3) if cual == "mundo" else (11, 4.5)
        s += f'<g class="pin" style="--x:{a["cx"]}px;--y:{a["cy"]}px"><circle r="{r[0]}"/><circle r="{r[1]}"/></g>'
    alt = esc(d.get("alt") or f"Mapa {'del mundo' if cual == 'mundo' else 'de América'}")
    clase_attrs = re.sub(r'\bclass=(["\'])(.*?)\1', lambda c: f'class="{c.group(2)} {cual}"', attrs, count=1)
    fig = (f'<figure{clase_attrs} data-unidad="{esc(unidad)}"><svg viewBox="0 0 {M["w"]} {M["h"]}" role="img" aria-label="{alt}">{s}</svg>'
           f'{templates}</figure>')

    # lo que acompaña al mapa en la misma slide: panel, botones y leyenda
    plantillas = {p: t for _, p, t in re.findall(r'<template\s+data-pais=(["\'])(\w\w)\1\s*>(.*?)</template>', templates, re.S)}
    for iso in plantillas:
        if iso not in valores:
            fallar(f'hay un <template data-pais="{iso}"> para un país que no está en los valores del mapa')
    extras["panel"] = '<p class="mapa-pais"></p><p class="mapa-valor"></p><div class="mapa-detalle"></div>'
    if activo:
        fa = formas[activo]
        v = valores[activo]
        extras["panel"] = (f'<p class="mapa-pais">{esc(fa["nombre"])}</p>'
                           + (f'<p class="mapa-valor"><b>{num(v, "n")}</b> {esc(u1 if v == 1 else u2)}</p>' if unidad else '<p class="mapa-valor"></p>')
                           + f'<div class="mapa-detalle">{plantillas.get(activo, "")}</div>')
    orden = sorted(valores.items(), key=lambda kv: (-kv[1], formas[kv[0]]["nombre"]))
    extras["chips"] = "".join(f'<button type="button" data-p="{iso}" aria-pressed="{"true" if iso == activo else "false"}">'
                              f'{esc(formas[iso]["nombre"])}<span>{num(v, "n")}</span></button>' for iso, v in orden)
    ley = [f'<span><i class="n0"></i>Sin {esc(u2 or "datos")}</span>']
    ant = 0
    for i, r in enumerate(rangos[:3]):
        desde, hasta = ant + 1, r
        ley.append(f'<span><i class="n{i + 1}"></i>{desde if desde == hasta else f"{desde} a {hasta}"}</span>')
        ant = r
    ley.append(f'<span><i class="n{min(len(rangos), 3) + 1}"></i>{ant + 1} o más</span>')
    extras["leyenda"] = "".join(ley)
    return fig


def llenar(slide_html, clase, contenido):
    """Pone contenido adentro de un <div class="clase"></div> vacío de la slide."""
    return re.sub(r'(<div\b[^>]*\bclass=(["\'])[^"\']*\b' + clase + r'\b[^"\']*\2[^>]*>)\s*(</div>)',
                  lambda m: m.group(1) + contenido + m.group(3), slide_html, count=1)


# ---------- fotos e imágenes ----------
def foto(m, base: Path):
    antes, valor, despues = m.group(1), m.group(3).strip(), m.group(4)
    if "/" in valor or "." in valor:
        p = (base / valor).resolve()
    else:
        p = SISTEMA / "personas" / f"{valor}.svg"
    if not p.is_file():
        disponibles = ", ".join(sorted(x.stem for x in (SISTEMA / "personas").glob("*.svg")))
        fallar(f'no encuentro la foto "{valor}". Usá una ruta a un .jpg o .png, relativa al contenido, o una silueta de ejemplo: {disponibles}')
    estilo = f"background-image:url({data_uri(p)})"
    if re.search(r'\bstyle=', antes + despues):
        tag = re.sub(r'\bstyle=(["\'])(.*?)\1', lambda s: f'style="{estilo};{s.group(2)}"', antes + despues, count=1)
    else:
        tag = antes + f' style="{estilo}"' + despues
    if "aria-" not in tag:
        tag = re.sub(r"\s*/?>$", ' aria-hidden="true">', tag)
    return tag


def imagen(m, base: Path):
    src = m.group(3)
    if src.startswith("data:"):
        return m.group(0)
    if re.match(r"(?i)https?:|//", src):
        fallar(f"la imagen {src} viene de internet. Bajala al lado del contenido y usá la ruta local.")
    p = (base / src).resolve()
    if not p.is_file():
        fallar(f"no encuentro la imagen {src}")
    return f"{m.group(1)}{m.group(2)}{data_uri(p)}{m.group(2)}"


def revelar(slide_html):
    """Numera los data-r de la slide en orden, para que entren uno detrás de otro."""
    n = [0]

    def uno(m):
        tag = m.group(0)
        if "--d:" in tag:
            return tag
        d = min(n[0], 12)
        n[0] += 1
        if re.search(r'\bstyle=(["\'])', tag):
            return re.sub(r'\bstyle=(["\'])(.*?)\1', lambda s: f'style="--d:{d};{s.group(2)}"', tag, count=1)
        return tag[:-1].rstrip("/").rstrip() + f' style="--d:{d}">'
    return REVEAL_RE.sub(uno, slide_html)


def texto_plano(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def main():
    ap = argparse.ArgumentParser(description="Arma una presentación ABN de un solo archivo.")
    ap.add_argument("contenido")
    ap.add_argument("-o", "--salida")
    ap.add_argument("--ejemplo", action="store_true", help="no avisa por textos de ejemplo (para el catálogo)")
    a = ap.parse_args()

    origen = Path(a.contenido).resolve()
    if not origen.is_file():
        fallar(f"no existe {a.contenido}")
    texto = origen.read_text(encoding="utf-8")
    salida = Path(a.salida).resolve() if a.salida else origen.with_name(origen.name.replace(".contenido", "") if ".contenido" in origen.name else origen.stem + "-armada.html")
    if salida == origen:
        fallar("la salida pisaría el contenido: usá -o con otro nombre")

    metas = {m.group(2).lower(): html.unescape(m.group(4)) for m in META_RE.finditer(texto)}
    texto = META_RE.sub("", texto)
    marcas = json.loads((SISTEMA / "marcas.json").read_text(encoding="utf-8"))
    clave = metas.get("marca", "")
    if clave not in marcas:
        fallar(f'falta <meta name="marca"> o no es válida. Opciones: {", ".join(marcas)}')
    marca = marcas[clave]
    titulo = metas.get("titulo") or fallar('falta <meta name="titulo" content="...">')
    descripcion = metas.get("descripcion", "")

    for patron, que in CREDENCIALES:
        if re.search(patron, texto):
            fallar(f"el contenido tiene {que}. Sacalo antes de armar.")

    avisos, slides = [], []
    base = origen.parent
    for i, m in enumerate(SLIDE_RE.finditer(texto)):
        attrs, cuerpo = m.group(1), m.group(2)
        clases = attr("class", attrs) or ""
        if "slide" not in clases.split():
            fallar(f"la sección {i + 1} no tiene class=\"slide\"")
        nombre = attr("data-nombre", attrs)
        if not nombre:
            h = re.search(r"<h[12]\b[^>]*>(.*?)</h[12]>", cuerpo, re.S)
            nombre = texto_plano(h.group(1))[:60] if h else f"Slide {i + 1}"
        cuerpo = cuerpo.replace('<div class="globo"></div>', GLOBO)
        cuerpo = GRAFICO_RE.sub(grafico, cuerpo)
        extras = {}
        cuerpo = MAPA_RE.sub(lambda mm: mapa(mm, cuerpo, extras), cuerpo)
        if extras:
            cuerpo = llenar(cuerpo, "mapa-panel", extras["panel"]).replace('class="mapa-panel"', 'class="mapa-panel" aria-live="polite"', 1)
            cuerpo = llenar(cuerpo, "mapa-chips", extras["chips"])
            cuerpo = llenar(cuerpo, "mapa-leyenda", extras["leyenda"])
        cuerpo = FOTO_RE.sub(lambda mm: foto(mm, base), cuerpo)
        cuerpo = IMG_SRC_RE.sub(lambda mm: imagen(mm, base), cuerpo)
        cuerpo = revelar(cuerpo)
        limpio = re.sub(r'data:[^"\')]+', "", cuerpo)
        etiquetas = " ".join(re.findall(r"<[a-zA-Z][^>]*>", limpio))
        for patron, que in PROHIBIDO:
            if re.search(patron, etiquetas if "on[a-z]" in patron or "javascript" in patron else limpio, re.I):
                fallar(f'la slide {i + 1} ({nombre}) tiene {que}')
        h2 = re.search(r"<h2\b[^>]*>(.*?)</h2>", cuerpo, re.S)
        if h2 and len(texto_plano(h2.group(1))) > 75:
            avisos.append(f"slide {i + 1} ({nombre}): el titular tiene {len(texto_plano(h2.group(1)))} caracteres; más de 75 suele ocupar tres líneas")
        if not a.ejemplo:
            for p in PLACEHOLDERS:
                if re.search(p, texto_plano(cuerpo)):
                    avisos.append(f"slide {i + 1} ({nombre}): quedó un texto de ejemplo o pendiente ({p})")
        slides.append((clases, nombre, cuerpo))
    if not slides:
        fallar('no encontré slides: cada una va en <section class="slide">…</section>')
    resto = SLIDE_RE.sub("", texto).strip()
    if re.sub(r"<!--.*?-->", "", resto, flags=re.S).strip():
        fallar(f"hay contenido fuera de las slides: «{texto_plano(resto)[:80]}»")
    if re.search(r"(?i)confidencial", texto_plano(texto)):
        avisos.append('dice "confidencial": en ABN no se usa esa palabra en lo que se comparte')

    logo_claro, logo_oscuro = SISTEMA / marca["logo_claro"], SISTEMA / marca["logo_bloque"]
    tokens = "".join(f"{k}:{v};" for k, v in marca.get("tokens", {}).items())
    css = (SISTEMA / "presentacion.css").read_text(encoding="utf-8")
    alto = 28 if marca.get("logo_clase") == "hk" else 22  # el logo de Hike es más cuadrado: va más alto, como en los documentos
    css += (f':root{{{tokens}--logo:url("{data_uri(logo_claro)}");--logo-oscura:url("{data_uri(logo_oscuro)}")}}'
            f'.pie .logo{{height:{alto}px;width:{ancho_logo(logo_claro, alto)}px}}.oscura .pie .logo{{width:{ancho_logo(logo_oscuro, alto)}px}}')
    js = (SISTEMA / "presentacion.js").read_text(encoding="utf-8")
    n = len(slides)
    cuerpo = "\n".join(
        f'<section class="{esc(c)}" aria-roledescription="slide" aria-label="{i + 1} de {n}: {esc(nom)}">\n{s.strip()}\n'
        f'<footer class="pie"><span class="logo" role="img" aria-label="{esc(marca["nombre"])}"></span><span>{i + 1:02d}</span></footer>\n</section>'
        for i, (c, nom, s) in enumerate(slides))
    icono = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
    pagina = f"""<!doctype html>
<html lang="es"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(titulo)}</title>
{f'<meta name="description" content="{esc(descripcion)}">' if descripcion else ''}
<link rel="icon" href="{favicon(marca)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300..600&family=Inter+Tight:wght@300..600&display=swap">
<style>{css}</style>
</head><body>
<main class="deck" aria-label="{esc(titulo)}">
{cuerpo}
</main>
<nav class="ctl" id="ctl" aria-label="Slides">
  <button type="button" id="ant" aria-label="Slide anterior">{icono("M15 5l-7 7 7 7")}</button>
  <span class="cont" id="cont" aria-live="polite">1 / {n}</span>
  <button type="button" id="sig" aria-label="Slide siguiente">{icono("M9 5l7 7-7 7")}</button>
  <button type="button" id="full" aria-label="Pantalla completa">{icono("M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5")}</button>
</nav>
<span class="progreso" aria-hidden="true"></span>
<script>{js}</script>
</body></html>
"""
    for patron, que in CREDENCIALES:
        if re.search(patron, pagina):
            fallar(f"el resultado tiene {que}. Sacalo antes de armar.")
    salida.write_text(pagina, encoding="utf-8")
    print(f"ok {salida.name} | {n} slides | {marca['nombre']} | {len(pagina) / 1024:.0f} KB")
    for x in avisos:
        print(f"  · {x}")


if __name__ == "__main__":
    main()
