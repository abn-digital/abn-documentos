# Catálogo de bloques

Cada bloque con su HTML y cuándo usarlo. Copiá el HTML y cambiá el texto; no inventes clases nuevas ni
agregues estilos. `data-r` hace que el bloque aparezca al hacer scroll, y `style="--d:1"`, `--d:2`…
escalona la aparición de elementos hermanos. Es lo único que va en `style`.

## Esqueleto de una sección

```html
<section class="sec" id="resumen" data-menu="Resumen">       <!-- sec · sec soft · sec blue -->
  <div class="wrap">
    <div class="head">
      <p class="lab" data-r><b>01</b> · Resumen</p>
      <h2 data-r style="--d:1"><span class="g">Lo que tenés</span> que saber.</h2>
      <p class="lead" data-r style="--d:2">Una o dos frases con el contexto de la sección.</p>
    </div>
    <!-- bloques -->
    <div class="sub"><h3 data-r><span class="g">Un subtítulo</span> dentro de la sección.</h3></div>
    <!-- más bloques -->
  </div>
</section>
```

- `h2` y `h3` en dos tonos: la parte en `<span class="g">` sale en color; sobre un bloque de color sale
  en blanco translúcido. Son frases con verbo y punto final.
- `.fine` es un párrafo chico para notas y fuentes: `<p class="fine" data-r>...</p>`.
- `.lnk` es un link en el color de la marca: `<a class="lnk" href="#calendario">Calendario</a>`.
- `<code>` para IDs, rutas, comandos y nombres técnicos.

## Inicio (obligatorio)

```html
<section class="blue hero" id="inicio">
  <div class="wrap">
    <p class="lab eyebrow" data-r>ABN Group × Todo el equipo · Comunicado · Vacaciones de invierno</p>
    <h1 data-r style="--d:1"><span class="g">Las vacaciones de invierno</span> se piden hasta el 30 de mayo.</h1>
    <p class="lead" data-r style="--d:2">Hasta 25 palabras con el alcance, para quién es y la fecha.</p>
    <div class="hstats" data-r style="--d:3">
      <div><b>30 may</b><span>Último día para pedirlas</span><em>después, solo con OK de tu jefe</em></div>
      <div><b>2 semanas</b><span>Receso de invierno</span><em>del 12 al 23 de julio</em></div>
      <div><b>1 paso</b><span>Para pedirlas</span><em>el formulario de la intranet</em></div>
    </div>
    <p class="docmeta" data-r style="--d:4"><span>Versión <b>1.0</b></span><span>Actualizado el <b>7 de diciembre de 2026</b></span><span>Autor <b>Nombre Apellido</b></span><span class="chip">Borrador para validar</span><span class="chip">Uso interno</span></p>
  </div>
</section>
```

- La etiqueta dice "Marca × Para quién · Tipo · Tema". Sin "para quién", solo "Marca · Tipo · Tema".
- Los tres números son del documento, cada uno con su aclaración en `em`. Si no hay tres números
  reales, usá fechas, cantidades de pasos o plazos. Nunca un número de relleno.
- Los chips son opcionales: "Borrador para validar" y "Uso interno".
- La esfera de fondo la agrega `armar.py`.

## Resumen y conclusiones

Tres tarjetas, cada una con una conclusión y su porqué:

```html
<div class="inc">
  <div data-r><span class="n">01</span><h4>Una conclusión corta</h4><p>Una o dos frases que la sostienen.</p></div>
  <div data-r style="--d:1"><span class="n">02</span><h4>…</h4><p>…</p></div>
  <div data-r style="--d:2"><span class="n">03</span><h4>…</h4><p>…</p></div>
</div>
```

`class="inc two"` las pone de a dos. Dentro de una tarjeta, `.bl` suma pares de título y texto:

```html
<div data-r><span class="n">D-01</span><h4>Una decisión</h4>
  <div class="bl"><b>Por qué</b><p>…</p><b>Qué descartamos</b><p>…</p></div></div>
```

## Números con fuente

Cuatro datos. Cada uno con su fuente y su fecha. Es el bloque de "números" de un informe.

```html
<div class="quad">
  <div data-r><span class="n">Respuestas a la encuesta</span><b>58 de 70</b><span>Una por persona, anónimas.</span><em class="src">Fuente: formulario de la encuesta, 12 nov 2026</em></div>
  <div data-r style="--d:1">…</div><div data-r style="--d:2">…</div><div data-r style="--d:3">…</div>
</div>
```

## Recuadros

```html
<div class="ref" data-r><p class="t">Qué necesitamos de vos</p><p><b>Lo importante en negrita.</b> El resto en una o dos frases.</p></div>
<div class="ref lim" data-r><p class="t">Lo que no cubre esta versión</p><p>…</p></div>
```

`.ref` para un pedido o una aclaración importante; `.ref.lim`, en ámbar, para límites y advertencias.

## Dos columnas: incluido y afuera, hoy y objetivo

