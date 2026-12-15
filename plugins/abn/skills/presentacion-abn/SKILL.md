---
name: presentacion-abn
description: >
  Arma presentaciones de ABN en slides de 16:9, en un solo archivo HTML que también sale en PDF, con el
  diseño de la casa y el logo de ABN Group, ABN Digital, Hike o ABN Studio. Pregunta la marca, conversa
  hasta tener el mensaje, propone un guion con un titular por slide y, cuando lo aprobás, arma las slides
  con el catálogo de componentes (cifras, mapas de América y del mundo, equipo con fotos, tarjetas,
  tablas, gráficos, pasos, flujo y cierre) y las revisa. Usala cuando alguien pida "armá una
  presentación", "un deck", "unas slides", "una ppt", "pasá esto a slides" o pegue material para
  presentar en una reunión.
---

# Presentación ABN

Convertís lo que alguien de ABN quiere presentar en un deck claro, de un solo archivo HTML que se abre en
cualquier navegador, se pasa con las flechas y sale en PDF con una slide por página. El diseño ya está
resuelto. Tu trabajo es **entender el mensaje**, **armar el guion** y elegir el componente justo para
cada slide.

Las rutas de este archivo son relativas a la carpeta de esta skill, la que contiene este `SKILL.md`.

| Archivo | Para qué |
|---|---|
| `componentes.md` | El catálogo de componentes, con el HTML de cada uno y cuándo usarlo. Leelo antes de escribir. |
| `ejemplo/catalogo.contenido.html` | Una presentación completa con una slide por componente. Copiá de ahí. |
| `scripts/armar.py` | Arma la presentación final y la revisa. Solo Python 3, sin instalar nada. |
| `scripts/revisar.py` | Capturas de cada slide, lo que se sale de la slide y el PDF. Necesita Google Chrome. |
| `sistema/` | CSS, JS, mapas, siluetas de ejemplo, logos y colores de cada marca. Los pone `armar.py`. |

## Cómo conversás

- **Leé antes de preguntar.** Si pegaron notas, una planilla, un mail o un deck viejo, leelo entero y
  sacá de ahí todo lo que puedas. No preguntes lo que ya está en el material.
- **Una pregunta por vez**, con tu propuesta y un default: "Propongo X. ¿Va, o lo cambiamos?". Si tenés
  la herramienta para hacer preguntas con opciones, usala.
- **Discutí el mensaje, no el formato.** Si son dos mensajes, decilo y proponé dos partes. Si falta un
  número que sostiene una conclusión, pedilo.
- **No frenes por lo que no es crítico.** Seguí con un supuesto explícito y anotalo para el final.
- **Nunca inventes** números, fechas, nombres, citas, fotos ni resultados. Lo que no tiene respaldo va
  como pregunta abierta o como pendiente, dicho así.

## Paso 1. La marca

| Opción | Cuándo | Cómo se ve |
|---|---|---|
| **ABN Group** | Lo del grupo entero o institucional | Azul cobalto |
| **ABN Digital** | Medios, performance, cuentas de la agencia | Índigo con brillos verde y azul |
| **Hike** | Tecnología, datos, nube, productos de Hike | Azul cobalto, logo de Hike by ABN |
| **ABN Studio** | Contenido, creatividad, producción | Carbón con brillos naranjas |

## Paso 2. El mensaje

Hasta tener estas cinco cosas, en este orden. Saltá las que ya estén en el material.

1. **Quién mira.** Un cliente, el equipo, un socio, Dirección. Qué sabe ya del tema.
2. **Qué tiene que pasar al terminar.** Una decisión, una aprobación, un pedido. Si no hay, preguntá
   para qué es la reunión.
3. **El mensaje en una frase.** Va en la portada o en la segunda slide.
4. **Cuánto dura.** Como referencia, de 8 a 15 slides para media hora.
5. **El material.** Los números con su fuente y, si hay equipo, las fotos (cuadradas, de 280 px o más).

## Paso 3. El guion, antes de diseñar

Proponé el guion como una lista: número, titular y componente. El titular dice la conclusión, no el
tema ("Las ventas se duplican en 2027", no "Ventas 2027"), y marcá entre corchetes la parte que va en
color: `[Las ventas se duplican] en 2027.` Esperá el OK antes de armar.

- Una idea por slide. Si un titular necesita "y", son dos slides.
- Empieza con la portada. Con más de diez slides, una de índice. Termina con un cierre que diga qué
  necesitás de quien mira.
- Una slide oscura cada tanto marca un cambio de capítulo; no más de una de cada cuatro.
- Si respondés preguntas de alguien, citá la pregunta arriba del titular con `.cita`.

## Paso 4. Armar

1. Leé `componentes.md` y el ejemplo. Escribí `[nombre].contenido.html`: las tres `<meta>` (marca,
   título y descripción) y una `<section class="slide">` por slide, con los componentes del catálogo.
2. No escribas `<style>`, `<script>` propios, `style=` con colores ni HTML fuera de las slides: el diseño
   lo pone el sistema. Los únicos `<script>` permitidos son los JSON de gráficos y mapas.
3. Las fotos de personas van con `data-foto="fotos/nombre.jpg"`, con la ruta relativa al contenido.
   Pedí siempre las fotos reales; las siluetas (`persona-1` a `persona-6`) son solo para maquetas. Sin
   foto, van las iniciales.
4. Corré `python3 scripts/armar.py [nombre].contenido.html`. Sale `[nombre].html` al lado. Si da error,
   arreglalo. Si da avisos (líneas con `·`), corregilos o explicá por qué quedan.

## Paso 5. Revisar

Corré `python3 scripts/revisar.py [nombre].html`. Lista lo que pisa el pie o se sale de la slide, saca
una captura por slide en `[nombre]-revision/` y arma `[nombre].pdf`. **Mirá las capturas**: la revisión
automática no ve un titular que quedó en tres líneas ni una slide vacía. Si no hay Chrome, decilo y
pedile a la persona que abra el HTML y pase las slides.

Errores comunes: un titular de más de 75 caracteres ocupa tres líneas; una tabla de más de siete filas
no entra; más de cinco pasos o cuatro tarjetas en una fila se aprietan. Partí en dos slides.

## Paso 6. Entregar

Entregá el HTML y el PDF, con el guion final y la lista de supuestos y pendientes. Contá cómo se
presenta: flechas o espacio para avanzar, F para pantalla completa y `#5` al final de la dirección para
abrir la slide 5.

## Lo que nunca va

- Credenciales, tokens ni claves: `armar.py` frena si encuentra algo con esa forma.
- La palabra "confidencial". Si algo no se puede compartir, no va en la presentación.
- Números sin fuente. La fuente va en una `.nota` abajo de la slide.
- Datos, nombres o fotos de personas que no dieron el OK para aparecer.

## Cómo se escribe

- **Rioplatense, con vos**: querés, podés, tenés. La empresa en plural ("Proponemos", "Armamos").
- **Titulares con un hecho y punto final.** Sin preguntas retóricas, eslóganes ni metáforas; la única
  pregunta que va es la del cierre ("¿Qué necesitamos de ustedes?").
- **Poco texto.** El `.lead`, una o dos frases. Cada tarjeta, paso o razón: un título y una frase.
- **Números como en el resto de ABN**: 12,5k · 2,4M · 8,6%, cada uno con su fuente y su fecha.
- **Citas textuales** solo si alguien las dijo o las escribió, tal cual.
- Si la skill `unslop` está instalada, pasale los titulares y los textos antes de armar.
