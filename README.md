# Documentos ABN

Skills de Claude para que cualquiera en ABN arme documentos y presentaciones claros y lindos, con el
diseño de la casa y el logo de **ABN Group**, **ABN Digital**, **Hike** o **ABN Studio**.

- **documento-abn**: documentos de bloques que se leen de arriba hacia abajo.
- **presentacion-abn**: presentaciones de slides de 16:9 con portada, cifras, gráficos, mapas, equipos
  con fotos, escenarios y cierre.

Le contás a Claude qué querés comunicar. Primero te pregunta la marca y después conversa con vos hasta
entender para quién es, qué tiene que pasar después de leerlo y cuál es el mensaje en una frase. Te
propone un esquema y, cuando lo aprobás, te devuelve un HTML de un solo archivo que se manda por Slack o
por mail y se descarga en PDF.

**Ejemplos**, la misma guía con cada marca:
[ABN Group](https://abn-digital.github.io/abn-documentos/ejemplos/abn-group.html) ·
[ABN Digital](https://abn-digital.github.io/abn-documentos/ejemplos/abn-digital.html) ·
[Hike](https://abn-digital.github.io/abn-documentos/ejemplos/hike.html) ·
[ABN Studio](https://abn-digital.github.io/abn-documentos/ejemplos/abn-studio.html)

**Presentaciones**, el catálogo de slides con cada marca (flechas para pasar, F para pantalla completa):
[ABN Group](https://abn-digital.github.io/abn-documentos/ejemplos/presentacion-abn-group.html) ·
[ABN Digital](https://abn-digital.github.io/abn-documentos/ejemplos/presentacion-abn-digital.html) ·
[Hike](https://abn-digital.github.io/abn-documentos/ejemplos/presentacion-hike.html) ·
[ABN Studio](https://abn-digital.github.io/abn-documentos/ejemplos/presentacion-abn-studio.html)

## Sin instalar nada

Cualquier Claude con ejecución de código puede usar las skills sin el plugin y sin entrar al repo. Pegale
este mensaje y cambiá la última frase por lo que querés armar:

```
Leé https://abn-digital.github.io/abn-documentos/sistema/llms.txt y seguí sus instrucciones.
Quiero armar un documento con el diseño de ABN para contarle al equipo cómo se piden las vacaciones.
```

[`sistema/llms.txt`](https://abn-digital.github.io/abn-documentos/sistema/llms.txt) le dice qué leer y
cómo armar la carpeta de la skill: clona el repo, baja el zip o, si su entorno no tiene internet, copia
cada archivo desde `sistema/`, donde están todos en texto. La portada para personas está en
[`/sistema/`](https://abn-digital.github.io/abn-documentos/sistema/). Todo `sistema/` lo genera
`scripts/armar-sistema.py`: si cambiás una skill, correlo y commiteá el resultado.

## Instalarla

### En claude.ai o en la app de Claude

1. Entrá a **Customize** y después a **Plugins**.
2. Tocá **Add marketplace** y pegá `abn-digital/abn-documentos`.
3. Instalá el plugin **abn**.

No hace falta cuenta de GitHub. La skill necesita que tu cuenta tenga habilitada la ejecución de código
y la creación de archivos; si no aparece, pedíselo a quien administra Claude en ABN.

Si preferís subirlas a mano, bajá [`dist/documento-abn.zip`](dist/documento-abn.zip),
[`dist/presentacion-abn.zip`](dist/presentacion-abn.zip) y [`dist/unslop.zip`](dist/unslop.zip) y subilos
en **Customize → Skills → Upload a skill**.

### En Claude Code, con un prompt

Abrí Claude Code en cualquier carpeta y pegale esto:

```
Instalá el plugin de documentos de ABN. Corré este comando en la terminal:

claude plugin install abn --marketplace abn-digital/abn-documentos

Después confirmá con `claude plugin list` que "abn@abn-documentos" quedó instalado, fijate que
`python3 --version` responda (si no, decime que corra `xcode-select --install`) y avisame que
cierre y vuelva a abrir Claude Code para que cargue las skills.
```

Claude te pide permiso para correr el comando: aceptalo. Cuando reabras Claude Code, las skills se usan
con tus palabras ("armá un documento para…", "armá una presentación de…") o con `/abn:documento-abn`,
`/abn:presentacion-abn` y `/abn:unslop`.

Si preferís hacerlo a mano, son dos comandos dentro de Claude Code:

```
/plugin marketplace add abn-digital/abn-documentos
/plugin install abn@abn-documentos
```

Para recibir los cambios del repo: `claude plugin marketplace update abn-documentos` y
`claude plugin update abn@abn-documentos`, y reabrir Claude Code.

### Para toda la organización

Un administrador de Claude puede subir los zips de [`dist/`](dist/) en
**Organization settings → Plugins & skills → Add → Upload a skill**, con "Skills" y "Cloud code execution and
file creation" habilitados en la política de la organización. Queda disponible para todos.

## Usarla

Pedí un documento como se lo pedirías a alguien del equipo, y pegá o adjuntá lo que tengas:

> Armá un documento para contarle a todo el equipo cómo se piden las vacaciones de invierno. Te paso el mail de People.

> Pasá estas notas de la reunión con el cliente a un informe con los números y los próximos pasos.

> Necesito un calendario del plan de lanzamiento, como uno de feriados, para mostrarle a Dirección.

Sirve para comunicados, políticas y procesos, guías paso a paso, calendarios y planes, informes y
recaps, propuestas de proyecto, onboarding y documentos técnicos.

Para una presentación, lo mismo:

> Armá una presentación de 10 slides para contarle al directorio el plan del año que viene. Te paso los números.

> Pasá este documento a slides para la reunión del jueves, con el equipo y el mapa de dónde estamos.

Antes de diseñar, Claude te muestra el guion: un titular por slide. Cuando lo aprobás, arma el HTML,
saca una captura de cada slide y el PDF, y te dice si algo se sale de la slide. El HTML se pasa con las
flechas y se proyecta en pantalla completa con F.

## Qué hay en el repo

```
.claude-plugin/marketplace.json      El marketplace "abn-documentos".
plugins/abn/                         El plugin "abn".
  skills/documento-abn/
    SKILL.md                         Cómo conversa y arma la skill. Es lo que lee Claude.
    bloques.md                       Catálogo de bloques con su HTML.
    escritura.md                     Tono y reglas de escritura.
    ejemplo/guia.contenido.html      Un contenido completo de ejemplo.
    scripts/armar.py                 Arma el documento final y lo revisa. Solo Python 3.
    scripts/revisar.py               Revisión visual opcional con Playwright.
    sistema/                         CSS, JS, logos y colores de cada marca.
  skills/presentacion-abn/
    SKILL.md                         Cómo conversa y arma la presentación.
    componentes.md                   Catálogo de slides y componentes con su HTML.
    ejemplo/catalogo.contenido.html  Las 22 slides del catálogo, con datos inventados.
    scripts/armar.py                 Arma la presentación: gráficos, mapas, fotos, visor. Solo Python 3.
    scripts/revisar.py               Capturas por slide, PDF y aviso de lo que se sale. Usa Chrome.
    sistema/                         CSS, JS, logos, colores, mapas y siluetas de personas.
  skills/unslop/                     Reglas para sacarle a un texto las marcas de piloto automático.
ejemplos/                            La guía y el catálogo de slides armados con cada marca.
dist/                                Un zip por skill, para subirlas a mano.
sistema/                             Las skills en texto y la guía para usarlas sin instalar nada.
scripts/                             Armado de los ejemplos, los zips y sistema/, y generador de los mapas.
```

## Cómo funciona por adentro

Claude escribe solo el contenido: unas etiquetas `<meta>` (marca, título, descripción y pie) y las
secciones con los bloques del catálogo. `armar.py` agrega todo lo demás: la barra con el logo y el menú,
los colores de la marca, el favicon, el calendario, el pie, el CSS y el JS, y mete las imágenes adentro
del archivo. Después revisa el resultado y frena si encuentra credenciales, scripts, iframes, notas de la
plantilla o estilos que rompen el PDF.

El documento final no carga nada de afuera salvo la tipografía, de Google Fonts. Sin internet se ve con
la tipografía del sistema.

La presentación funciona igual: Claude escribe una `<section class="slide">` por slide con los
componentes de `componentes.md`, y `armar.py` agrega el visor (flechas, pantalla completa, `#n` en la
URL), el pie con el logo, las animaciones de entrada, los gráficos de barras y columnas en SVG, los
mapas y las fotos. Los gráficos y los mapas se escriben como JSON adentro de la slide.

Los mapas (mundo y América) salen de [Natural Earth](https://www.naturalearthdata.com/), de dominio
público, en la versión de [`world-atlas`](https://github.com/topojson/world-atlas). Se regeneran con
`scripts/mapas.mjs`; las instrucciones están al principio del archivo. Las personas del catálogo son
siluetas: en una presentación real van las fotos del equipo, que quedan adentro del HTML.

## Mejorarla

1. Cambiá lo que haga falta: los bloques en `sistema/base.css` y `bloques.md`, los colores en
   `sistema/marcas.json`, la conversación en `SKILL.md`.
2. Corré `python3 scripts/armar-ejemplos.py` y mirá los ejemplos. Si tenés Playwright, también
   `python3 plugins/abn/skills/documento-abn/scripts/revisar.py ejemplos/abn-group.html`. Para las
   presentaciones, con Chrome instalado:
   `python3 plugins/abn/skills/presentacion-abn/scripts/revisar.py ejemplos/presentacion-abn-group.html`.
3. Corré `python3 scripts/empaquetar.py` para actualizar el zip.
4. Abrí un pull request. La revisión del repo arma los ejemplos y chequea que estén al día con el zip.

Los logos y `marcas.json` están copiados en las dos skills, porque cada una se instala sola. Si cambiás
uno, cambiá el otro: la revisión del repo chequea que sean iguales.

Las marcas y los logos son de ABN Group: usalos solo en documentos y presentaciones de ABN.

## Skills de terceros

`plugins/abn/skills/unslop/` es copia textual de
[`pstack/skills/unslop/SKILL.md`](https://github.com/cursor/plugins/blob/2f87c854fe3e2fcda44ca86b46ede35aad3c46b7/pstack/skills/unslop/SKILL.md)
del repo `cursor/plugins`, en el commit `2f87c85` del 16 de noviembre de 2026. Es de Lauren Tan, con
licencia MIT: su `LICENSE` va en la misma carpeta. Son reglas de texto, sin scripts ni llamadas a
internet. Para actualizarla, se lee el cambio entero antes de copiarlo.

## Seguridad del repo

Dependabot está activo para las alertas y los PRs de seguridad, y mantiene al día la acción del
workflow. El secret scanning y la push protection están apagados: los fija la configuración de seguridad
de la organización `abn-digital` y solo un owner de la organización los puede prender para este repo.
Mientras tanto, los dos `armar.py` frenan si un documento o una presentación traen algo con forma de
credencial.
