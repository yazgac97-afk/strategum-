// P1 · S05/S06/S07/J3: doğru cevap bir kez + adlı ileri düğmesi; telefonda beş adımın hepsi görünür;
// sınıflandırmada yarım seçimler yenileme/tema/katlama sonrası korunur; sonuç bir kez yazılır.
const { chromium } = require('playwright');
const fs = require('fs');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const VERI = process.env.VERI || '/home/claude/izole_a/veri/ilerleme.json';
const KANIT = '/home/claude/strategum-/docs/kanit/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  fs.copyFileSync('/home/claude/strategum-/tests/sentetik_ilerleme.json', VERI);
  const b = await chromium.launch();
  // ---------- telefon 360×800 ----------
  let c = await b.newContext({ viewport: { width: 360, height: 800 }, isMobile: true, hasTouch: true, deviceScaleFactor: 3 });
  let p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(U + '#/kavram/gozlem-cikarim/uygula'); await p.waitForSelector('.kv-secenek');
  const adim = await p.$$eval('.kv-mobil-adim button', bs => bs.map(b => { const r = b.getBoundingClientRect(); return [b.textContent.trim(), r.left, r.right, r.height, getComputedStyle(b).display]; }));
  ok(adim.length === 5 && adim.every(([, l, r, h]) => l >= 0 && r <= 360 && h >= 44), 'telefonda 5 adımın hepsi ekranda ve en az 44 px: ' + adim.map(a => a[0]).join(' | '));
  ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'yatay taşma yok');
  ok((await p.textContent('.kv-adim-ust .soluk.kucuk')).includes('kalan ~'), 'ders süresi ile kalan süre ayrı: ' + (await p.textContent('.kv-adim-ust .soluk.kucuk')).trim());
  ok(!(await p.isVisible('text=1–4 ya da A–D')), 'dokunmatikte klavye ipucu yok');
  await p.tap('.kv-secenek[data-sec="0"]'); await p.tap('#kv-o-kontrol'); await p.waitForSelector('.kv-geri');
  const geri = await p.textContent('.kv-geri');
  ok(!geri.includes('Senin seçimin') && !geri.includes('Beklenen') && (geri.match(/Cevabın/g) || []).length === 1, 'doğru cevap bir kez gösteriliyor');
  ok(await p.locator('#kv-o-tekrar').count() === 0, 'doğru cevapta "Yeniden dene" yok');
  ok((await p.textContent('#kv-o-ileri')).trim().startsWith('İkinci örneğe geç'), 'ileri düğmesi hedefini söylüyor: ' + (await p.textContent('#kv-o-ileri')).trim());
  await p.screenshot({ path: KANIT + 's05_uygula_tel.png', fullPage: false });
  await p.evaluate(() => document.querySelector('.kv-geri').scrollIntoView({ block: 'start' })); await p.screenshot({ path: KANIT + 's05_uygula_geri_tel.png' });
  await c.close();
  // ---------- J3: sınıflandırma yarım seçimler (Fold iç ekran ↔ kapak) ----------
  fs.copyFileSync('/home/claude/strategum-/tests/sentetik_ilerleme.json', VERI);
  c = await b.newContext({ viewport: { width: 884, height: 1104 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2.5 });
  p = await c.newPage(); p.on('pageerror', e => errs.push(e.message));
  await p.goto(U + '#/'); await p.waitForSelector('.bugun-oneri');
  await p.evaluate(() => { const kv = kvp('gozlem-cikarim'); kv.konum.ayirt = 6; if (!kv.baslangic) kv.baslangic = bugun(); kaydet(true); });
  await p.waitForTimeout(400);
  await p.goto(U + '#/kavram/gozlem-cikarim/ayirt'); await p.waitForSelector('.kv-sinif');
  const dogru = { m1: 'gozlem', m2: 'cikarim', m3: 'gozlem', m4: 'bilinmiyor', m5: 'cikarim' };
  for (const m of ['m1', 'm2', 'm3']) await p.tap(`[data-madde="${m}"][data-v="${dogru[m]}"]`);
  // ipucu bir kez
  await p.tap('[data-ipucu]');
  // katla (884 → 412), tema değiştir, yenile, aç (412 → 884)
  await p.setViewportSize({ width: 412, height: 915 }); await p.waitForTimeout(200);
  await p.evaluate(() => { P.ayarlar.tema = 'ase-beyaz'; temaUygula(); kaydet(true); }); await p.waitForTimeout(300);
  await p.reload(); await p.waitForSelector('.kv-sinif');
  await p.setViewportSize({ width: 884, height: 1104 }); await p.waitForTimeout(200);
  const secili = await p.$$eval('.kv-sinif button.aktif', bs => bs.map(b => b.dataset.madde + '=' + b.dataset.v));
  ok(JSON.stringify(secili) === JSON.stringify(['m1=gozlem', 'm2=cikarim', 'm3=gozlem']), 'katlama + tema + yenilemeden sonra ilk üç seçim korundu: ' + secili.join(','));
  ok((await p.textContent('[data-ipucu]')).includes('1/'), 'kullanılan ipucu korundu');
  await p.screenshot({ path: KANIT + 'j3_siniflandir_fold.png' });
  // yarım soru varken başka adıma geçiş onay ister
  let soruldu = false; p.once('dialog', d => { soruldu = true; d.dismiss(); });
  await p.tap('.kv-mobil-adim [data-adim="uygula"], .kv-dizin [data-adim="uygula"]').catch(() => {});
  await p.waitForTimeout(300);
  ok(soruldu && p.url().endsWith('/ayirt'), 'yarım soruyla adım değiştirmek onay istedi, vazgeçince yerinde kaldı');
  for (const m of ['m4', 'm5']) await p.tap(`[data-madde="${m}"][data-v="${dogru[m]}"]`);
  await p.tap('#kv-o-kontrol'); await p.waitForSelector('.kv-geri');
  const k1 = await p.evaluate(() => JSON.stringify(P.kavramlar['gozlem-cikarim'].kanit['s-muzakere']));
  await p.evaluate(() => (typeof ilerlemeSunucuyaYaz === 'function' ? ilerlemeSunucuyaYaz() : null)); await p.waitForTimeout(300); await p.reload(); await p.waitForSelector('.kv-sinif'); await p.waitForTimeout(300);
  const k2 = await p.evaluate(() => P.kavramlar['gozlem-cikarim'].kanit['s-muzakere']);
  ok(k2 && k2.d + k2.y === 1 && k2.tur === 'ipuclu', 'beş satır tek alıştırma olarak bir kez, "ipuçlu" yazıldı: ' + k1);
  ok(errs.length === 0, 'sayfa hatası yok ' + errs.join(' | '));
  await c.close(); await b.close();
})();
