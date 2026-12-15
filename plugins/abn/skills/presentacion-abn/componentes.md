# Componentes de las presentaciones ABN

Cada componente tiene una slide en `ejemplo/catalogo.contenido.html` y en los ejemplos armados del repo
(`ejemplos/presentacion-[marca].html`). Acá va cuándo usarlo y su HTML mínimo. Copiá el HTML y cambiá
solo los textos y los datos.

## El contenido

```html
<meta name="marca" content="abn-group">          <!-- abn-group · abn-digital · hike · abn-studio -->
<meta name="titulo" content="Plan 2027">          <!-- la pestaña del navegador -->
<meta name="descripcion" content="Una frase con el mensaje.">

<section class="slide" data-nombre="El plan">     <!-- data-nombre: para el lector de pantalla y la revisión -->
  <header>
    <p class="lab" data-r>Plan 2027</p>           <!-- antetítulo corto -->
    <h2 data-r><em>Las ventas se duplican</em> en 2027.</h2>   <!-- <em> = la parte en color -->
    <p class="lead" data-r>Una o dos frases que sostienen el titular.</p>
  </header>
  <div class="cuerpo">…el componente…</div>       <!-- .cuerpo empuja el componente hacia abajo -->
</section>
```

- **Clases de la slide**: `oscura` (fondo con el degradé de la marca), `gris` (fondo gris claro),
  `ancha` (titular y lead sin límite de ancho), `portada`, `cierre` (titular grande) y `con-mapa`.
  Se combinan: `class="slide oscura cierre"`.
- **`data-r`**: el elemento entra con una animación al llegar a la slide. `armar.py` los numera en orden.
  En el PDF y con movimiento reducido no hay animación.
- **`.cuerpo arriba`**: el componente queda pegado al titular en vez de abajo.
- **Cita**: `<blockquote class="cita" data-r><p>“La pregunta, tal cual.”</p></blockquote>` entre el
  `.lab` y el `h2`, para citar lo que la slide responde.
- **Nota con la fuente**: `<p class="nota" data-r>Fuente: …</p>` al final del `.cuerpo`.
- **Rótulo**: `<p class="rotulo">` es el texto gris chico que nombra un grupo ("Dirección", "Áreas").
- **Etiqueta**: `<p class="etiqueta">Hoy</p>` es la píldora de arriba de una tarjeta.
- **No partir una cifra**: `<span class="nw">go-to-market</span>`.

El pie (logo de la marca y número), el visor y los colores los pone `armar.py`.

## Portada

La primera slide. El globo gira detrás, a la derecha.

```html
<section class="slide oscura portada" data-nombre="Portada">
  <div class="globo"></div>
  <p class="lab" data-r>Marzo de 2027</p>
  <h1 data-r>Plan 2027</h1>
  <p class="subtitulo" data-r>Números y próximos pasos</p>
  <div class="cuerpo">
    <div class="portada-datos" data-r>
      <div><b>120k</b><span>Revenue por mes</span><em>Una línea de contexto</em></div>
      <div><b>…</b><span>…</span><em>…</em></div>   <!-- dos a cuatro datos -->
    </div>
    <p class="para" data-r>Preparado para …</p>
  </div>
</section>
```

## Índice o lista de preguntas (`.agenda`)

Lista numerada en dos columnas. `--filas` es cuántas filas tiene cada columna. Hasta doce ítems.

```html
<ol class="agenda" style="--filas:5" data-r>
  <li><span>01</span>Dónde estamos</li>
  <li><span>02</span>…</li>
</ol>
```

## Cifra y grilla (`.cifra`, `.grilla`)

Una o dos cifras enormes cuando el número es el mensaje; la segunda va en color. Debajo, una grilla de
tres o cuatro columnas numeradas.

```html
<div class="cifra" data-r>
  <div><b>2,4<small>M</small></b><span>de revenue en 2027</span></div>
  <div><b>4,8<small>M</small></b><span>en 2030</span></div>
</div>
<div class="cuerpo"><div class="grilla">
  <div data-r><span class="n">01</span><b>Título</b><span>Una frase.</span></div>
  …
</div></div>
```

