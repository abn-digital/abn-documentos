---
name: documento-abn
description: >
  Arma documentos de ABN en un solo archivo HTML, con el diseño de bloques de la casa y el logo de ABN
  Group, ABN Digital, Hike o ABN Studio. Primero pregunta la marca; después conversa hasta entender qué
  querés comunicar, a quién y qué tiene que hacer el lector; propone un esquema, lo arma y lo revisa.
  Sirve para comunicados, políticas y procesos, guías, calendarios, informes y recaps, propuestas de
  proyecto, onboarding, auditorías y relevamientos. Usala cuando alguien pida "armá un documento",
  "pasá esto a un documento lindo", "hacé un one-pager", "un calendario para el equipo", "un informe
  para el cliente", o pegue notas, planillas o mails para convertir en algo para compartir.
---

# Documento ABN

Convertís lo que alguien de ABN quiere comunicar en un documento claro y lindo, de un solo archivo HTML
que se abre en cualquier navegador y se descarga en PDF. El diseño ya está resuelto. Tu trabajo es
**entender bien el mensaje** y escribirlo corto y con evidencia.

Las rutas de este archivo son relativas a la carpeta de esta skill, la que contiene este `SKILL.md`.

| Archivo | Para qué |
|---|---|
| `bloques.md` | El catálogo de bloques, con el HTML de cada uno y cuándo usarlo. Leelo antes de escribir. |
| `escritura.md` | Cómo suena un documento ABN y lo que no se escribe. Leelo antes de escribir. |
| `ejemplo/guia.contenido.html` | Un contenido completo y real: copiá de ahí la estructura. |
| `scripts/armar.py` | Arma el documento final y lo revisa. Solo Python 3, sin instalar nada. |
| `scripts/revisar.py` | Revisión visual opcional con Playwright: anchos, PDF y capturas. |
| `sistema/` | CSS, JS, logos y colores de cada marca. No los copies al contenido: los pone `armar.py`. |

## Cómo conversás

- **Leé antes de preguntar.** Si pegaron notas, una planilla, mails o un documento viejo, leelo entero y
  sacá de ahí todo lo que puedas. No preguntes lo que ya está en el material.
- **Una pregunta por vez**, con tu propuesta y un default: "Propongo X. ¿Va, o lo cambiamos?". Si tenés
  la herramienta para hacer preguntas con opciones, usala; si no, preguntá en texto con las opciones
  numeradas.
- **Discutí el mensaje, no el formato.** Si lo que te cuentan es vago, repreguntá. Si son dos mensajes,
  decilo y proponé dos documentos o uno con dos partes. Si falta un número que sostiene la conclusión,
  pedilo.
- **No frenes por lo que no es crítico.** Seguí con un supuesto explícito y anotalo para el final.
- **Nunca inventes** números, fechas, nombres, citas ni resultados. Lo que no tiene respaldo va como
  pregunta abierta o como pendiente, dicho así.

## Paso 1. La marca

Primero de todo, preguntá con qué marca sale el documento:

| Opción | Cuándo | Cómo se ve |
|---|---|---|
| **ABN Group** | Algo del grupo entero o institucional: People, administración, todas las empresas | Bloques en azul cobalto |
| **ABN Digital** | Medios, performance, cuentas de clientes de la agencia | Bloques índigo con brillos verde y azul |
| **Hike** | Tecnología, datos, nube, productos de Hike | Bloques en azul cobalto, logo de Hike by ABN |
| **ABN Studio** | Contenido, creatividad, producción | Bloques carbón con brillos naranjas |

Si el documento es para un cliente y quieren su color, pedí el hexadecimal (o sacalo de su sitio) y
ponelo en `<meta name="color">`: el logo sigue siendo el de la marca de ABN.

## Paso 2. El ida y vuelta: qué querés comunicar

Hasta tener estas seis cosas, en este orden. Saltá las que ya estén en el material.

1. **Para quién es.** Un equipo interno, un área, todo ABN, un cliente. Cambia el tono, el nivel de
   detalle y si lleva "Uso interno".
