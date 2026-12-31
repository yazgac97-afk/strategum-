// 7.0: gezinme düzeltmeleri, okuyucu (kendini yokla, hatırla, okuma çubuğu, süreler), kart tekrarı ekleri, ilerleme takvimi
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage();
  const hatalar = []; p.on('pageerror', (e) => hatalar.push(e.message)); p.on('dialog', (d) => d.accept());
  await p.goto(U); await p.waitForSelector('.bugun-oneri');
  const git = async (h) => { await p.evaluate((h) => { location.hash = h; }, h); await p.waitForTimeout(450); };

  // --- gezinme
  await git('#/test'); await git('#/kartlar');
  ok(await p.evaluate(() => document.querySelector('#ust-yol').innerText.trim() === 'Kart tekrarı'), 'konum izi: önceki sayfanın adı kalmıyor (Kart tekrarı)');
  await git('#/istatistik');
  ok(await p.evaluate(() => document.querySelector('#ust-yol').innerText.trim() === 'İlerleme'), 'konum izi: İlerleme');
  await git('#/modul/bd01/ogren'); await git('#/test');
  ok(await p.evaluate(() => { const y = document.getElementById('yan'), a = y.querySelector('a.aktif[data-r="test"]'); if (!a) return false; const yr = y.getBoundingClientRect(), r = a.getBoundingClientRect(); return r.top >= yr.top && r.bottom <= yr.bottom; }), 'kitaptan çıkınca kenar çubuğunda etkin menü öğesi görünür');
  await git('#/kutuphane');
  ok(await p.evaluate(() => { const s = document.querySelector('.kitap-kart svg.halka'); return s && getComputedStyle(s).backgroundImage === 'none' && s.getBoundingClientRect().width > 30; }), 'kitap kartı halkası: kenar çubuğu stili bulaşmıyor');

  // --- okuyucu
  await git('#/modul/bd01/ogren');
  const ok1 = await p.evaluate(() => ({ sure: document.querySelectorAll('.ders-icindekiler .ok-sure').length, ders: MOD.bd01.dersler.length, yokla: document.querySelectorAll('[data-yokla]').length, hat: document.querySelectorAll('[data-hatirla]').length }));
  ok(ok1.sure === ok1.ders, `içindekilerde her derse okuma süresi (${ok1.sure})`);
  ok(ok1.yokla > 0 && ok1.hat > 0, `ders sonlarında "Kendini yokla" (${ok1.yokla}) ve "Hatırla" (${ok1.hat})`);
  await p.evaluate(() => window.scrollTo(0, 1500)); await p.waitForTimeout(150);
  ok(await p.evaluate(() => { const c = document.getElementById('okuma-cubugu'); return !c.hidden && parseFloat(c.firstChild.style.width) > 0; }), 'okuma çubuğu kaydırınca ilerler');
  const once = await p.evaluate(() => JSON.stringify(P.sorular));
  await p.click('[data-yokla] >> nth=0');
  const kutu = p.locator('.yokla-kutu:not([hidden])');
  let adim = 0;
  while (adim++ < 5 && await kutu.locator('[data-x]').count()) {
    await kutu.locator('[data-x] >> nth=0').click(); await kutu.locator('[data-y="ileri"]').click();
  }
  ok(await kutu.locator('.yokla-son').count() === 1, 'kendini yokla: sorular biter, sonuç gösterilir');
  ok(await p.evaluate((o) => JSON.stringify(P.sorular) !== o, once), 'kendini yokla cevapları soru kayıtlarına yazılır (Hatalarım / isabet)');
  await kutu.locator('[data-y="kapat"]').click();
  await p.click('[data-hatirla] >> nth=0');
  const h = p.locator('.yokla-kutu:not([hidden])');
  await h.locator('.hatirla-bosluk').click();
  ok(await h.locator('mark').count() === 1 && await h.locator('[data-y="1"]').isVisible(), 'hatırla: boşluğa dokununca kelime açılır, kendin puanlarsın');
  for (let i = 0; i < 12 && !(await h.locator('.yokla-son').count()); i++) { if (await h.locator('.hatirla-bosluk').count()) await h.locator('.hatirla-bosluk').click(); else await h.locator('[data-y="1"]').click(); }
  ok(await h.locator('.yokla-son').count() === 1, 'hatırla turu biter');

  // --- kart tekrarı
  await git('#/kartlar');
  const k = await p.evaluate(() => ({ gun: document.querySelectorAll('.k70-gun').length, dag: document.querySelectorAll('.k70-lejant li').length, satir: document.querySelectorAll('.k70-kitap tbody:not([hidden]) tr').length, gizli: document.querySelectorAll('.k70-bos tr').length, zor: document.querySelectorAll('.k70-liste li').length }));
  ok(k.gun === 14 && k.dag === 4, '14 günlük takvim ve 4 kart durumu');
  ok(k.satir > 0 && k.gizli > 0, `kitap kitap: ${k.satir} başlanmış kitap, ${k.gizli} gizli`);
  await p.click('#k70-tum'); ok(await p.evaluate(() => !document.querySelector('.k70-bos').hidden), 'başlanmamış kitaplar düğmeyle açılır');
  const bugunVade = await p.evaluate(() => { const g = bugun(); return Object.values(P.kartlar).filter((d) => d.sonraki <= g).length; });
  ok(await p.evaluate(() => +document.querySelector('.k70-gun b').textContent || 0) === bugunVade, `takvimde bugün = vadesi gelen (${bugunVade})`);
  await p.fill('#k70-ara', 'gülümseme'); await p.waitForTimeout(300);
  const ar = await p.evaluate(() => ({ n: document.querySelectorAll('.k70-kart').length, hepsi: [...document.querySelectorAll('.k70-kart')].every((d) => /gülümse|gulumse/i.test(d.textContent)) }));
  ok(ar.n > 0 && ar.hepsi, `kart tarayıcı arama: ${ar.n} kart, hepsi eşleşiyor`);
  await p.selectOption('#k70-durum', 'vade'); await p.fill('#k70-ara', ''); await p.waitForTimeout(250);
  ok(await p.evaluate(() => /\d/.test(document.querySelector('#k70-sonuc .soluk').textContent)), 'kart tarayıcı durum süzgeci');
  const takvimOnce = await p.evaluate(() => JSON.stringify(P.kartlar));
  await p.click('#k70-bunlar'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !document.querySelector('.k70')), 'tarayıcı sonuçlarıyla kart oturumu açılır');
  ok(await p.evaluate((o) => JSON.stringify(P.kartlar) === o, takvimOnce), 'serbest oturum takvime yazmaz');
  await p.goto(U + '#/kartlar'); await p.reload(); await p.waitForSelector('[data-k70-kitap]');
  await p.click('[data-k70-kitap] >> nth=0'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !document.querySelector('.k70')), 'kitap satırındaki "Çalış" o kitabın vadeli kartlarını açar');

  // --- ilerleme
  await p.goto(U + '#/istatistik'); await p.reload(); await p.waitForSelector('.i70');
  const i = await p.evaluate(() => ({ hucre: document.querySelectorAll('.i70-izgara i').length, dolu: document.querySelectorAll('.i70-izgara i.s1, .i70-izgara i.s2, .i70-izgara i.s3, .i70-izgara i.s4').length, gun: Object.values(P.gunler).filter((v) => v > 0).length, kitap: document.querySelectorAll('.i70-kitap li').length, kat: document.querySelectorAll('details.i70-ayrinti').length, acik: document.querySelectorAll('details.i70-ayrinti[open]').length }));
  ok(i.hucre === 182, 'çalışma takvimi: 26 hafta × 7 gün');
  ok(i.dolu > 0 && i.dolu <= i.gun, `takvimde XP olan günler boyalı (${i.dolu})`);
  ok(i.kitap === 28, 'kitap kitap ilerleme: 28 kitap');
  ok(i.kat === 28 && i.acik === 0, 'modül tabloları kitap kitap katlanmış (sayfa kısaldı)');
  ok(await p.evaluate(() => document.documentElement.scrollHeight) < 9000, 'İlerleme sayfası kısa: ' + await p.evaluate(() => document.documentElement.scrollHeight) + ' px');

  // --- telefon
  const t = await (await b.newContext({ viewport: { width: 412, height: 915 }, isMobile: true, hasTouch: true })).newPage();
  t.on('pageerror', (e) => hatalar.push('tel: ' + e.message));
  await t.goto(U + '#/kartlar'); await t.waitForTimeout(900);
  ok(await t.evaluate(() => { const b = document.querySelector('.k70-bos'); return !b || getComputedStyle(b).display === 'none'; }), 'telefonda başlanmamış kitaplar gizli kalır');
  for (const hh of ['#/kartlar', '#/istatistik', '#/modul/bd01/ogren']) {
    await t.goto(U + hh); await t.waitForTimeout(900);
    ok(await t.evaluate(() => document.documentElement.scrollWidth - innerWidth) <= 1, `telefonda yatay taşma yok: ${hh}`);
  }
  ok(hatalar.length === 0, 'sayfa hatası yok ' + hatalar.join(' | '));
  await b.close();
})();