```html
<div class="cols2">
  <div data-r><h4>Incluido</h4><ul><li>…</li><li>…</li></ul></div>
  <div class="no" data-r style="--d:1"><h4>Afuera</h4><ul><li>…</li></ul></div>
</div>
```

La columna con `class="no"` lleva el punto gris. Para herramientas o etiquetas, debajo:

```html
<div class="tools" data-r><span class="k">Herramientas</span><div class="chips"><span class="chip">Slack</span><span class="chip">Google Sheets</span></div></div>
```

## Pasos y próximos pasos

```html
<div class="steps">                      <!-- cuatro columnas; "steps three" para tres -->
  <div class="step now" data-r><span class="n">01</span><h4>Qué pasa</h4><p>Cuándo y cómo.</p><span class="own">Responsable</span></div>
  <div class="step" data-r style="--d:1"><span class="n">02</span><h4>…</h4><p>…</p><span class="own">…</span></div>
</div>
```

`.now` marca el paso actual. En un calendario o un recap, la fecha puede ir en `.n` ("Ene") o en el `h4`.

## Tabla

Siempre dentro de `.tw`, que scrollea en el celular.

```html
<div class="tw" data-r>
  <table class="tbl">
    <thead><tr><th>Fecha</th><th>Qué pasa</th><th>Estado</th></tr></thead>
    <tbody>
      <tr><td class="id">2 mar</td><td class="what">Abre la inscripción</td><td><span class="badge ok">Confirmado</span></td></tr>
    </tbody>
  </table>
</div>
```

`td.id` va en color de la marca y sin cortes; `td.what` resalta la columna principal.

**Etiquetas de estado:** `badge ok` (verde), `badge val` (color de la marca, "en validación"), `badge pau`
(ámbar), `badge out` (gris). **Severidad:** `sev h` Alta, `sev m` Media, `sev l` Baja. **Responsable:**
`own`. La leyenda de severidad:

```html
<div class="sevkey" data-r>
  <div><span class="sev h">Alta</span><span>Qué significa alta.</span></div>
  <div><span class="sev m">Media</span><span>…</span></div><div><span class="sev l">Baja</span><span>…</span></div>
</div>
```

## Calendario

Un año, o los meses que hagan falta, como un calendario de feriados. Va mejor en el bloque de color del
medio. `armar.py` lo arma desde este JSON:

```html
<div class="cal"><script type="application/json">
{
  "desde": "2027-01", "hasta": "2027-12",
  "rangos": [
    {"desde": "2027-03-01", "hasta": "2027-03-19", "nombre": "Inscripción", "color": 1},
    {"desde": "2027-04-05", "hasta": "2027-06-25", "nombre": "Cursada", "color": 2},
    {"desde": "2027-07-01", "hasta": "2027-07-16", "nombre": "Entrega de trabajos", "color": 3}
  ],
  "hitos": {"2027-03-01": "Abre la inscripción", "2027-07-16": "Cierre"},
  "feriados": {"2027-01-01": "Año Nuevo", "2027-03-24": "Día de la Memoria"},
  "puntos": {"nombre": "Día con recordatorio", "dias": ["2027-03-08", "2027-03-15"]}
}
</script></div>
<p class="calsrc" data-r>Feriados según [fuente, con fecha]. Lo que todavía no está confirmado, dicho.</p>
```

- `color` es 1 (color de la marca), 2 (ámbar) o 3 (verde). La leyenda sale sola.
- `hitos` van en un círculo del color de la marca; `feriados`, en rojo; `puntos`, con un punto abajo.
- Los feriados se buscan en una fuente oficial o un medio, se citan en `.calsrc` y no se inventan.
- Opcionales: `"nombre_hitos"` y `"nombre_feriados"` cambian esos textos de la leyenda.

## Proceso

Cada paso con quién lo hace, en qué sistema y cuánto tarda. Los dolores en `.pain`.

```html
<div class="proc">
  <div class="pstep" data-r><span class="n">01</span><div><h4>Qué se hace</h4><div class="chips"><span class="chip">Quién</span><span class="chip">Sistema</span></div>
    <p class="pain"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>El problema, en palabras de quien lo vive.</p></div>
    <p class="tm"><span>Tiempo</span>40 min</p></div>
</div>
<figure class="quote" data-r><blockquote>“Una cita textual.”</blockquote><figcaption class="who">Quién · dónde y cuándo lo dijo</figcaption></figure>
```

`.quote` solo con una cita real, con autor y fecha.

## Guía paso a paso

```html
<div class="gsteps">
  <div class="gstep" data-r><span class="n">01</span><div><h4>Un verbo por paso</h4><p>Qué hacer y dónde.</p>
    <div class="callout tip"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 16v-4M12 8h.01"/></svg><span>Un consejo.</span></div>
    <div class="callout warn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/><path d="M12 9v4M12 17h.01"/></svg><span><b>Una advertencia.</b> Qué pasa si no.</span></div>
    <div class="code"><div class="code-h"><span>Terminal</span><button type="button" data-copy>Copiar</button></div><pre><code>un comando</code></pre></div>
  </div></div>
</div>
```

