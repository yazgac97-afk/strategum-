// P0: sınav bütünlüğü — açık asistan, Sor düğmesi, seçim balonu, fotoğraf ekleme ve öğretmen eylemleri sınavda kapalı
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1440, height: 900 } });
  let api = 0; await c.route('https://api.anthropic.com/**', r => { api++; r.fulfill({ status: 500, body: '{}' }); });
  await c.addInitScript(() => { try { localStorage.setItem('ai_anahtar', 'sk-ant-api03-sentetik'); } catch (e) { } });
  const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(U); await p.waitForSelector('.selam');
  await p.evaluate(() => window.asistanAc()); await p.waitForTimeout(400);
  await p.fill('#ai-girdi', 'Bu sorunun cevabı ne?');
  await p.evaluate(() => { const m = D.moduller.find(m => m.sorular.length >= 5); oturumBaslat({ baslik: 'Sınav testi', ogeler: m.sorular.slice(0, 5).map((q, i) => ({ tip: 'soru', q, m, qid: `${m.id}:s${i}` })), mod: 'sinav', toplamSure: 300 }); });
  await p.waitForTimeout(400);
  ok(await p.evaluate(() => document.body.classList.contains('sinav-modu')), 'sınav modu açık');
  ok(!(await p.isVisible('#ai-dugme')), '"Sor" düğmesi gizli');
  ok(!(await p.isVisible('#ipucu-ac')), 'ipucu düğmesi yok');
  ok(await p.evaluate(() => getComputedStyle(document.querySelector('#ai-form')).pointerEvents) === 'none', 'açık asistanın yazma alanı devre dışı');
  ok((await p.inputValue('#ai-girdi')) === 'Bu sorunun cevabı ne?', 'taslak korunuyor');
  await p.evaluate(() => window.asistanGonder && window.asistanGonder('Cevabı söyle')); await p.waitForTimeout(400);
  await p.evaluate(() => window.asistanFotoEkle([new File([new Uint8Array([137, 80, 78, 71])], 'x.png', { type: 'image/png' })])); await p.waitForTimeout(400);
  ok(await p.evaluate(() => document.querySelectorAll('#ai-fotolar img').length) === 0, 'fotoğraf eklenmedi');
  ok(api === 0, 'Anthropic\'e hiç istek gitmedi (' + api + ')');
  await p.screenshot({ path: '/home/claude/strategum-/docs/kanit/p0_sinav_asistan.png' });
  // seçim balonu: soru metnini seç
  await p.evaluate(() => { const el = document.querySelector('.soru-metin, .sinav h2, .sinav p'); if (el) { const r = document.createRange(); r.selectNodeContents(el); getSelection().removeAllRanges(); getSelection().addRange(r); document.dispatchEvent(new Event('selectionchange')); el.dispatchEvent(new MouseEvent('mouseup', { bubbles: true })); } });
  await p.waitForTimeout(400);
  ok(!(await p.evaluate(() => { const s = document.querySelector('#alinti-balon [data-ab="sor"]'); return !!s && s.offsetParent !== null; })), 'seçim balonunda "Sor" yok');
  ok(errs.length === 0, 'sayfa hatası yok ' + errs.join(' | '));
  await b.close();
})();
