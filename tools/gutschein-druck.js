// node gutschein-druck.js — A4 hochkant mit zwei ausschneidbaren Gutscheinen (Schnittmarken)
const path = require('path');
const { start } = require('./lib');
(async () => {
  const out = path.resolve(__dirname, '..', 'gutschein');
  const b = await start();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('http://localhost:8000/gutschein/gutschein-druck.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const m = await p.evaluate(() => {
    const mm = 96 / 25.4;
    return [...document.querySelectorAll('.slot')].map((s, i) => {
      const c = s.querySelector('.card').getBoundingClientRect(), o = s.getBoundingClientRect();
      const q = sel => { const r = s.querySelector(sel).getBoundingClientRect(); return { t: +((r.top - o.top) / mm).toFixed(1), b: +((r.bottom - o.top) / mm).toFixed(1), r: +((r.right - o.left) / mm).toFixed(1) }; };
      const fonts = [...s.querySelectorAll('*')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())).map(e => parseFloat(getComputedStyle(e).fontSize) * 0.62626 * 0.75);
      return { slot: i, cardMm: [+(c.width / mm).toFixed(1), +(c.height / mm).toFixed(1)], names: q('.names'), redeem: q('.redeem'), gift: q('.gift'), kleinsteSchriftPt: +Math.min(...fonts).toFixed(2) };
    });
  });
  console.log(JSON.stringify(m));
  await p.pdf({ path: path.join(out, 'Gutschein-zum-Ausschneiden-A4.pdf'), format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await p.screenshot({ path: path.join(process.env.SP || require('os').tmpdir(), 'vorschau-druck.png'), fullPage: false });
  await b.close();
})();