## Mapa de América (`.con-mapa`)

El mapa a la izquierda, a toda la altura, y a la derecha el titular, el país activo y un botón por país.
Al pasar el cursor por un país, el panel muestra su dato y, si tiene, su `<template>`.

```html
<section class="slide con-mapa" data-nombre="Presencia">
  <figure class="mapa" data-mapa="america" data-r>
    <script type="application/json">
      {"unidad": "cliente,clientes", "activo": "BR", "rangos": [3, 8, 14],
       "valores": {"BR": 10, "CO": 8, "CL": 6}}
    </script>
    <template data-pais="BR"><ul><li><b>Nombre</b></li>…</ul></template>   <!-- opcional, uno por país -->
  </figure>
  <div class="mapa-leyenda" data-r></div>
  <div class="mapa-texto">
    <header>…lab, h2 y lead…</header>
    <div class="mapa-panel" data-r></div>
    <div class="mapa-chips" data-r></div>
  </div>
</section>
```

- Los países van con su código ISO de dos letras (AR, MX, PE, US, ES…). El mapa de América va de
  Estados Unidos a Tierra del Fuego; Canadá no entra.
- `unidad`: singular y plural, separados por coma. `valores`: números enteros.
- `rangos`: los topes de cada tono (con `[3, 8, 14]`: 1 a 3, 4 a 8, 9 a 14 y 15 o más).
- `activo`: el país que se ve primero y el que sale en el PDF.
- `armar.py` llena `.mapa-panel`, `.mapa-chips` y `.mapa-leyenda`: dejalos vacíos.

## Mapamundi (`.con-mundo`)

El mundo entero, sin la Antártida, con el país activo, la leyenda y los botones al costado.

```html
<div class="cuerpo"><div class="con-mundo">
  <figure class="mapa" data-mapa="mundo" data-r>
    <script type="application/json">
      {"unidad": "equipo,equipos", "activo": "GB", "rangos": [1, 2, 4], "valores": {"US": 5, "GB": 4, "JP": 2}}
    </script>
  </figure>
  <div class="con-mundo-lado">
    <div class="mapa-panel" data-r></div>
    <div class="mapa-leyenda" data-r></div>
    <div class="mapa-chips" data-r></div>
  </div>
</div></div>
```

## Personas con foto (`.persona`)

```html
<div class="persona" data-r>
  <span class="av" data-foto="fotos/ana.jpg"></span>        <!-- sin data-foto: <span class="av">AP</span> -->
  <div><b>Nombre y apellido</b><p class="rol">Cargo</p><p class="det">Un detalle, opcional</p></div>
</div>
```

- `persona grande`: foto de 108 px y nombre más grande. Con `<p class="de">Región sur</p>` arriba del nombre,
  en mayúsculas y en color, para decir qué lleva.
- `persona destacada`: anillo de color alrededor de la foto.
- Contenedores: `.lideres` (una fila de personas grandes, con una línea abajo), `.personas-grilla`
  (tres columnas; `style="--cols:4"` para cuatro) y `.personas` (una columna). `.grupos` pone dos
  columnas de 3 a 2, cada una con su `.rotulo` arriba.
- Las fotos van al lado del contenido, cuadradas y de 280 px o más. `data-foto="persona-1"` a
  `persona-6` son siluetas de ejemplo: solo para maquetas.

## Tarjetas (`.tarjetas`)

Dos caminos lado a lado, o hoy contra la propuesta. La `destacada` lleva el degradé de la marca.

```html
<div class="tarjetas">
  <article class="tarjeta" data-r>
    <p class="etiqueta">Hoy</p>
    <h3>Título</h3>
    <div class="tarjeta-cifra"><b>120k</b><span>por mes, con lo que ya tenemos</span></div>   <!-- opcional -->
    <p>Una frase.</p>
  </article>
  <article class="tarjeta destacada" data-r>
    <p class="etiqueta">La propuesta</p>
    <h3>Título</h3>
    <ul class="lista"><li>Hasta tres puntos.</li></ul>
  </article>
</div>
```

## Opciones (`.opciones`)

Tres o cuatro tarjetas chicas. `llena` es la elegida; `pendiente`, con borde punteado, lo que falta.

