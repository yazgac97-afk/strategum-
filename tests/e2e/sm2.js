// SM-2 eşlemesini sabitler (mevcut kurallar): Tekrar/Zor/İyi/Kolay → q = 1/3/4/5. Aynı gün ikinci takvim puanı yok.
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const p = await b.newPage(); await p.goto(U); await p.waitForSelector('.bugun-oneri');
  const r = await p.evaluate(() => {
    const kayit = P.kartlar; const xp = P.xp; const out = {};
    const dene = (ad, once, kalite) => { const id = 'test:' + ad; if (once) P.kartlar[id] = JSON.parse(JSON.stringify(once)); else delete P.kartlar[id];
      const sonuc = kartDegerlendir(id, kalite); out[ad] = { ...P.kartlar[id], yazildi: sonuc !== false }; delete P.kartlar[id]; };
    const dun = gunEkle(-1), gecen = gunEkle(-30);
    dene('yeni_iyi', null, 2); dene('yeni_kolay', null, 3); dene('yeni_tekrar', null, 0);
    dene('ikinci_iyi', { ef: 2.5, aralik: 1, tekrar: 1, sonraki: dun }, 2);
    dene('ikinci_kolay', { ef: 2.5, aralik: 1, tekrar: 1, sonraki: dun }, 3);
    dene('olgun_iyi', { ef: 2.5, aralik: 10, tekrar: 4, sonraki: dun }, 2);
    dene('gecikmis_iyi', { ef: 2.5, aralik: 10, tekrar: 4, sonraki: gecen }, 2);
    dene('zor', { ef: 2.5, aralik: 10, tekrar: 4, sonraki: dun }, 1);
    dene('unutuldu', { ef: 2.0, aralik: 30, tekrar: 6, sonraki: dun }, 0);
    dene('ayni_gun_ikinci', { ef: 2.5, aralik: 3, tekrar: 2, sonraki: gunEkle(3), son_deg: bugun() }, 2);
    // 6.8: bugün "Tekrar" denmiş kart turda yeniden geldi → ikinci cevap SM-2'ye ikinci puan yazmaz
    const t0 = { ef: 2.2, aralik: 0, tekrar: 0, sonraki: bugun(), son_deg: bugun() };
    const r1 = (() => { const id = 'test:tekrar_sonra_iyi'; P.kartlar[id] = { ...t0 }; const s = kartDegerlendir(id, 2); const d = { ...P.kartlar[id], sonuc: s }; delete P.kartlar[id]; return d; })();
    const r2 = (() => { const id = 'test:tekrar_sonra_tekrar'; P.kartlar[id] = { ...t0 }; const s = kartDegerlendir(id, 0); const d = { ...P.kartlar[id], sonuc: s }; delete P.kartlar[id]; return d; })();
    out.tekrar_sonra_iyi = r1; out.tekrar_sonra_tekrar = r2;
    P.xp = xp; return { out, bugun: bugun(), g1: gunEkle(1), g3: gunEkle(3), g4: gunEkle(4), g25: gunEkle(25) };
  });
  const o = r.out;
  ok(o.yeni_iyi.aralik === 1 && o.yeni_iyi.tekrar === 1 && o.yeni_iyi.sonraki === r.g1, 'yeni kart + İyi → 1 gün');
  ok(o.yeni_kolay.aralik === 1 && o.yeni_kolay.ef > 2.5, 'yeni kart + Kolay → 1 gün, ef artar (' + o.yeni_kolay.ef.toFixed(2) + ')');
  ok(o.yeni_tekrar.aralik === 0 && o.yeni_tekrar.sonraki === r.bugun, 'Tekrar → aynı gün yeniden vadeli (aralık 0)');
  ok(o.ikinci_iyi.aralik === 3 && o.ikinci_kolay.aralik === 4, 'ikinci tekrar: İyi 3 gün, Kolay 4 gün');
  ok(o.olgun_iyi.aralik === 25 && o.olgun_iyi.sonraki === r.g25, 'olgun kart (10 gün, ef 2.5) + İyi → 25 gün');
  ok(o.gecikmis_iyi.aralik === 25, 'gecikmiş kartta aralık gecikmeye göre büyümez (mevcut kural: 25 gün)');
  // Mevcut kural (klasik SM-2): Zor (q=3) olgun kartta aralığı kısaltmaz; yalnız ef düşer. Bulgu olarak deftere yazıldı, değiştirilmedi.
  ok(o.zor.tekrar === 5 && o.zor.aralik === 25 && Math.abs(o.zor.ef - 2.36) < 1e-9, 'Zor (q=3) olgun kartta: aralık 25 gün (İyi ile aynı), ef 2.50 → 2.36');
  ok(o.unutuldu.tekrar === 0 && o.unutuldu.aralik === 0 && o.unutuldu.ef === 2.0, 'unutulan kart: sıfırlanır, ef değişmez');
  ok(o.ayni_gun_ikinci.yazildi === false && o.ayni_gun_ikinci.aralik === 3, 'aynı gün ikinci takvim puanı yazılmaz');
  ok(o.tekrar_sonra_iyi.sonuc === 'adim' && o.tekrar_sonra_iyi.ef === 2.2 && o.tekrar_sonra_iyi.tekrar === 0 && o.tekrar_sonra_iyi.sonraki === r.g1, 'Tekrar → turda yeniden → İyi: takvime ikinci puan yok, ef/tekrar aynı, yarına alınır');
  ok(o.tekrar_sonra_tekrar.sonuc === 'adim' && o.tekrar_sonra_tekrar.sonraki === r.bugun && o.tekrar_sonra_tekrar.ef === 2.2, 'Tekrar → turda yeniden → yine Tekrar: bugün kalır, ef değişmez');
  await b.close();
})();
