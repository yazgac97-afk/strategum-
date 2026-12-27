// P1 · S03/S04: asistan açıkken soru, şıklar ve Kontrol erişilebilir; "Sor" içeriğin üstünde yüzmez.
const { chromium } = require('playwright');
const fs = require('fs');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const VERI = process.env.VERI || '/home/claude/izole_a/veri/ilerleme.json';
const KANIT = '/home/claude/strategum-/docs/kanit/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
// görünür ve kapatılmamış: merkez ve iç köşeler hedefin kendisine (ya da çocuğuna) denk gelmeli
const vurulabilir = (p, sel) => p.$$eval(sel, (els) => els.map((el) => {
  el.scrollIntoView({ block: 'center' }); const r = el.getBoundingClientRect(); if (!r.width) return false;
  const nok = [[r.left + r.width / 2, r.top + r.height / 2], [r.left + 4, r.top + 4], [r.right - 4, r.bottom - 4]];
  return nok.every(([x, y]) => { const e = document.elementFromPoint(x, y); return e && (e === el || el.contains(e)); });
}));
(async () => {
  fs.copyFileSync('/home/claude/strategum-/tests/sentetik_ilerleme.json', VERI);
  const b = await chromium.launch();
  const olcekler = [['1440x900', 1440, 900, 1], ['1366x768', 1366, 768, 1], ['1280x720', 1280, 720, 1], ['1920@125%', 1536, 864, 1.25], ['1920@150%', 1280, 720, 1.5], ['1280@150%', 853, 533, 1.5], ['fold-884', 884, 1104, 2.5]];
  for (const [ad, w, h, dsf] of olcekler) {
    const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: dsf });
    const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(U + '#/kavram/gozlem-cikarim/uygula'); await p.waitForSelector('.kv-secenek');
    await p.click('.kv-secenek[data-sec="1"]');
    // asistanı aç (kenar çubuğu ya da öğretmen eylemi)
    await p.evaluate(() => window.asistanAc()); await p.waitForTimeout(400);
    const mod = await p.evaluate(() => document.body.classList.contains('ai-dok') ? 'dok' : document.body.classList.contains('ai-tam') ? 'tam' : 'yuzen');
    if (mod === 'dok') {
      const v = await vurulabilir(p, '.kv-secenek, #kv-o-kontrol');
      ok(v.length >= 5 && v.every(Boolean), `[${ad}] yan sütun: ${v.length} şık + Kontrol kapatılmamış`);
      const gen = await p.evaluate(() => document.querySelector('.kv-govde').getBoundingClientRect().width);
      ok(gen >= 440, `[${ad}] soru sütunu ${Math.round(gen)} px`);
    } else {
      ok(mod === 'tam', `[${ad}] yer yok → tam ekran pencere (${mod})`);
      ok(await p.evaluate(() => document.getElementById('uygulama').inert), `[${ad}] arkadaki kontroller etkisiz (inert)`);
    }
    await p.screenshot({ path: KANIT + `s03_asistan_${ad.replace(/[@%]/g, '_')}.png` });
    // kapat: seçim ve odak geri gelir
    await p.fill('#ai-girdi', 'taslak metin');
    await p.click('#ai-kapat'); await p.waitForTimeout(200);
    ok(await p.evaluate(() => document.querySelector('.kv-secenek[data-sec="1"]').classList.contains('isaretli')), `[${ad}] kapatınca seçilen şık yerinde`);
    ok(!(await p.evaluate(() => document.getElementById('uygulama').inert)), `[${ad}] kapatınca arka plan yeniden etkin`);
    await p.evaluate(() => window.asistanAc()); await p.waitForTimeout(200);
    ok((await p.inputValue('#ai-girdi')) === 'taslak metin', `[${ad}] taslak korundu`);
    await p.click('#ai-kapat');
    // S04: yüzen "Sor" yok; kenar çubuğunda kalıcı giriş var
    for (const r of ['#/arsiv', '#/alintilar', '#/istatistik', '#/atlas']) {
      await p.goto(U + r); await p.waitForTimeout(250);
      ok(!(await p.isVisible('#ai-dugme')), `[${ad}] ${r}: içeriğin üstünde yüzen "Sor" yok`);
    }
    // 6.7: kalıcı giriş Trader Math üst çubuğundaki turuncu AI düğmesi (telefonda alt çubuğun ortası)
    ok(await p.isVisible('#ust-ai') || await p.isVisible('#alt-nav [data-alt="ai"]'), `[${ad}] üst çubukta (ya da alt çubukta) kalıcı asistan girişi`);
    await p.click(await p.isVisible('#ust-ai') ? '#ust-ai' : '#alt-nav [data-alt="ai"]'); await p.waitForTimeout(250);
    ok(await p.isVisible('#ai-panel'), `[${ad}] AI düğmesi asistanı açıyor`);
    ok(errs.length === 0, `[${ad}] sayfa hatası yok ` + errs.join(' | '));
    await c.close();
  }
  await b.close();
})();