```html
<div class="opciones">
  <div class="opcion llena" data-r><span>Elegida</span><b>Opción A</b><p>Una frase.</p></div>
  <div class="opcion" data-r><span>…</span><b>…</b><p>…</p></div>
  <div class="opcion pendiente" data-r><span>Por armar</span><b>…</b><p>…</p></div>
</div>
```

## Titular y lista (`.dividida`)

El argumento a la izquierda y cuatro o cinco razones numeradas a la derecha. Abajo a la izquierda, si
hace falta, una lista corta de claves con una destacada.

```html
<div class="dividida">
  <div class="dividida-izq">
    <header>…lab, h2 y lead…</header>
    <div>
      <p class="rotulo" data-r>Qué hace falta para empezar</p>
      <ol class="claves">
        <li class="destacada" data-r><span>Opción A</span><b>Lo que ya está elegido</b></li>
        <li data-r><span>…</span><b>…</b></li>
      </ol>
    </div>
  </div>
  <ol class="razones">
    <li data-r><span class="n">01</span><div><h4>Título</h4><p>Una frase.</p></div></li>
  </ol>
</div>
```

## Pasos (`.pasos`)

De tres a cinco columnas con número grande; el primero va en color. Sirve para condiciones, etapas o un
plan. También en slides oscuras.

```html
<div class="pasos">
  <div class="paso" data-r><div class="n">01</div><h4>Título</h4><p>Una frase.</p></div>
  …
</div>
```

## Tabla con totales y datos al costado (`.con-datos`)

Hasta siete filas. El total va en `tfoot`, en color. A la derecha, dos o tres datos sueltos.

```html
<div class="con-datos">
  <table class="tabla" data-r>
    <thead><tr><th>Línea</th><th>Por mes</th><th>Por año</th></tr></thead>
    <tbody><tr><td><b>Línea A</b><small>Nota corta</small></td><td>12k</td><td>144k</td></tr></tbody>
    <tfoot><tr><td>Total</td><td>30k</td><td>360k</td></tr></tfoot>
  </table>
  <div class="datos">
    <div data-r><b>360k</b><span>Qué es el número</span><em>De dónde sale</em></div>
    <div class="destacado" data-r>…</div>   <!-- en color -->
    <div class="texto" data-r><b>Por armar</b><span>…</span></div>   <!-- un dato que es texto -->
  </div>
</div>
```

## Escenarios (`.escenarios`)

Tres columnas para comparar ritmos u opciones; la `elegido` va resaltada. `corte` pone una línea antes
de los resultados y `res` los muestra más grandes.

```html
<table class="escenarios" data-r>
  <thead><tr><th></th><th>Más lento<small>Ejemplo</small></th><th class="elegido">El plan<small>Fuente</small></th><th>Más rápido<small>Ejemplo</small></th></tr></thead>
  <tbody>
    <tr><td>Supuesto</td><td>…</td><td class="elegido">…</td><td>…</td></tr>
    <tr class="res corte"><td>Resultado</td><td>…</td><td class="elegido">…</td><td>…</td></tr>
  </tbody>
</table>
```

## Objetivos (`.objetivos`)

Una fila por año, con cuatro números. La segunda fila lleva `anio sig`. Para otra cantidad de columnas,
`style="--n:3"`.

```html
<div class="objetivos">
  <div class="anio" data-r>2027</div>
  <div data-r><b>300k</b><span>Revenue</span><em>8,6% del total</em></div>   <!-- ×4 -->
  <div class="anio sig" data-r>2030</div>
  <div data-r>…</div>   <!-- ×4 -->
</div>
```

## Años (`.anios`)

Una tarjeta por año, para slides oscuras. `.x` es la etiqueta de cuánto crece contra el año anterior.

```html
<ol class="anios">
  <li data-r><span class="k">2027</span><b>300k</b><p><strong>8,6%</strong> del total</p><small>Margen de 24k, 8%</small></li>
  <li data-r><span class="k">2028</span><b>540k</b><p><strong>12,3%</strong> del total<span class="x">×1,8</span></p><small>…</small></li>
</ol>
```

## KPIs (`.kpis`)

