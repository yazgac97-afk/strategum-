const { chromium } = require('playwright'); const fs = require('fs');
const isler = [
  ['strategum-ikon-koyu.svg', [16,24,32,48,64,128,192,256,512,1024], 'ikon'], ['strategum-ikon-koyu.svg', [48,72,96,144,192], 'android-mipmap'],
  ['android-on-plan.svg', [108,162,216,324,432], 'android-on'],
  ['android-tekrenk.svg', [108,162,216,324,432], 'android-tekrenk'],
  ['strategum-isaret.svg', [512], 'isaret'],
];
(async () => { const b = await chromium.launch(); const p = await b.newPage(); fs.mkdirSync('png', { recursive: true });
  for (const [dosya, boylar, ad] of isler) { const s = fs.readFileSync('svg/' + dosya, 'utf8');
    for (const n of boylar) { await p.setViewportSize({ width: n, height: n });
      await p.setContent(`<html><body style="margin:0;background:transparent">${s.replace(/width="512" height="512"/, `width="${n}" height="${n}"`)}</body></html>`);
      await p.screenshot({ path: `png/${ad}-${n}.png`, omitBackground: true, clip: { x: 0, y: 0, width: n, height: n } }); } }
  for (const [dosya, w] of [['strategum-yatay.svg', 1200], ['strategum-yatay-acik.svg', 1200], ['strategum-dikey.svg', 900]]) { const s = fs.readFileSync('svg/' + dosya, 'utf8');
    const m = /viewBox="0 0 (\d+) (\d+)"/.exec(s); const h = Math.round(w * m[2] / m[1]); await p.setViewportSize({ width: w, height: h });
    await p.setContent(`<html><body style="margin:0">${s.replace(/width="\d+" height="\d+"/, `width="${w}" height="${h}"`)}</body></html>`);
    await p.screenshot({ path: 'png/' + dosya.replace('.svg', '.png'), omitBackground: true }); }
  await b.close(); })();
