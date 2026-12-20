// J2: "temel cizgi" ile "temel çizgi" aynı hedefleri aynı sırada verir; vurgu özgün metinde; dönüşte sorgu/satır/kaydırma korunur.
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(U + '#/ara'); await p.waitForSelector('#ara');
  const sonuc = async (q) => { await p.fill('#ara', q); await p.waitForTimeout(250); return p.$$eval('.ara-sonuc a[data-i]', as => as.map(a => a.getAttribute('href'))); };
  const a1 = await sonuc('temel çizgi'), a2 = await sonuc('temel cizgi'), a3 = await sonuc('TEMEL ÇİZGİ');
  ok(a1.length > 0 && JSON.stringify(a1) === JSON.stringify(a2) && JSON.stringify(a1) === JSON.stringify(a3), `aynı sonuçlar aynı sırada (${a1.length})`);
  const mark = await p.$$eval('.ara-sonuc mark', ms => ms.slice(0, 3).map(m => m.textContent));
  ok(mark.length && mark.every(m => /temel çizgi/i.test(m.toLocaleLowerCase('tr'))), 'vurgu özgün metinde: ' + mark.join(' | '));
  const i1 = await sonuc('ışık'), i2 = await sonuc('isik'), i3 = await sonuc('IŞIK');
  ok(JSON.stringify(i1) === JSON.stringify(i2) && JSON.stringify(i1) === JSON.stringify(i3), `I/ı/İ/i katlaması (${i1.length})`);
  await sonuc('temel cizgi');
  await p.evaluate(() => window.scrollTo(0, 600)); await p.waitForTimeout(100);
  const hedef = await p.$('.ara-sonuc a[data-i="3"]'); const href = await hedef.getAttribute('href');
  await hedef.click(); await p.waitForTimeout(500);
  ok(p.url().includes(href.split('?')[0]), 'sonuç derse götürdü');
  await p.goBack(); await p.waitForSelector('#ara'); await p.waitForTimeout(300);
  ok((await p.inputValue('#ara')) === 'temel cizgi', 'Geri: sorgu korundu');
  ok(await p.evaluate(() => document.activeElement && document.activeElement.dataset.i === '3'), 'Geri: seçili satır odakta');
  ok(Math.abs(await p.evaluate(() => scrollY) - 600) < 40, 'Geri: kaydırma korundu (' + await p.evaluate(() => scrollY) + ')');
  // komut paleti (Ctrl+K)
  await p.keyboard.press('Control+k'); await p.waitForTimeout(300);
  const palet = async (q) => { await p.keyboard.press('Control+a'); await p.keyboard.type(q); await p.waitForTimeout(300); return p.$$eval('#palet-liste [data-i], .palet-sonuc, #palet li, .palet li', xs => xs.map(x => x.textContent.trim()).slice(0, 8)); };
  const k1 = await palet('temel çizgi'), k2 = await palet('temel cizgi');
  ok(k1.length > 0 && JSON.stringify(k1) === JSON.stringify(k2), `palet: aynı ilk sonuçlar (${k1.length})`);
  ok(errs.length === 0, 'sayfa hatası yok ' + errs.join(' | '));
  await b.close();
})();
