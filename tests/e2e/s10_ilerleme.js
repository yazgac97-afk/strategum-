const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage();
  const errs=[]; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://127.0.0.1:8765/#/istatistik'); await p.waitForSelector('.zayif-satir, .kart h3');
  // 1/1 ile 47/50 senaryosu: wilson sıralaması
  const sira = await p.evaluate(() => { const z=(d,n)=>{const z=1.96,p=d/n;return (p+z*z/(2*n)-z*Math.sqrt((p*(1-p)+z*z/(4*n))/n))/(1+z*z/n)}; return [z(1,1), z(47,50), z(0,1)]; });
  console.log('wilson 1/1, 47/50, 0/1:', sira.map(x=>x.toFixed(3)).join(' '), sira[0] < sira[1] ? 'ok 1/1 not above 47/50' : 'FAIL');
  console.log('rows', await p.locator('.zayif-satir').count(), (await p.textContent('.zayif-satir summary')).replace(/\s+/g,' '));
  await p.focus('.cubuk-grafik [role=listitem] >> nth=20'); await p.waitForTimeout(200);
  await p.screenshot({ path: '/home/claude/strategum-/docs/kanit/s10_ilerleme.png' });
  await p.click('.zayif-satir summary >> nth=0'); await p.waitForTimeout(200);
  console.log('kayit satiri', await p.locator('.zayif-satir[open] li').count());
  console.log('errs', errs); await b.close(); })();