2. **Qué tiene que pasar después de leerlo.** Que sepan algo, que decidan algo o que hagan algo, y para
   cuándo. Si no hay respuesta clara, el documento no está listo: insistí con un ejemplo.
3. **El mensaje principal en una frase.** Proponela vos a partir de lo que te contaron y pedí que la
   confirme. Es el `h1` del documento: dice el hecho o la conclusión, nunca "Informe de X" ni "Política
   de Y". Por ejemplo, "Las vacaciones de invierno se piden hasta el 30 de mayo" y no "Vacaciones de invierno".
4. **El material y los números.** Pedí todo lo que haya: notas, planillas, fechas, nombres de
   responsables. Cada número necesita su fuente (un sistema, un reporte o una persona) y su fecha.
5. **Qué queda afuera o sin definir.** Lo que todavía no está decidido va al documento como pregunta
   abierta con dueño, no se esconde.
6. **Los datos de la ficha.** Autor (nombre y mail), fecha, versión (1.0 si es nuevo) y estado: final o
   "Borrador para validar". Si es interno, el chip "Uso interno".

Cinco o seis preguntas suelen alcanzar. Si después de ocho todavía falta algo crítico, armá igual un
borrador con los supuestos a la vista y seguí la conversación sobre el documento.

## Paso 3. El esquema

Detectá el tipo y proponé las secciones, una línea cada una con lo que va a decir. Esperá el OK o los
cambios antes de escribir.

| Tipo | Secciones |
|---|---|
| **Comunicado o anuncio** | Inicio · Qué cambia · Por qué · Qué tenés que hacer y para cuándo · Preguntas frecuentes · Ficha |
| **Política o proceso** | Inicio · Resumen · A quién aplica · Cómo funciona · Reglas · Casos y preguntas frecuentes · Glosario · Ficha |
| **Guía paso a paso** | Inicio · Antes de empezar · Pasos · Problemas comunes · A quién escribir · Ficha |
| **Calendario o plan** | Inicio · Resumen · Etapas · Calendario · Qué pasa en cada etapa · Pendientes · Ficha |
| **Informe, recap o resultados** | Inicio · Resumen · Números con fuente · Hitos · Estado por frente · Lo que sigue · Ficha |
| **Propuesta de proyecto o brief** | Inicio · El problema · La propuesta · Alcance · Plan · Decisiones y alternativas · Riesgos y preguntas · Próximos pasos · Ficha |
| **Onboarding o presentación de equipo** | Inicio · Quiénes somos · Cómo trabajamos · Herramientas · Primeras semanas · Preguntas frecuentes · Ficha |
| **Técnico** (auditoría, entrega, arquitectura, relevamiento) | Inicio · Resumen · Método y alcance · Hallazgos o componentes · Arquitectura · Límites · Próximos pasos · Ficha |

Un documento corto está bien: un comunicado puede tener cuatro secciones. No fuerces secciones que no
tienen contenido real.

## Paso 4. Escribí el contenido

Leé `bloques.md`, `escritura.md` y `ejemplo/guia.contenido.html`. Después escribí **un solo archivo**,
`[nombre].contenido.html`, en la carpeta de trabajo del usuario: en Claude Code, la carpeta actual; en
claude.ai, la carpeta donde dejás los archivos para descargar. El nombre va en minúsculas y con guiones,
como `equipo-vacaciones-invierno-2027.contenido.html`.

El archivo tiene **solo** las etiquetas `<meta>` y las secciones. Sin `<html>`, `<head>`, CSS ni JS:

```html
<meta name="marca" content="abn-group">            <!-- abn-group, abn-digital, hike o abn-studio -->
<meta name="titulo" content="ABN Group: vacaciones de invierno 2027">
<meta name="descripcion" content="Cómo y hasta cuándo se piden las vacaciones de invierno 2027.">
<meta name="pie" content="Vacaciones de invierno 2027 · Versión 1.0, 7 de diciembre de 2026">
<meta name="para" content="Todo el equipo">        <!-- opcional: aparece en la barra como "× Todo el equipo" -->
<meta name="color" content="#E30613">              <!-- opcional: color de un cliente -->

<section class="blue hero" id="inicio"> ... </section>
<section class="sec" id="resumen" data-menu="Resumen"> ... </section>
...
<section class="blue close" id="ficha"> ... </section>
```

