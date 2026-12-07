# Documentos ABN

Una skill de Claude para que cualquiera en ABN arme documentos claros y lindos, con el diseño de bloques
de la casa y el logo de **ABN Group**, **ABN Digital**, **Hike** o **ABN Studio**.

Le contás a Claude qué querés comunicar. Primero te pregunta la marca y después conversa con vos hasta
entender para quién es, qué tiene que pasar después de leerlo y cuál es el mensaje en una frase. Te
propone un esquema y, cuando lo aprobás, te devuelve un HTML de un solo archivo que se manda por Slack o
por mail y se descarga en PDF.

**Ejemplos**, la misma guía con cada marca:
[ABN Group](https://abn-digital.github.io/abn-documentos/ejemplos/abn-group.html) ·
[ABN Digital](https://abn-digital.github.io/abn-documentos/ejemplos/abn-digital.html) ·
[Hike](https://abn-digital.github.io/abn-documentos/ejemplos/hike.html) ·
[ABN Studio](https://abn-digital.github.io/abn-documentos/ejemplos/abn-studio.html)

## Instalarla

### En claude.ai o en la app de Claude

1. Entrá a **Customize** y después a **Plugins**.
2. Tocá **Add marketplace** y pegá `abn-digital/abn-documentos`.
3. Instalá el plugin **abn**.

No hace falta cuenta de GitHub. La skill necesita que tu cuenta tenga habilitada la ejecución de código
y la creación de archivos; si no aparece, pedíselo a quien administra Claude en ABN.

Si preferís subirla a mano, bajá [`dist/documento-abn.zip`](dist/documento-abn.zip) y subilo en
**Customize → Skills → Upload a skill**.

### En Claude Code

```
/plugin marketplace add abn-digital/abn-documentos
/plugin install abn@abn-documentos
```

Se usa con tus palabras o con `/abn:documento-abn`. Necesita Python 3: en Mac viene con
`xcode-select --install`. Para recibir los cambios del repo:
`/plugin marketplace update abn-documentos`.

### Para toda la organización

Un administrador de Claude puede subir [`dist/documento-abn.zip`](dist/documento-abn.zip) en
**Organization settings → Plugins & skills → Add → Upload a skill**, con "Skills" y "Cloud code execution and
file creation" habilitados en la política de la organización. Queda disponible para todos.

## Usarla

Pedí un documento como se lo pedirías a alguien del equipo, y pegá o adjuntá lo que tengas:

> Armá un documento para contarle a todo el equipo cómo se piden las vacaciones de invierno. Te paso el mail de People.

> Pasá estas notas de la reunión con el cliente a un informe con los números y los próximos pasos.

> Necesito un calendario del plan de lanzamiento, como uno de feriados, para mostrarle a Dirección.

Sirve para comunicados, políticas y procesos, guías paso a paso, calendarios y planes, informes y
recaps, propuestas de proyecto, onboarding y documentos técnicos.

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
ejemplos/                            La guía armada con cada marca.
dist/documento-abn.zip               La skill sola, para subirla a mano.
scripts/                             Armado de los ejemplos y del zip.
```

## Cómo funciona por adentro

Claude escribe solo el contenido: unas etiquetas `<meta>` (marca, título, descripción y pie) y las
secciones con los bloques del catálogo. `armar.py` agrega todo lo demás: la barra con el logo y el menú,
los colores de la marca, el favicon, el calendario, el pie, el CSS y el JS, y mete las imágenes adentro
del archivo. Después revisa el resultado y frena si encuentra credenciales, scripts, iframes, notas de la
plantilla o estilos que rompen el PDF.

El documento final no carga nada de afuera salvo la tipografía, de Google Fonts. Sin internet se ve con
la tipografía del sistema.

## Mejorarla

1. Cambiá lo que haga falta: los bloques en `sistema/base.css` y `bloques.md`, los colores en
   `sistema/marcas.json`, la conversación en `SKILL.md`.
2. Corré `python3 scripts/armar-ejemplos.py` y mirá los cuatro ejemplos. Si tenés Playwright, también
   `python3 plugins/abn/skills/documento-abn/scripts/revisar.py ejemplos/abn-group.html`.
3. Corré `python3 scripts/empaquetar.py` para actualizar el zip.
4. Abrí un pull request. La revisión del repo arma los ejemplos y chequea que estén al día con el zip.

Las marcas y los logos son de ABN Group: usalos solo en documentos de ABN.

## Seguridad del repo

Dependabot está activo para las alertas y los PRs de seguridad, y mantiene al día la acción del
workflow. El secret scanning y la push protection están apagados: los fija la configuración de seguridad
de la organización `abn-digital` y solo un owner de la organización los puede prender para este repo.
Mientras tanto, `armar.py` frena si un documento trae algo con forma de credencial.
