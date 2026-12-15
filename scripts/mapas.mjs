// Genera sistema/mapas.json de la skill presentacion-abn: el mapamundi y el mapa de América, ya proyectados a SVG.
// Solo hace falta correrlo si cambian los mapas. Necesita una carpeta con d3-geo, topojson-client y world-atlas instalados:
//
//   mkdir /tmp/mapas && cd /tmp/mapas && npm install d3-geo@3 topojson-client@3 world-atlas@2
//   node scripts/mapas.mjs /tmp/mapas plugins/abn/skills/presentacion-abn/sistema/mapas.json
//
// Los países son los de Natural Earth 1:110m (dominio público), en el countries-110m.json de world-atlas.
// - mundo: proyección Equal Earth, sin la Antártida.
// - america: Mercator, cortado en el borde norte de Estados Unidos, sin Canadá.
// Cada país lleva su código ISO de dos letras, su nombre en español y el centro de su parte más grande,
// que es donde armar.py pone el punto del país activo.
import { readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";

const [carpetaArg, salida] = process.argv.slice(2);
const carpeta = carpetaArg && resolve(carpetaArg);
if (!carpeta || !salida) {
  console.error("Uso: node scripts/mapas.mjs <carpeta con node_modules> <salida.json>");
  process.exit(2);
}
const require = createRequire(join(carpeta, "package.json"));
const { geoEqualEarth, geoMercator, geoPath, geoArea } = require("d3-geo");
const { feature } = require("topojson-client");

const topo = JSON.parse(readFileSync(require.resolve("world-atlas/countries-110m.json"), "utf8"));
const paises = feature(topo, topo.objects.countries).features;

// nombre en inglés de world-atlas -> ISO de dos letras. Primero los que Intl no reconoce por su nombre abreviado.
const A_MANO = {
  "United States of America": "US", "Dem. Rep. Congo": "CD", "Congo": "CG", "Central African Rep.": "CF", "Dominican Rep.": "DO",
  "Bosnia and Herz.": "BA", "S. Sudan": "SS", "W. Sahara": "EH", "Fr. S. Antarctic Lands": "TF", "N. Cyprus": "CY",
  "Falkland Is.": "FK", "Solomon Is.": "SB", "eSwatini": "SZ", "Macedonia": "MK", "Côte d'Ivoire": "CI", "Eq. Guinea": "GQ",
  "Timor-Leste": "TL", "Czechia": "CZ", "Myanmar": "MM", "Bahamas": "BS", "Gambia": "GM", "Kosovo": "XK", "Somaliland": "SO",
  "Palestine": "PS", "Taiwan": "TW", "North Korea": "KP", "South Korea": "KR", "Laos": "LA", "Vietnam": "VN", "Russia": "RU",
  "Syria": "SY", "Iran": "IR", "Moldova": "MD", "Tanzania": "TZ", "Bolivia": "BO", "Venezuela": "VE", "Brunei": "BN",
  "Turkey": "TR", "Puerto Rico": "PR", "Greenland": "GL", "New Caledonia": "NC", "Trinidad and Tobago": "TT",
};
const en = new Intl.DisplayNames(["en"], { type: "region" });
const es = new Intl.DisplayNames(["es"], { type: "region" });
const porNombre = {};
// códigos reservados, de grupos o de países que ya no existen: Intl los nombra igual que a uno vigente
const NO_PAIS = new Set(["UK", "FX", "EU", "EZ", "UN", "QO", "XA", "XB", "ZZ", "AN", "BU", "CS", "CT", "DD", "DY", "FQ", "HV", "JT", "MI",
  "NH", "NQ", "NT", "PC", "PU", "PZ", "RH", "SU", "TP", "VD", "WK", "YD", "YU", "ZR"]);
for (let i = 65; i <= 90; i++) for (let j = 65; j <= 90; j++) {
  const c = String.fromCharCode(i, j);
  try { const n = en.of(c); if (n && n !== c && !NO_PAIS.has(c)) porNombre[n] = c; } catch { /* código sin nombre */ }
}
const NOMBRE_ES = { XK: "Kosovo", US: "Estados Unidos" };
const iso = (f) => A_MANO[f.properties.name] || porNombre[f.properties.name];
const faltan = paises.filter((f) => !iso(f)).map((f) => f.properties.name);
if (faltan.length) {
  console.error("Sin código ISO:", faltan.join(", "), "— sumalos a A_MANO");
  process.exit(1);
}

function parteMayor(f) {
  if (f.geometry.type !== "MultiPolygon") return f;
  let mejor = null, area = -1;
  for (const coords of f.geometry.coordinates) {
    const p = { type: "Feature", geometry: { type: "Polygon", coordinates: coords } };
    const a = geoArea(p);
    if (a > area) { area = a; mejor = p; }
  }
  return mejor;
}

const r = (n) => Math.round(n * 10) / 10;
function formas(lista, proy) {
  const path = geoPath(proy);
  const porIso = new Map();
  for (const f of lista) {
    const d = path(f);
    if (!d) continue;
    const [cx, cy] = path.centroid(parteMayor(f));
    const c = iso(f);
    // un decimal alcanza a esta escala y achica el archivo
    const forma = { iso: c, nombre: NOMBRE_ES[c] || es.of(c), d: d.replace(/\d+\.\d+/g, (x) => String(r(+x))), cx: r(cx), cy: r(cy) };
    const antes = porIso.get(c);
    // Chipre del Norte y Somalilandia van con Chipre y Somalia: un solo país, con el punto en la parte más grande
    if (antes) {
      const grande = geoArea(f) > antes.area ? forma : antes;
      porIso.set(c, { ...grande, d: antes.d + forma.d, area: Math.max(antes.area, geoArea(f)) });
    } else porIso.set(c, { ...forma, area: geoArea(f) });
  }
  return [...porIso.values()].map(({ area, ...f }) => f);
}

// mundo, sin la Antártida
const MW = 1400;
const mundoLista = paises.filter((f) => f.properties.name !== "Antarctica");
const fc = { type: "FeatureCollection", features: mundoLista };
const pm = geoEqualEarth().fitWidth(MW - 8, fc);
const [[, y0], [, y1]] = geoPath(pm).bounds(fc);
const MH = Math.ceil(y1 - y0 + 8);
pm.translate([pm.translate()[0] + 4, pm.translate()[1] - y0 + 4]);

// América: de Estados Unidos a Tierra del Fuego
const AMERICA = new Set(["US", "MX", "GT", "BZ", "HN", "SV", "NI", "CR", "PA", "CO", "VE", "GY", "SR", "BR", "EC", "PE", "BO", "PY",
  "CL", "AR", "UY", "CU", "JM", "HT", "DO", "PR", "TT", "BS", "FK"]);
const AW = 560, AH = 780;
const marco = { type: "MultiPoint", coordinates: [[-125, 49.5], [-33, 49.5], [-125, -56], [-33, -56]] };
const pa = geoMercator().fitExtent([[6, 6], [AW - 6, AH - 6]], marco).clipExtent([[0, 0], [AW, AH]]);

const out = {
  fuente: "Natural Earth 1:110m (dominio público), countries-110m.json de world-atlas@2",
  mundo: { w: MW, h: MH, formas: formas(mundoLista, pm) },
  america: { w: AW, h: AH, formas: formas(paises.filter((f) => AMERICA.has(iso(f))), pa) },
};
writeFileSync(salida, JSON.stringify(out) + "\n");
console.log("ok", salida, "| mundo", out.mundo.formas.length, "países,", MW, "×", MH, "| américa", out.america.formas.length, "países");
