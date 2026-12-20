// P1 · S01/S02/J1: Bugün'de tek öneri, tur ile toplam ayrı, kararlı kuyruk, kaldığı karttan devam.
// İzole sunucu + sentetik profil (188 vadeli kart). Çalıştırmadan önce profil sıfırlanır.
const { chromium } = require('playwright');
const fs = require('fs');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const VERI = process.env.VERI || '/home/claude/izole_a/veri/ilerleme.json';
const KANIT = '/home/claude/strategum-/docs/kanit/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  fs.copyFileSync('/home/claude/strategum-/tests/sentetik_ilerleme.json', VERI);
  const b = await chromium.launch();
  for (const [ad, vp, mob] of [['pc', { width: 1440, height: 900 }, false], ['tel', { width: 360, height: 800 }, true]]) {
    fs.copyFileSync('/home/claude/strategum-/tests/sentetik_ilerleme.json', VERI);
    const c = await b.newContext({ viewport: vp, isMobile: mob, hasTouch: mob, deviceScaleFactor: mob ? 3 : 1 });
    const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(U); await p.waitForSelector('.bugun-oneri');
    const due0 = await p.evaluate(() => vadeli().length);
    const h = await p.textContent('#oneri-baslik'); const m = await p.textContent('.bugun-oneri p');
    ok(/^12 kartla başla · yaklaşık 4 dk$/.test(h.trim()), `[${ad}] öneri başlığı: "${h.trim()}"`);
    ok(m.includes(`Bugün ${due0} kartın tekrarı var. Bu turda 12`), `[${ad}] toplam (${due0}) ile tur (12) ayrı yazıyor`);
    ok(await p.locator('.bugun-oneri .dugme.ana').count() === 1 && await p.locator('main .dugme.ana, #icerik .dugme.ana').count() <= 2, `[${ad}] üst bölümde tek ana eylem`);
    const href1 = await p.getAttribute('.plan-adim >> nth=0', 'href'); const hrefO = await p.getAttribute('#oneri-dugme', 'href');
    ok(href1 === hrefO, `[${ad}] planın ilk satırı ile ana düğme aynı kuyruğu açıyor (${hrefO})`);
    const ilk12 = await p.evaluate(() => P.gunluk_tur.ids.slice());
    // ana düğmeye bas → kart turu; ekran boyutunda birincil eylem görünür mü
    const kutu = await p.locator('#oneri-dugme').boundingBox(); ok(kutu && kutu.y + kutu.height <= vp.height, `[${ad}] ana eylem ilk ekranda görünüyor`);
    await p.screenshot({ path: KANIT + `s01_bugun_${ad}.png` });
    await p.click('#oneri-dugme'); await p.waitForSelector('.flash');
    const sira = [];
    for (let k = 0; k < 10; k++) {
      sira.push(await p.evaluate(() => document.querySelector('.flash-yuz span').textContent));
      await p.keyboard.press('Space'); await p.waitForSelector('#deg [data-q]'); await p.keyboard.press('3'); await p.waitForTimeout(60);
    }
    // 11. kartı çevir ve sayfayı yenile: aynı kart açık yüzle gelmeli
    const kart11 = await p.evaluate(() => document.querySelector('.flash-yuz span').textContent);
    await p.keyboard.press('Space'); await p.waitForTimeout(500);
    await p.reload(); await p.waitForSelector('.flash');
    const k11b = await p.evaluate(() => document.querySelector('.flash-yuz span').textContent);
    ok(k11b === kart11 && await p.evaluate(() => document.querySelector('.flash').classList.contains('cevrik')), `[${ad}] yenilemeden sonra aynı kart, açık yüzüyle`);
    ok((await p.textContent('.sinav .satir .soluk')).includes('turda kalan 2'), `[${ad}] turda kalan 2`);
    await p.goto(U + '#/'); await p.waitForSelector('.bugun-oneri');
    const m2 = await p.textContent('.bugun-oneri p');
    ok(m2.includes(`Bugün ${due0 - 10} kartın tekrarı var`) && m2.includes('10 tamam, 2 kaldı'), `[${ad}] 10 karttan sonra: turda 2, genelde ${due0 - 10} ("${m2.trim()}")`);
    ok((await p.textContent('#oneri-baslik')).trim().startsWith('2 kartla devam et'), `[${ad}] öneri "2 kartla devam et"`);
    // süreyi değiştir: tamamlananlar korunur, yalnız kalan plan değişir
    await p.selectOption('#plan-sure', '10'); await p.waitForTimeout(200);
    const ids10 = await p.evaluate(() => P.gunluk_tur.ids.slice());
    ok(JSON.stringify(ids10.slice(0, 10)) === JSON.stringify(ilk12.slice(0, 10)), `[${ad}] süre değişince tamamlanan 10 kart turda kaldı`);
    await p.selectOption('#plan-sure', '20'); await p.waitForTimeout(200);
    ok(JSON.stringify(await p.evaluate(() => P.gunluk_tur.ids.slice())) === JSON.stringify(ilk12), `[${ad}] süreye geri dönünce aynı 12 kart, aynı sıra`);
    // dil değişimi kuyruğu değiştirmez
    await p.evaluate(() => DIL.ayarla({ arayuz: 'en' })); await p.goto(U + '#/'); await p.waitForSelector('.bugun-oneri'); await p.waitForTimeout(300);
    ok(JSON.stringify(await p.evaluate(() => P.gunluk_tur.ids.slice())) === JSON.stringify(ilk12), `[${ad}] EN arayüzde aynı kuyruk`);
    await p.screenshot({ path: KANIT + `s02_bugun_en_${ad}.png` });
    const enH = (await p.textContent('#oneri-baslik')).trim(); ok(/^Continue with 2 cards/.test(enH), `[${ad}] EN başlık: "${enH}"`);
    await p.evaluate(() => DIL.ayarla({ arayuz: 'tr' }));
    // turu bitir: özet takvime yazılanı ve genel kalanı ayırır
    await p.goto(U + '#/kartlar/tur'); await p.waitForSelector('.flash');
    for (let k = 0; k < 2; k++) { await p.keyboard.press('Space'); await p.waitForSelector('#deg [data-q]'); await p.keyboard.press('4'); await p.waitForTimeout(60); }
    const oz = await p.textContent('.sinav .kart');
    ok(oz.includes('Takvime yazılan: 2') && oz.includes(`genel listede hâlâ vadesi gelen: ${due0 - 12}`), `[${ad}] özet: takvime yazılan 2, genel kalan ${due0 - 12}`);
    await p.goto(U + '#/'); await p.waitForSelector('.bugun-oneri');
    ok(await p.locator('.plan-adim[data-tur="kart"].bitti').count() === 1, `[${ad}] plan satırı "bu tur tamam"`);
    ok(!(await p.getAttribute('#oneri-dugme', 'href')).includes('kartlar'), `[${ad}] öneri sıradaki adıma geçti (${await p.getAttribute('#oneri-dugme', 'href')})`);
    ok(errs.length === 0, `[${ad}] sayfa hatası yok ` + errs.join(' | '));
    await c.close();
  }
  await b.close();
})();