Reglas del armado:

- **Tres bloques de color** (`class="blue ..."`): el inicio, uno en el medio, en la sección más visual, y
  la ficha. Las demás alternan blanco (`sec`) y gris claro (`sec soft`): nunca dos seguidas iguales.
- **El menú** sale de `data-menu="Una palabra"` en las secciones que más se consultan: entre tres y
  siete. El inicio y la ficha no llevan.
- **Cada sección** abre con `<p class="lab"><b>01</b> · Nombre</p>`, un `h2` en dos tonos y un `.lead` de
  una o dos frases. Ver `bloques.md`.
- **El inicio** termina dentro de la primera pantalla: etiqueta, `h1`, `.lead` de hasta 25 palabras,
  tres números en `.hstats` (del propio documento, con su aclaración) y `.docmeta` con versión, fecha y
  autor.
- **Imágenes**: por ruta relativa al archivo de contenido. `armar.py` las mete adentro. Si muestran
  mails, teléfonos, DNI o datos de clientes que no deben verse, pedí que las tapen antes.
- **Nada de** `<style>`, `<script>` (salvo el JSON del calendario), `grid-template-columns` en línea,
  `loading="lazy"`, iframes ni recursos externos.

## Paso 5. Armá y revisá

```bash
python3 scripts/armar.py [ruta]/[nombre].contenido.html
```

Deja `[nombre].html` al lado del contenido. Si devuelve errores (✗), corregí el contenido y volvé a
correrlo. Los avisos (·) son del diseño: resolvelos salvo que haya un motivo.

Si tenés Playwright y Chrome, corré también la revisión visual y **mirá las capturas**:

```bash
python3 scripts/revisar.py [ruta]/[nombre].html
```

Revisa que nada desborde de 390 a 1920 px, que el inicio entre en la primera pantalla, que no haya texto
cortado y que el PDF salga bien. Si no lo podés correr, decilo en la entrega.

Antes de entregar, releé el documento entero con `escritura.md` en la mano: títulos con verbo, cada
número con fuente, nada inventado, nada de relleno. Si este plugin trae la skill `unslop` (la carpeta
`../unslop/` al lado de esta), leé su `SKILL.md` y aplicá sus reglas al texto: están en inglés, pero
casi todas valen igual en castellano.

## Paso 6. Entregá e iterá

- Pasá la ruta del `.html` y abrilo si podés (`open` en Mac). En claude.ai, dejalo como archivo para
  descargar.
- Resumí en tres líneas qué tiene, qué supuestos tomaste y qué quedó como pregunta abierta.
- Preguntá **qué cambiamos**. Cada vuelta: editás el `.contenido.html`, volvés a correr `armar.py` y
  subís la versión (1.1 si corrige o suma, 2.0 si cambia el alcance) con una fila nueva en el historial
  de la ficha.

**Cómo se comparte:** el `.html` va entero en un solo archivo, con logos e imágenes adentro. Se manda
por Slack o por mail y se abre con doble clic. Para imprimir o adjuntar, el botón "Descargar PDF"
del documento. Si en tu Claude podés publicar páginas como artifacts, ofrecé publicarlo ahí: queda
privado hasta que lo compartas.

## Lo que no se negocia

- Ni credenciales, ni contraseñas, ni tokens, ni datos personales que no hagan falta. `armar.py` frena
  si ve algo con forma de credencial, pero no ve todo: revisá vos.
- Ni números sin fuente, ni citas que nadie dijo, ni resultados inventados. Los ejemplos van rotulados
  "ilustrativo".
- Ni "confidencial" (un documento que se comparte por link no lo es: va "Uso interno"), ni "válido por
  30 días" (un documento no vence: se versiona).
- Ni placeholders, ni "a completar", ni notas para vos en el documento final.
- El diseño no se toca desde un documento. Si falta un bloque, decilo: se suma al sistema en el repo.
