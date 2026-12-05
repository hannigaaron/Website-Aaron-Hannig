// node gutschein.js — rendert gutschein/gutschein.html zu PDF (A4 quer) und PNG (3x)
const path = require('path');
const { start } = require('./lib');
(async () => {
  const out = path.resolve(__dirname, '..', 'gutschein');
  const b = await start();
  const p = await b.newPage({ viewport: { width: 1123, height: 794 }, deviceScaleFactor: 3 });
  await p.goto('http://localhost:8000/gutschein/gutschein.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const m = await p.evaluate(() => {
    const c = document.querySelector('.card').getBoundingClientRect();
    const g = s => { const r = document.querySelector(s).getBoundingClientRect(); return { l: Math.round(r.left - c.left), t: Math.round(r.top - c.top), r: Math.round(r.right - c.left), b: Math.round(r.bottom - c.top) }; };
    return { card: [Math.round(c.width), Math.round(c.height)], gift: g('.gift'), names: g('.names'), redeem: g('.redeem'), merry: g('.merry'), photo: g('.photo'), contact: g('.contact') };
  });
  console.log(JSON.stringify(m));
  await p.screenshot({ path: path.join(out, 'Weihnachtsgutschein-Personal-Coach-Aaron.png'), clip: { x: 0, y: 0, width: 1123, height: 794 } });
  await p.pdf({ path: path.join(out, 'Weihnachtsgutschein-Personal-Coach-Aaron.pdf'), width: '297mm', height: '210mm', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close();
})();
