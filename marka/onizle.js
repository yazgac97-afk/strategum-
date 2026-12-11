const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 900 } });
  const f = (n) => fs.readFileSync('svg/' + n, 'utf8');
  await p.setContent(`<body style="margin:0;background:#191D24;display:flex;flex-wrap:wrap;gap:24px;padding:24px;align-items:center">
   <div style="background:#0B0D10;padding:20px">${f('strategum-yatay.svg')}</div>
   <div style="background:#F2F1EE;padding:20px">${f('strategum-yatay-acik.svg')}</div>
   <div style="width:200px">${f('strategum-ikon-koyu.svg').replace('width="512" height="512"','width="200" height="200"')}</div>
   <div style="width:200px">${f('strategum-ikon-acik.svg').replace('width="512" height="512"','width="200" height="200"')}</div>
   ${[96,48,32,24,16].map(s=>`<div>${f('strategum-ikon-koyu.svg').replace('width="512" height="512"',`width="${s}" height="${s}"`)}</div>`).join('')}
   <div style="background:#0B0D10;padding:10px">${f('strategum-dikey.svg').replace(/width="(\d+)" height="(\d+)"/, (m,w,h)=>`width="${w*0.6}" height="${h*0.6}"`)}</div>
   <div style="background:#3a3a3a;border-radius:50%;width:160px;height:160px;overflow:hidden">${f('android-on-plan.svg').replace('<svg ','<svg style="background:#0B0D10" ').replace('width="512" height="512"','width="160" height="160"')}</div>
  </body>`);
  await p.screenshot({ path: 'onizleme.png', fullPage: true }); await b.close(); })();
