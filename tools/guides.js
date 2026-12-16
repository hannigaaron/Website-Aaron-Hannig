// node guides.js [name]  — rendert guides/*.html zu PDF (A4) und prueft jede Seite:
// kein Inhalt ausserhalb der Seite, kein Text ueber Text, keine Fremdanfragen.
// Vorschaubilder (eine Seite pro Datei) landen in $SP oder im Temp-Ordner.
const path = require('path');
const fs = require('fs');
const os = require('os');
const { start } = require('./lib');

const DATEIEN = {
  'wenn-es-laenger-dauert': 'Guide-Wenn-es-laenger-dauert',
  'rezepte-und-snacks': 'Guide-Rezepte-und-Snacks',
  'wechseljahre': 'Guide-Wechseljahre',
  'weihnachten': 'Guide-Weihnachten',
};

(async () => {
  const nur = process.argv[2];
  const dir = path.resolve(__dirname, '..', 'guides');
  const vor = process.env.SP || os.tmpdir();
  const b = await start();
  let fehler = 0;
  for (const [src, out] of Object.entries(DATEIEN)) {
    if (nur && nur !== src) continue;
    const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1.5 });
    const fremd = [];
    p.on('request', r => { const u = r.url(); if (!u.startsWith('http://localhost') && !u.startsWith('data:')) fremd.push(u); });
    await p.goto(`http://localhost:8000/guides/${src}.html`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);

    const r = await p.evaluate(() => {
      const mm = 96 / 25.4, res = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const pr = pg.getBoundingClientRect(), body = pg.querySelector('.body');
        let unten = 0, rechts = 0;
        pg.querySelectorAll('.body *').forEach(e => {
          const r = e.getBoundingClientRect(); if (!r.width && !r.height) return;
          unten = Math.max(unten, r.bottom - pr.top); rechts = Math.max(rechts, r.right - pr.left);
        });
        const grenze = body ? (body.getBoundingClientRect().bottom - pr.top) : 0;
        // Ueberlappung: Text-Elemente gegeneinander
        const tx = [...pg.querySelectorAll('h1,h2,h3,p,li,.row>span,.tile,.note,.step,.recipe,.snack,.swap,.pair,td,th,.field')];
        const boxes = tx.filter(e => !tx.some(o => o !== e && e.contains(o))).map(e => ({ e, r: e.getBoundingClientRect() })).filter(x => x.r.width > 2 && x.r.height > 2);
        const treffer = [];
        for (let a = 0; a < boxes.length; a++) for (let c = a + 1; c < boxes.length; c++) {
          const A = boxes[a].r, B = boxes[c].r;
          const ox = Math.min(A.right, B.right) - Math.max(A.left, B.left), oy = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
          if (ox > 3 && oy > 3) treffer.push((boxes[a].e.textContent || '').trim().slice(0, 24) + ' × ' + (boxes[c].e.textContent || '').trim().slice(0, 24));
        }
        // Text, der aus seinem Kasten laeuft (z. B. zu schmale Spalte)
        pg.querySelectorAll('.body *').forEach(e => { if (e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0 && getComputedStyle(e).display !== 'inline' && getComputedStyle(e).overflow === 'visible' && e.children.length === 0) treffer.push('ueberlaeuft: ' + (e.textContent || '').trim().slice(0, 30)); });
        res.push({ seite: i + 1, freiMm: +((grenze - unten) / mm).toFixed(1), rechtsMm: +((pr.right - pr.left - rechts) / mm).toFixed(1), ueberlappung: treffer.slice(0, 3) });
      });
      return res;
    });
    const schlecht = r.filter(x => (x.seite > 1 && x.freiMm < 0) || x.rechtsMm < -0.5 || x.ueberlappung.length);
    console.log(`\n${src}: ${r.length} Seiten, ${fremd.length} Fremdanfragen`);
    r.forEach(x => console.log(`  S.${x.seite}  frei unten ${x.freiMm} mm  ${x.ueberlappung.length ? 'UEBERLAPPT: ' + x.ueberlappung.join(' | ') : ''}`));
    if (schlecht.length || fremd.length) fehler++;

    await p.pdf({ path: path.join(dir, out + '.pdf'), format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    const n = await p.$$('.page');
    for (let i = 0; i < n.length; i++) await n[i].screenshot({ path: path.join(vor, `${src}-${i + 1}.png`) });
    await p.close();
  }
  await b.close();
  process.exit(fehler ? 1 : 0);
})();