## Preguntas frecuentes

```html
<div class="faq">
  <details data-r><summary>¿Una pregunta como la haría alguien?</summary><div><p>La respuesta, corta.</p></div></details>
  <details data-r><summary>…</summary><div><p>…</p></div></details>
</div>
```

Se abren todas al imprimir.

## Preguntas abiertas y accesos

```html
<ul class="openq">
  <li data-r><span>¿Algo que falta definir?</span><span class="own">Quién lo define</span></li>
</ul>
<div class="access">
  <div class="row" data-r><p class="k">Qué</p><p class="v">Para qué sirve y qué incluye.</p><span class="own w">Quién lo da</span></div>
</div>
```

## Mensajes de ejemplo

Cómo se va a ver un mensaje de Slack, un mail o un aviso. Siempre rotulados como ilustrativos.

```html
<div class="slks">
  <div class="slk" data-r>
    <div class="when"><span class="badge val">Lunes 4 de enero</span>A todo el equipo</div>
    <div class="msg"><span class="ava">P</span><div>
      <p class="who">Bot de ejemplo<span>APP</span><em>09:30</em></p>
      <div class="txt"><p>Hola, <b>Ana</b>. El texto del mensaje.</p><ul><li>Un punto.</li></ul></div>
      <span class="btn pri">Botón principal</span> <span class="btn">Otro botón</span>
    </div></div>
  </div>
</div>
<p class="fine" data-r>Mensajes ilustrativos.</p>
```

## Glosario

```html
<dl class="gloss">
  <div data-r><dt>Término</dt><dd>Qué significa, en una frase.</dd></div>
</dl>
```

## Inventario

```html
<div class="idgrid">
  <div class="idcard" data-r><p class="host">sitio.com</p>
    <dl><dt>GTM</dt><dd><code>GTM-XXXX</code></dd><dt>GA4</dt><dd><code>G-XXXX</code></dd></dl></div>
</div>
```

## Arquitectura o flujo

Origen, centro y destinos. Funciona sobre blanco y sobre un bloque de color.

```html
<div class="arch" data-r>
  <div class="acol"><p class="ah">Origen</p><div class="anode"><b>Nombre</b><span>Detalle</span></div></div>
  <div class="arw" aria-hidden="true"></div>
  <div class="acol hub"><p class="ah">Centro</p><div class="anode"><b>…</b><span>…</span></div><div class="anode bad"><b>Con problema</b><span>…</span></div></div>
  <div class="arw" aria-hidden="true"></div>
  <div class="acol"><p class="ah">Destinos</p><div class="anode"><b>…</b><span>…</span></div></div>
</div>
```

## Hallazgo en detalle (auditorías)

```html
<div class="fnd" data-r>
  <div class="fnd-h"><span class="fid">H-01</span><span class="sev h">Alta</span><h4>El hallazgo en una frase</h4></div>
  <div class="fnd-b">
    <div class="bl"><b>Qué vimos</b><p>…</p><b>Por qué importa</b><p>…</p><b>Qué recomendamos</b><p>…</p></div>
    <figure class="fig"><img src="capturas/h01.webp" alt="Qué muestra" /><figcaption class="figcap">Fuente y fecha.</figcaption></figure>
  </div>
</div>
```

## Imagen con epígrafe

```html
<figure class="fig" data-r><img src="imagenes/diagrama.webp" alt="Qué muestra" /><figcaption class="figcap">Fuente y fecha.</figcaption></figure>
```

La ruta es relativa al archivo de contenido. WebP o PNG de hasta 2000 px.

## Ficha (obligatoria, al final)

```html
<section class="blue close" id="ficha">
  <div class="wrap">
    <p class="lab" data-r>Ficha del documento</p>
    <h2 data-r style="--d:1"><span class="g">Quién lo escribió</span> y qué cambió.</h2>
    <div class="people">
      <div class="person" data-r><span>Autor</span><b>Nombre Apellido</b><a href="mailto:nombre@empresa.com">nombre@empresa.com</a></div>
      <div class="person" data-r style="--d:1"><span>Para</span><b>Todo el equipo</b><p>Para leer antes del 30 de mayo</p></div>
      <div class="person" data-r style="--d:2"><span>Contacto</span><b>Nombre Apellido</b><p>Si algo no está claro</p></div>
    </div>
    <table class="hist" data-r>
      <thead><tr><th>Versión</th><th>Fecha</th><th>Qué cambió</th></tr></thead>
      <tbody><tr><td>1.0</td><td>7 dic 2026</td><td>Primera versión.</td></tr></tbody>
    </table>
    <div class="acts" data-r>
      <button class="pill w" type="button" onclick="printDoc()"><i></i>Descargar PDF</button>
      <a class="tl" href="#inicio">Volver arriba</a>
    </div>
  </div>
</section>
```

El historial suma una fila por versión, la más nueva arriba. El pie del documento lo arma `armar.py`
con `<meta name="pie">`.
