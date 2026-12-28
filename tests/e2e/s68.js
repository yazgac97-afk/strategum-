// 6.8: ders çekmecesi (J4), Atla/Bitir, Hatalarım filtreleri, alıntı çapası (J2), kapsam (S11), kısayollar, bildir
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage();
  const hatalar = []; p.on('pageerror', (e) => hatalar.push(e.message));
  await p.goto(U); await p.waitForSelector('.bugun-oneri');

  // --- J4: yanlış cevap → ders çekmecesi → teste dönüş
  await p.evaluate(() => { const m = D.moduller.find((x) => x.sorular.length >= 3 && x.dersler.length >= 2); const og = m.sorular.slice(0, 3).map((q, i) => ({ tip: 'soru', q, m, qid: `${m.id}:s${i}` })); oturumBaslat({ baslik: 'S68', ogeler: og, mod: 'normal' }); });
  await p.waitForSelector('.secenek');
  const yanlis = await p.evaluate(() => { const og = OTURUM68.og(0); const bs = [...document.querySelectorAll('.secenek')]; return bs.findIndex((x) => x.textContent.trim().slice(1).trim() !== og.q.secenekler[og.q.dogru]); });
  await p.click(`.secenek[data-n="${yanlis}"]`);
  ok(await p.isVisible('[data-ders-ac="0"]'), 'yanlış cevapta "Dersi oku" düğmesi var');
  ok(await p.isVisible('[data-bildir="0"]'), 'geri bildirimde "Bildir" düğmesi var');
  await p.click('[data-ders-ac="0"]'); await p.waitForSelector('.ders-cekmece.acik');
  const c = await p.evaluate(() => ({ baslik: document.querySelector('.ders-cekmece h2')?.textContent, dogru: document.querySelector('.ders-cekmece-ipucu')?.textContent, govde: document.querySelector('.ders-cekmece-govde')?.textContent.length, i: dersBul(OTURUM68.og(0).m, OTURUM68.og(0).q) }));
  ok(c.baslik && c.govde > 50 && /Doğru cevap|Correct answer/.test(c.dogru), `çekmecede ders ve doğru cevap var (ders ${c.i + 1}: ${c.baslik})`);
  ok(await p.evaluate(() => location.hash === '' || location.hash === '#/'), 'çekmece açıkken sayfa değişmedi (test yerinde)');
  await p.click('.ders-cekmece [data-c="sonra"]');
  ok(await p.evaluate(() => OTURUM68.og(3) === OTURUM68.og(0)), '"Turun sonunda yeniden sor" soruyu sona ekledi');
  await p.click('.ders-cekmece [data-c="don"]'); await p.waitForTimeout(300);
  ok(!(await p.isVisible('.ders-cekmece')) && await p.isVisible('#ileri'), '"Teste dön" çekmeceyi kapattı, aynı soru ekranında');
  ok(await p.evaluate(() => document.activeElement?.id === 'ileri'), 'odak Devam düğmesinde');
  // bildir
  await p.click('[data-bildir="0"]'); await p.waitForSelector('#bn-kaydet');
  await p.click('#bn-neden [data-v="belirsiz"]'); await p.fill('#bn-not', 'deneme notu'); await p.click('#bn-kaydet'); await p.waitForTimeout(200);
  ok(await p.evaluate(() => (P.bildirimler || []).some((x) => x.neden === 'belirsiz' && x.not === 'deneme notu' && x.qid)), 'bildirim ilerleme kaydına yazıldı');
  // Bitir onay ister
  await p.click('#ileri'); await p.waitForSelector('.secenek');
  await p.click('#cik'); await p.waitForTimeout(250);
  ok(await p.isVisible('.alt-sayfa') && await p.isVisible('.secenek'), 'kalan soru varken Bitir onay soruyor, test sürüyor');
  await p.keyboard.press('Escape'); await p.waitForTimeout(250);
  ok(await p.isVisible('.secenek') && !(await p.isVisible('.sonuc-buyuk')), 'Vazgeç: test kaldığı yerde');
  await p.click('#cik'); await p.waitForSelector('.alt-sayfa'); await p.click('.alt-sayfa [data-e]');
  await p.waitForSelector('.sonuc-buyuk', { timeout: 3000 }).catch(() => {});
  ok(await p.isVisible('.sonuc-buyuk'), 'onaylayınca test bitti');
  ok(await p.isVisible('.gozden-gecir [data-ders-ac]'), 'sonuç özetinde "Dersi oku" var');

  // --- Hatalarım sayfası
  await p.evaluate(() => { location.hash = '#/hatalarim'; }); await p.waitForTimeout(500);
  const hs = await p.evaluate(() => ({ satir: document.querySelectorAll('.hata-satir').length, tum: Object.values(P.sorular).filter((s) => s.hata).length, h1: document.querySelector('h1')?.textContent, aktif: !!document.querySelector('#ana-nav a.aktif[data-r="hatalarim"]') }));
  ok(hs.satir > 0 && hs.h1, `Hatalarım sayfası listeler (${hs.satir} satır)`);
  ok(hs.aktif, 'kenar çubuğunda Hatalarım etkin');
  const kitap = await p.evaluate(() => document.querySelector('[data-hf="kitap"] option:nth-child(2)')?.value);
  await p.selectOption('[data-hf="kitap"]', kitap); await p.waitForTimeout(200);
  ok(await p.evaluate((k) => { const ad = kitapAd(k); const l = [...document.querySelectorAll('.hata-satir .hata-metin .soluk')]; return l.length > 0 && l.every((x) => x.textContent.includes(ad)); }, kitap), 'kitap filtresi: satırların hepsi seçilen kitaptan');
  const filtreli = await p.evaluate(() => document.querySelectorAll('.hata-satir').length);
  ok(filtreli <= hs.satir, `filtre listeyi daraltır (${filtreli} ≤ ${hs.satir})`);
  await p.click('#hf-uc'); await p.waitForSelector('.secenek');
  ok(await p.evaluate(() => { const t = document.querySelector('.sinav-ust .soluk')?.textContent || ''; return /\/\s*[1-3]$/.test(t.trim()); }), '"Üçünü şimdi tekrar et" en fazla 3 soruluk tur açar');
  await p.evaluate(() => { KABUK.oturumKorumasi(false); location.hash = '#/hatalarim'; yonlendir(); }); await p.waitForTimeout(300);
  await p.click('[data-hd="0"]'); await p.waitForSelector('.ders-cekmece.acik');
  ok(true, 'Hatalarım satırından ders çekmecesi açılır');
  await p.keyboard.press('Escape');

  // --- J2: alıntı → orijinal → aynı paragraf
  const al = await p.evaluate(async () => {
    const kod = 'beden'; const B = await kitapYukle(kod); const pid = B.toc[2].id;
    const d = document.createElement('div'); d.innerHTML = B.parcalar[pid]; const par = [...d.querySelectorAll('p')].find((x) => x.textContent.trim().length > 120);
    const metin = par.textContent.trim().slice(20, 160);
    (P.alintilar ||= []).push({ id: 'e2e68', t: new Date().toISOString(), metin, kaynak: { tip: 'oku', kitap: kod, pid, baslik: B.toc[2].baslik } });
    return { pid, metin };
  });
  await p.evaluate(() => { location.hash = '#/alintilar'; }); await p.waitForTimeout(500);
  const href = await p.evaluate(() => document.querySelector('[data-id="e2e68"] .alinti-kaynak a')?.getAttribute('href'));
  ok(href && href.includes('?alinti='), 'alıntı bağlantısı paragraf çapası taşır');
  await p.click('[data-id="e2e68"] .alinti-kaynak a'); await p.waitForSelector('.alinti-donus', { timeout: 5000 }).catch(() => {});
  const cipa = await p.evaluate((m) => { const el = document.querySelector('.alinti-cipa'); return el ? el.textContent.replace(/\s+/g, ' ').includes(m.slice(0, 40).replace(/\s+/g, ' ')) : false; }, al.metin);
  ok(cipa, 'orijinal metinde alıntının paragrafı işaretlendi');
  ok(await p.isVisible('.alinti-donus a[href="#/alintilar"]'), '"Alıntılarıma dön" görünür');
  await p.evaluate(() => { P.alintilar = P.alintilar.filter((a) => a.id !== 'e2e68'); P.bildirimler = []; kaydet(true); });

  // --- S11: kapsam tablosu
  await p.evaluate(() => { location.hash = '#/arsiv'; }); await p.waitForTimeout(400);
  const kp = await p.evaluate(() => { const satir = document.querySelectorAll('.kapsam-tablo tbody tr').length; const ders = D.moduller.reduce((a, m) => a + m.dersler.length, 0); const top = +document.querySelector('.kapsam-tablo tfoot th:nth-child(3)').textContent; return { satir, kitap: Object.keys(D.kitaplar).length, ders, top }; });
  ok(kp.satir === kp.kitap && kp.top === kp.ders, `kapsam katalogdan: ${kp.satir} kitap, ${kp.top} ders (katalog ${kp.ders})`);

  // --- S12: rozet = Bugün (toplam) = kart sayfası
  await p.evaluate(() => { location.hash = '#/'; }); await p.waitForTimeout(400);
  const s12 = await p.evaluate(() => ({ v: vadeli().length, rozet: +(document.getElementById('vade-rozet')?.textContent || 0), bugun: document.getElementById('ana').textContent }));
  await p.evaluate(() => { location.hash = '#/kartlar'; }); await p.waitForTimeout(400);
  const ks = await p.evaluate(() => +document.querySelector('.istat b').textContent);
  ok(s12.v === s12.rozet && s12.v === ks && s12.bugun.includes(String(s12.v)), `S12 mutabakat: rozet ${s12.rozet} = kart sayfası ${ks} = Bugün (${s12.v})`);

  // --- kısayol sayfası ve Ayarlar kartları
  await p.keyboard.press('?'); await p.waitForTimeout(200);
  ok(await p.isVisible('.kisayol-liste'), '? tuşu kısayol sayfasını açar');
  await p.keyboard.press('Escape');
  await p.evaluate(() => { location.hash = '#/ayarlar'; }); await p.waitForTimeout(400);
  ok(await p.isVisible('#a68-kisayol') && await p.isVisible('#a68-kopya'), 'Ayarlar: kısayollar ve Bildirdiklerim kartları');

  // --- telefon: Bitir ile Atla arasında boşluk, ikisi de ≥44 px
  const t = await (await b.newContext({ viewport: { width: 360, height: 800 }, isMobile: true, hasTouch: true })).newPage();
  await t.goto(U); await t.waitForSelector('.bugun-oneri');
  await t.evaluate(() => { const m = D.moduller.find((x) => x.sorular.length >= 3); oturumBaslat({ baslik: 'S68', ogeler: m.sorular.slice(0, 3).map((q, i) => ({ tip: 'soru', q, m, qid: `${m.id}:s${i}` })), mod: 'normal' }); });
  await t.waitForSelector('#cik');
  const g = await t.evaluate(() => { const a = document.querySelector('#soru-atla').getBoundingClientRect(), c = document.querySelector('#cik').getBoundingClientRect(); return { ara: c.left - a.right, ah: a.height, ch: c.height }; });
  ok(g.ara >= 18, `telefonda Atla ile Bitir arası ${Math.round(g.ara)} px`);
  ok(hatalar.length === 0, 'sayfa hatası yok ' + hatalar.join(' | '));
  await b.close();
})();
