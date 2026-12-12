// Fa les captures de pantalla per a la presentació oral (diapositives de
// reserva de la demostració). Obre la web local en un Chrome sense
// finestra, hi marca una col·lecció d'exemple amb els botons de la mateixa
// web i desa les imatges a presentacio/captures/, en format 16:9
// (1920 × 1080). Cal tenir el servidor local engegat (port 8000).
//   node tools/captures_presentacio.mjs
import { spawn } from "node:child_process";
import { mkdirSync, mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const URL_WEB = "http://localhost:8000/app/";
const SORTIDA = "presentacio/captures";
const PORT = 9445;
const SET = "sv3pt5"; // 151: la més coneguda pel públic
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

mkdirSync(SORTIDA, { recursive: true });
const perfil = mkdtempSync(join(tmpdir(), "pokedanex-presentacio-"));
const chrome = spawn(CHROME, [
  "--headless=new", "--remote-debugging-port=" + PORT, "--lang=ca",
  "--user-data-dir=" + perfil, "--no-first-run", "--hide-scrollbars", "about:blank",
]);

let ws, seq = 0;
const pendents = new Map();
function cdp(method, params = {}) {
  const id = ++seq;
  ws.send(JSON.stringify({ id, method, params }));
  return new Promise((ok, ko) => pendents.set(id, { ok, ko }));
}
async function js(expr) {
  const r = await cdp("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(expr.slice(0, 80) + " -> " + r.exceptionDetails.text);
  return r.result.value;
}
async function pantalla(width, height, mobile) {
  await cdp("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: mobile ? 2 : 1.5, mobile });
  await cdp("Emulation.setTouchEmulationEnabled", { enabled: mobile });
}
// Espera que les imatges que es veuen a la pantalla hagin acabat de carregar
async function imatges() {
  for (let i = 0; i < 60; i++) {
    const falten = await js(`[...document.images].filter(im => { const r = im.getBoundingClientRect();
      return r.width > 0 && r.bottom > 0 && r.top < innerHeight && !(im.complete && im.naturalWidth > 0); }).length`);
    if (!falten) break;
    await espera(250);
  }
  await espera(700);
}
async function desa(nom) {
  await imatges();
  const r = await cdp("Page.captureScreenshot", { format: "jpeg", quality: 90 });
  writeFileSync(join(SORTIDA, nom + ".jpg"), Buffer.from(r.data, "base64"));
  console.log("desada", nom);
}
async function carrega() {
  await cdp("Page.navigate", { url: URL_WEB });
  for (let i = 0; i < 60; i++) {
    await espera(250);
    if (await js("document.querySelectorAll('#graella > article').length") > 0) break;
  }
  await espera(400);
}
const sotaCapcalera = (sel) => js(`(() => {
  const cap = document.querySelector('header');
  const fixa = cap && ['sticky', 'fixed'].includes(getComputedStyle(cap).position);
  const alt = fixa ? cap.getBoundingClientRect().height : 0;
  scrollTo(0, document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect().top + scrollY - alt - 12);
})()`);
const clic = (sel) => js(`document.querySelector(${JSON.stringify(sel)}).click()`);
const tria = (sel, valor) => js(`(() => { const s = document.querySelector(${JSON.stringify(sel)});
  s.value = ${JSON.stringify(valor)}; s.dispatchEvent(new Event('change', { bubbles: true })); })()`);
const escriu = (sel, text) => js(`(() => { const c = document.querySelector(${JSON.stringify(sel)});
  c.value = ${JSON.stringify(text)}; c.dispatchEvent(new Event('input', { bubbles: true })); })()`);

try {
  let desti;
  for (let i = 0; i < 40 && !desti; i++) {
    await espera(250);
    try {
      const llista = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
      desti = llista.find((t) => t.type === "page");
    } catch { /* Chrome encara s'està obrint */ }
  }
  ws = new WebSocket(desti.webSocketDebuggerUrl);
  await new Promise((r) => (ws.onopen = r));
  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    const p = pendents.get(m.id);
    if (!p) return;
    pendents.delete(m.id);
    m.error ? p.ko(new Error(m.error.message)) : p.ok(m.result);
  };
  await cdp("Page.enable");
  await pantalla(1280, 720, false);

  // Expansió 151, en català i amb el tema fosc
  await carrega();
  await js(`localStorage.setItem('pokedanex.activeSet', '${SET}')`);
  await carrega();
  await tria("#selector-idioma", "ca");
  await clic('#commutador-tema button[data-tema="fosc"]');

  // Col·lecció d'exemple: el «+» de dues de cada tres cartes de les 60
  // primeres, i algunes amb dues còpies
  const marcades = await js(`(() => { let n = 0;
    [...document.querySelectorAll('#graella > article')].slice(0, 60).forEach((a, i) => {
      if (i % 3 === 2) return;
      const mes = a.querySelector('.variant-fila .boto-comptador:last-child');
      mes.click(); if (i % 7 === 0) mes.click(); n++; });
    return n; })()`);
  console.log("cartes marcades:", marcades);
  await carrega();

  // 1. La pantalla d'inici: capçalera, estadístiques i primeres cartes
  await desa("01-inici");

  // 2. Les cartes, amb les que es tenen i les que falten
  await sotaCapcalera("#graella");
  await desa("02-graella");

  // 3. Una carta oberta: preu i botons per dir quantes se'n tenen
  await clic("#graella > article:nth-child(4) .carta-imatge");
  await espera(600);
  await desa("03-carta");
  await clic("#zoom-tancar");

  // 4. Les estadístiques: valor de la col·lecció i què costa completar-la
  await js("scrollTo(0, 0)");
  if (await js("document.querySelector('#estad-cos').offsetHeight === 0")) await clic("#estad-capcalera");
  await sotaCapcalera("#panell-estad");
  await desa("04-estadistiques");

  // 5. La vista d'àlbum
  await clic('#commutador-vista button[data-vista="album"]');
  await espera(900);
  await sotaCapcalera("#album");
  await desa("05-album");
  await clic('#commutador-vista button[data-vista="graella"]');
  await js("scrollTo(0, 0)");

  // 6. El panell per canviar d'expansió
  await clic("#boto-expansions");
  await espera(800);
  await desa("06-expansions");
  await clic("#expansions-tancar");

  // 7. El cercador, que també busca a les altres expansions
  await escriu("#cercador", "pikachu");
  for (let i = 0; i < 40; i++) {
    await espera(250);
    if (await js("document.querySelectorAll('#cerca-global-llista > *').length") > 0) break;
  }
  await desa("07-cerca");
  await sotaCapcalera("#cerca-global");
  await desa("07b-cerca-altres-expansions");
  await escriu("#cercador", "");
  await js("scrollTo(0, 0)");

  // 8. El tema clar
  await clic('#commutador-tema button[data-tema="clar"]');
  await espera(500);
  await desa("08-tema-clar");
  await clic('#commutador-tema button[data-tema="fosc"]');

  // 9 i 10. La mateixa web en una pantalla de mòbil
  await pantalla(390, 844, true);
  await carrega();
  await desa("09-mobil");
  await clic("#graella > article:nth-child(4) .carta-imatge");
  await espera(600);
  await desa("10-mobil-carta");
} finally {
  try { ws?.close(); } catch {}
  chrome.kill();
}