Una fila de tres a cinco números, debajo de un gráfico.

```html
<div class="kpis" data-r>
  <div><span>Revenue del año</span><b>701,2k</b><small>Una aclaración, opcional</small></div>
</div>
```

## Gráfico de columnas

`armar.py` lo dibuja en SVG fijo, así el PDF queda igual que la pantalla. Con seis columnas o menos
salen más anchas, con los números más grandes.

```html
<figure class="grafico" data-tipo="columnas" data-r>
  <script type="application/json">
    {"rotulo": "Revenue por mes, en USD",
     "etiquetas": ["Ene", "Feb", "Mar"],
     "series": [{"nombre": "Clientes actuales", "valores": [40000, 40800, 41600]},
                {"nombre": "Clientes nuevos", "valores": [0, 0, 12000]}],
     "linea": {"valor": 25000, "texto": "Inversión, 25k por mes", "leyenda": "Inversión"},
     "sub": ["texto debajo de cada etiqueta, opcional"],
     "formato": "k"}
  </script>
</figure>
```

- Las series se apilan; la primera va abajo. Estilos por defecto: con una serie, `fuerte`; con dos,
  `suave` y `fuerte`. Se cambian con `"estilo": "suave" | "fuerte" | "gris"` en cada serie.
- Arriba de cada columna va el total. `formato`: `k` (12,5k, 2,4M), `n` (1.250) o `%`.
- `linea` y `sub` son opcionales. `alto` cambia la altura (por defecto, 300 o 430).

## Gráfico de barras y selector

Una barra horizontal por fila, con el total y un dato extra a la derecha. `destacada` pinta el nombre en
color. `max` fija la escala, útil para comparar paneles.

```html
<div class="selector" data-r>
  <button type="button" data-ver="2027" aria-pressed="true">2027</button>
  <button type="button" data-ver="2028">2028</button>
</div>
<div data-panel="2027" data-r>
  <figure class="grafico" data-tipo="barras">
    <script type="application/json">
      {"rotulo": "Revenue por región", "max": 2400000,
       "series": [{"nombre": "Clientes actuales"}, {"nombre": "Clientes nuevos"}],
       "filas": [{"nombre": "Región norte", "valores": [1200000, 180000], "extra": "+15%", "destacada": false}]}
    </script>
  </figure>
</div>
<div data-panel="2028" hidden>…</div>
```

El selector muestra el `[data-panel]` de la misma slide que coincide con el botón. En el PDF sale el
panel que no tiene `hidden`. Sirve también sin gráficos, para cambiar cualquier bloque.

## Flujo (`.flujo`)

Tres etapas en columnas, con flechas, y una fila por situación ("Hoy", "Propuesta"). `destacada` pinta las
celdas de la fila nueva.

```html
<div class="flujo">
  <span></span><p class="et">01 · Etapa</p><i class="fl" aria-hidden="true"></i><p class="et">02 · …</p><i class="fl" aria-hidden="true"></i><p class="et">03 · …</p>
  <p class="fi" data-r>Hoy</p><div class="ca" data-r>…</div><i class="fl" aria-hidden="true"></i><div class="ca" data-r>…</div><i class="fl" aria-hidden="true"></i><div class="ca" data-r>…</div>
  <p class="fi" data-r>Propuesta</p><div class="ca destacada" data-r>…</div><i class="fl" aria-hidden="true"></i>…
</div>
```

## Cierre (`.cierre`, `.respuestas`)

Slide oscura con titular grande. Debajo, dos o tres respuestas o pedidos. `respuestas dos` las hace más
grandes; `respuestas grandes` pone la palabra enorme, y `tachada` la tacha.

```html
<section class="slide oscura cierre" data-nombre="Próximos pasos">
  <p class="lab" data-r>Próximos pasos</p>
  <h2 data-r><em>¿Qué necesitamos</em> de ustedes?</h2>
  <div class="cuerpo"><div class="respuestas dos">
    <div class="respuesta" data-r><span>01</span><b>Título</b><p>Una frase.</p></div>
    <div class="respuesta" data-r><span>02</span><b>…</b><p>…</p></div>
  </div></div>
</section>
```
