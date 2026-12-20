// P0: normal kayıt, iki pencere çakışması, kayıt hatası görünürlüğü. İzole sunucu: tests/izole.sh
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1280, height: 800 } });
  const errs = []; c.on('page', p => p.on('pageerror', e => errs.push(e.message)));
  const A = await c.newPage(); await A.goto(U); await A.waitForSelector('.selam');
  const B = await c.newPage(); await B.goto(U); await B.waitForSelector('.selam');
  const xp = async () => (await (await fetch(U + 'api/ilerleme')).json()).xp;
  const x0 = await xp();
  await A.evaluate(() => { xpEkle(7); kaydet(true); }); await A.waitForTimeout(600);
  ok(await xp() === x0 + 7, 'A penceresi kaydetti (xp +7)');
  await B.evaluate(() => { xpEkle(3); kaydet(true); }); await B.waitForTimeout(600);
  ok(await xp() === x0 + 7, 'B eski sürüme dayandığı için A\'nın kaydını ezmedi');
  ok(await B.isVisible('#kayit-uyari'), 'B çakışma uyarısını gösteriyor');
  await B.screenshot({ path: '/home/claude/strategum_kanit/p0_cakisma.png' });
  await B.evaluate(() => { xpEkle(1); kaydet(true); }); await B.waitForTimeout(500);
  ok(await xp() === x0 + 7, 'çakışma sürerken B otomatik kaydetmiyor');
  B.once('dialog', d => d.accept());
  await B.click('#kayit-uyari [data-k="zorla"]'); await B.waitForTimeout(700);
  ok(await xp() === x0 + 4, 'kullanıcı onayıyla B\'nin ilerlemesi yazıldı');
  ok(!(await B.isVisible('#kayit-uyari')), 'uyarı kapandı');
  // A artık eski: yeniden yükle seçeneği
  await A.evaluate(() => { xpEkle(2); kaydet(true); }); await A.waitForTimeout(600);
  ok(await A.isVisible('#kayit-uyari'), 'A çakışmayı fark etti');
  await Promise.all([A.waitForNavigation(), A.click('#kayit-uyari [data-k="yukle"]')]); await A.waitForSelector('.selam');
  ok((await A.evaluate(() => P.xp)) === x0 + 4, 'A yeniden yükleyince güncel ilerlemeyi aldı');
  // kayıt hatası: ağ kesik
  await A.route('**/api/ilerleme', r => r.request().method() === 'POST' ? r.abort() : r.continue());
  await A.evaluate(() => { xpEkle(1); kaydet(true); }); await A.waitForTimeout(500);
  ok(await A.isVisible('#kayit-uyari'), 'kayıt hatası kalıcı uyarı olarak görünüyor');
  await A.unroute('**/api/ilerleme');
  await A.click('#kayit-uyari [data-k="tekrar"]'); await A.waitForTimeout(600);
  ok(await xp() === x0 + 5 && !(await A.isVisible('#kayit-uyari')), 'Yeniden dene kaydetti, uyarı kalktı');
  // geri al: test sonrası sentetik profil xp'yi eski hâline getir
  await A.evaluate((x) => { P.xp = x; kaydet(true); }, x0); await A.waitForTimeout(400);
  ok(errs.length === 0, 'sayfa hatası yok ' + errs.join(' | '));
  await b.close();
})();
