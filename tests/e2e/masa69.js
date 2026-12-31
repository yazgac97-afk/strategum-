// 6.9 Çalışma masası: çevrimdışı üreticiler, sahte AI ile bütün sekmeler, test koşucusu, kullanım günlüğü, seçim menüsü
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage();
  const hatalar = []; p.on('pageerror', (e) => hatalar.push(e.message));
  await p.goto(U); await p.waitForSelector('.bugun-oneri');
  const mid = await p.evaluate(() => D.moduller.find((m) => m.dersler.length >= 5 && m.sorular.length >= 4 && modulAcik(m)).id);

  // --- masa ana sayfası
  await p.evaluate(() => { location.hash = '#/masa'; }); await p.waitForSelector('.masa-liste');
  ok(await p.evaluate(() => document.querySelectorAll('.masa-satir').length > 0 && !!document.querySelector('#ana-nav a.aktif[data-r="masa"]')), 'masa ana sayfası modül modül listeler, kenar çubuğunda etkin');

  // --- modül sayfasında masa düğmesi
  await p.evaluate((mid) => { location.hash = `#/modul/${mid}/ogren`; }, mid); await p.waitForTimeout(400);
  ok(await p.isVisible('.masa-git'), 'modül sayfasında "Çalışma masası" düğmesi');
  await p.click('.masa-git'); await p.waitForSelector('.masa-ozet');

  // --- özet (AI'sız)
  const oz = await p.evaluate((mid) => ({ bolum: document.querySelectorAll('.masa-ozet section').length, ders: MOD[mid].dersler.length, halka: !!document.querySelector('.masa-ust .masa-halka'), sira: document.querySelector('.masa-siradaki b')?.textContent }), mid);
  ok(oz.bolum === oz.ders && oz.halka, `AI'sız özet: ${oz.bolum} bölüm = ${oz.ders} ders; ilerleme halkası var; sıradaki adım: ${oz.sira}`);
  await p.click('#oz-mod [data-v="ayrintili"]'); await p.waitForTimeout(150);
  const ay = await p.evaluate(() => document.querySelectorAll('.masa-cumle').length);
  await p.click('#oz-mod [data-v="kisa"]'); await p.waitForTimeout(150);
  const ks = await p.evaluate(() => document.querySelectorAll('.masa-cumle').length);
  ok(ay > ks, `uzunluk seçimi çalışır (ayrıntılı ${ay} > kısa ${ks} cümle)`);
  await p.click('.masa-cip'); await p.waitForSelector('.ders-cekmece.acik'); ok(true, 'ders çipi dersi çekmecede açar'); await p.keyboard.press('Escape');
  await p.click('#oz-mod [data-v="bolum"]'); await p.waitForTimeout(150);
  ok(await p.evaluate(() => document.querySelectorAll('.masa-ozet.bolum section ul li').length > 5), 'bölüm bölüm özet: her ders madde madde');
  await p.click('#oz-mod [data-v="kisa"]');
  await p.evaluate((mid) => { location.hash = `#/masa/${mid}/sayi`; }, mid); await p.waitForSelector('.masa-sayilar');
  const sy = await p.evaluate(() => ({ r: document.querySelectorAll('.masa-tablo tbody tr').length, l: document.querySelectorAll('.masa-liste-kutu').length }));
  ok(sy.r + sy.l > 0, `Sayılar sekmesi AI'sız: ${sy.r} sayı satırı, ${sy.l} liste`);
  await p.evaluate((mid) => { P.ayarlar.masa_test = { turler: ['ai_coktan', 'ai_acik'], sayi: 5, duzey: 'orta', kapsam: 'hepsi' }; location.hash = `#/masa/${mid}/test`; }, mid); await p.waitForSelector('#ts-basla');
  ok(await p.evaluate(() => [...document.querySelectorAll('.masa-turler input:checked')].map((x) => x.value).join(',') === 'hazir,bosluk,eslestir'), 'anahtar yokken yalnız AI türleri kayıtlıysa çevrimdışı türlere döner');
  await p.click('#ts-basla'); await p.waitForSelector('.masa-kos'); await p.click('.masa-kos [data-k="bitir"], .masa-kos button:has-text("Bitir")').catch(() => {});
  await p.evaluate((mid) => { location.hash = `#/masa/${mid}/ozet`; }, mid); await p.waitForSelector('.masa-ozet');

  // --- sahte AI
  await p.evaluate(() => {
    window.__ai = [];
    window.AI_ANAHTAR_VAR = () => true;
    window.AI_TEK = async ({ istem, is, json }) => {
      window.__ai.push({ is, istem: istem.slice(0, 200) });
      await new Promise((r) => setTimeout(r, 30));
      if (!json) return '**Ne gözlemlemeli**\n- Birinci [D1]\n- İkinci [D2]';
      if (/"bolumler"/.test(istem)) return { bolumler: [{ baslik: 'Genel', ders: [1, 2], cumleler: [{ m: 'Sahte özet cümlesi.', d: [1], tur: 'belge' }, { m: 'Bir çıkarım.', d: [2], tur: 'cikarim' }] }] };
      if (/"fikirler"/.test(istem)) return { fikirler: [{ fikir: 'Sahte fikir', dayanak: 'd', sonuc: 's', sinir: 'n', ders: [1] }] };
      if (/"kavramlar"/.test(istem)) return { kavramlar: [{ terim: 'Sahte terim', tanim: 'tanım', ornek: 'örnek', ders: [2] }] };
      if (/"ana_arguman"/.test(istem)) return { ana_arguman: 'Sahte argüman', ders: [1], en_guclu_hali: 'güçlü', dayanaklar: [{ m: 'dayanak', d: [1] }], itirazlar: ['itiraz'], gizli_varsayimlar: [{ varsayim: 'v', coker_ise: 'c' }], en_zayif_nokta: 'zayıf', kanit: 'kanıt yok' };
      if (/"sorular"/.test(istem)) return { sorular: [
        { tur: 'coktan', soru: 'AI sorusu 1?', secenekler: ['a', 'b', 'c', 'd'], dogru: 1, aciklama: 'çünkü', ders: 1 },
        { tur: 'dy', soru: 'AI ifade', dogru_mu: true, aciklama: 'evet', ders: 2 },
        { tur: 'coklu', soru: 'Hepsini seç', secenekler: ['x', 'y', 'z'], dogrular: [0, 2], aciklama: 'x ve z', ders: 1 },
        { tur: 'hata', soru: 'Kediler havlar.', hatali_kisim: 'havlar', dogrusu: 'miyavlar', aciklama: '', ders: 1 },
        { tur: 'acik', soru: 'Neden?', model_cevap: 'Çünkü böyle.', olcutler: ['neden'], aciklama: '', ders: 1 }] };
      if (/"degerlendirme"/.test(istem)) return { degerlendirme: [...istem.matchAll(/^#(\d+)$/gm)].map((x) => ({ no: +x[1], puan: 75, geri: 'iyi', eksik: 'örnek' })) };
      if (/"puan"/.test(istem)) return { puan: 82, guclu: ['net'], eksik: ['örnek yok'], yanlis: [], daha_iyi: 'Daha iyi anlatım.' };
      return {};
    };
  });
  await p.click('#oz-ai'); await p.waitForFunction(() => document.querySelector('.masa-ozet')?.textContent.includes('Sahte özet'));
  ok(await p.evaluate(() => !!document.querySelector('.masa-tur.cikarim') && document.querySelector('.masa-bilgi').textContent.includes('AI')), 'AI özeti: kaynak türü işaretleri ve model bilgisi');
  await p.click('#oz-ai'); await p.waitForFunction(() => !!document.querySelector('.masa-surum'));
  ok(await p.evaluate(() => /2\s*\/\s*2/.test(document.querySelector('.masa-surum').textContent)), 'yeniden özetleyince sürümler tutulur (2/2)');
  await p.click('#oz-mod [data-v="orta"]'); await p.click('#oz-mod [data-v="kisa"]');
  ok(await p.evaluate(() => document.querySelector('.masa-ozet').textContent.includes('Sahte özet')), 'sonuç cihazda saklanır (sekme değişince geri gelir)');

  for (const [s, sec, metin] of [['fikir', '#fk-ai', 'Sahte fikir'], ['kavram', '#kv-ai', 'Sahte terim'], ['arguman', '#ar-ai', 'Sahte argüman']]) {
    await p.evaluate(([mid, s]) => { location.hash = `#/masa/${mid}/${s}`; }, [mid, s]); await p.waitForSelector(sec);
    const once = await p.evaluate(() => document.getElementById('masa-govde').textContent.length);
    await p.click(sec); await p.waitForFunction((m) => document.getElementById('masa-govde').textContent.includes(m), metin);
    ok(true, `${s}: AI'sız görünüm (${once} karakter) → AI sonucu`);
  }
  await p.click('[data-sor]').catch(() => {});
  // uygula
  await p.evaluate((mid) => { location.hash = `#/masa/${mid}/uygula`; }, mid); await p.waitForSelector('#uy-git');
  await p.fill('#uy-metin', 'Yarın ilk toplantım var ve biri sürekli kollarını kavuşturuyor.'); await p.click('#uy-git');
  await p.waitForSelector('.masa-uygula-gecmis .masa-md li'); ok(await p.evaluate(() => !!document.querySelector('.masa-uygula-gecmis .masa-cip')), 'uygula: AI yanıtı biçimlenir, [D1] çipe dönüşür');

  // bana öğret (AI'sız kontrol + AI)
  await p.evaluate((mid) => { location.hash = `#/masa/${mid}/ogret`; }, mid); await p.waitForSelector('#og-metin');
  const yazi = await p.evaluate((mid) => { const d = MOD[mid].dersler[0]; return ((d.noktalar || []).slice(0, 2).join('. ') + '. ' + 'Bunu kendi cümlelerimle anlatıyorum ve biraz daha ayrıntı ekliyorum ki yeterli uzunlukta olsun.'); }, mid);
  await p.fill('#og-metin', yazi); await p.click('#og-kontrol'); await p.waitForSelector('.masa-ogret-sonuc');
  const og = await p.evaluate(() => ({ y: +document.querySelector('.masa-ogret-sonuc .masa-halka b').textContent, kayit: P.masa.anlatim.length }));
  ok(og.y > 0 && og.kayit >= 1, `bana öğret: kapsam %${og.y}, anlatım kaydedildi`);
  await p.click('#og-ai'); await p.waitForSelector('.masa-ogret-ai'); ok(await p.evaluate(() => document.querySelector('.masa-puan').textContent.includes('82')), 'bana öğret: AI değerlendirmesi ve puan');

  // test: AI'sız türler
  await p.evaluate((mid) => { location.hash = `#/masa/${mid}/test`; }, mid); await p.waitForSelector('#ts-basla');
  await p.evaluate(() => { document.querySelectorAll('.masa-turler input').forEach((x) => { x.checked = ['hazir', 'bosluk', 'eslestir', 'bumu'].includes(x.value); }); });
  await p.selectOption('#ts-sayi', '10'); await p.click('#ts-basla'); await p.waitForSelector('.masa-kos');
  let n = 0;
  while (n < 40 && await p.isVisible('.masa-kos')) {
    n++;
    const tur = await p.evaluate(() => { if (document.querySelector('.masa-kos .secenekler button.secenek:not([disabled])')) return 'btn'; if (document.querySelector('#k-girdi:not([disabled])')) return 'gap'; if (document.querySelector('[data-es]:not([disabled])')) return 'es'; if (document.querySelector('[data-k="ileri"]')) return 'ileri'; return '?'; });
    if (tur === 'btn') await p.click('.masa-kos .secenekler button.secenek >> nth=0');
    else if (tur === 'gap') { await p.fill('#k-girdi', 'deneme'); await p.click('[data-k="onay"]'); }
    else if (tur === 'es') { await p.evaluate(() => document.querySelectorAll('[data-es]').forEach((s, j) => { s.value = String(j); })); await p.click('[data-k="onay"]'); }
    if (await p.isVisible('[data-k="ileri"]')) await p.click('[data-k="ileri"]');
    await p.waitForTimeout(40);
  }
  await p.waitForSelector('.masa-sonuc');
  const ts = await p.evaluate((mid) => { const l = P.masa.testler.filter((x) => x.mid === mid); return { n: l.length, son: l[l.length - 1], gz: document.querySelectorAll('.masa-gz').length }; }, mid);
  ok(ts.n >= 1 && ts.son.toplam > 0 && ts.gz > 0, `AI'sız test bitti: ${ts.son.dogru}/${ts.son.toplam}, türler: ${Object.keys(ts.son.turler).join(', ')}`);
  ok(Object.keys(ts.son.turler).length >= 2, 'test birden çok soru türü karıştırdı');

  // test: AI türleri (açık uçlu sonda değerlendirilir)
  await p.click('#ms-yeni'); await p.waitForSelector('#ts-basla');
  await p.evaluate(() => { document.querySelectorAll('.masa-turler input').forEach((x) => { x.checked = ['ai_coktan', 'ai_dy', 'ai_coklu', 'ai_hata', 'ai_acik'].includes(x.value); }); });
  await p.selectOption('#ts-sayi', '5'); await p.click('#ts-basla'); await p.waitForSelector('.masa-kos');
  for (let k = 0; k < 12 && await p.isVisible('.masa-kos'); k++) {
    const d = await p.evaluate(() => ({ btn: !!document.querySelector('.masa-kos .secenekler button.secenek:not([disabled])'), cb: !!document.querySelector('.masa-kos .secenekler input[type=checkbox]:not([disabled])'), hata: !!document.querySelector('#k-hata:not([disabled])'), acik: !!document.querySelector('#k-acik:not([disabled])') }));
    if (d.btn) { const dy = await p.evaluate(() => /Doğru \/ yanlış/.test(document.querySelector('.masa-kos').innerText)); await p.click(`.masa-kos .secenekler button.secenek >> nth=${dy ? 0 : 1}`); }
    else if (d.cb) { await p.check('.masa-kos .secenekler input[value="0"]'); await p.check('.masa-kos .secenekler input[value="2"]'); await p.click('[data-k="onay"]'); }
    else if (d.hata) { await p.fill('#k-hata', 'havlar'); await p.fill('#k-dogru', 'miyavlar'); await p.click('[data-k="onay"]'); }
    else if (d.acik) { await p.fill('#k-acik', 'Çünkü böyle olur.'); await p.click('[data-k="onay"]'); continue; }
    if (await p.isVisible('[data-k="ileri"]')) await p.click('[data-k="ileri"]');
  }
  await p.waitForSelector('.masa-sonuc', { timeout: 5000 });
  const ai = await p.evaluate(() => ({ son: P.masa.testler[P.masa.testler.length - 1], acik: [...document.querySelectorAll('.masa-gz')].some((x) => x.textContent.includes('75/100')) }));
  ok(ai.son.dogru === 5 && ai.son.toplam === 5, `AI türleri doğru puanlandı (${ai.son.dogru}/${ai.son.toplam}: çoktan, D/Y, çoklu, hatayı bul, açık uçlu ≥60)`);
  ok(ai.acik, 'açık uçlu yanıt sonda AI ile değerlendirildi (75/100)');

  // uyarlanır düzey: doğru bildikçe sıradaki soru zorlaşır
  await p.evaluate(() => { window.__eski = window.AI_TEK; window.AI_TEK = async () => ({ sorular: [1, 1, 1, 2, 2, 2, 3, 3, 3].map((z, k) => ({ tur: 'coktan', soru: `Z${z}-${k}`, secenekler: ['a', 'b'], dogru: 0, aciklama: '', ders: 1, duzey: z })) }); });
  await p.click('#ms-yeni'); await p.waitForSelector('#ts-basla');
  await p.evaluate(() => { document.querySelectorAll('.masa-turler input').forEach((x) => { x.checked = x.value === 'ai_coktan'; }); });
  await p.selectOption('#ts-sayi', '5'); await p.selectOption('#ts-duzey', 'uyarlanir'); await p.click('#ts-basla'); await p.waitForSelector('.masa-kos');
  const sira = [];
  for (let k = 0; k < 3; k++) { sira.push(await p.evaluate(() => (document.querySelector('.masa-kos').innerText.match(/Z(\d)-/) || [])[1])); await p.click('.masa-kos .secenekler button.secenek >> nth=0'); await p.click('[data-k="ileri"]'); }
  ok(sira.join('') === '233', `uyarlanır: 2. düzeyden başlar, doğrularla 3'e çıkar (${sira.join('→')})`);
  await p.evaluate(() => { window.AI_TEK = window.__eski; });
  while (await p.isVisible('.masa-kos')) { await p.click('.masa-kos .secenekler button.secenek >> nth=0').catch(() => {}); if (await p.isVisible('[data-k="ileri"]')) await p.click('[data-k="ileri"]'); }
  await p.waitForSelector('.masa-sonuc');
  // geçmiş
  await p.evaluate((mid) => { location.hash = `#/masa/${mid}/gecmis`; }, mid); await p.waitForSelector('.masa-gecmis');
  ok(await p.evaluate(() => document.querySelectorAll('.masa-grafik i').length >= 2 && document.querySelectorAll('.masa-gecmis .masa-mini-liste').length >= 2), 'geçmiş: test grafiği, anlatımlar ve AI sonuçları');
  const md = await p.evaluate(async () => { let yaz = ''; const n = navigator.clipboard; try { Object.defineProperty(navigator, 'clipboard', { value: { writeText: async (x) => { yaz = x; } }, configurable: true }); } catch (e) {} document.getElementById('mg-kopya').click(); await new Promise((r) => setTimeout(r, 200)); return yaz; });
  ok(/^# /.test(md) && md.includes('Sahte özet') && md.includes('Sahte terim') && md.includes('## Geçmiş testler'), `Markdown dışa aktarma: ${md.split('\n').length} satır, özet + kavram + test geçmişi`);

  // --- gerçek AI_TEK yolu: sahte fetch ile kullanım günlüğü, maliyet ve aylık sınır
  const kg = await p.evaluate(async () => {
    localStorage.setItem('ai_anahtar', 'sk-ant-test');
    const asil = window.fetch;
    window.fetch = async (u, o) => (String(u).includes('api.anthropic.com/v1/messages') ? new Response(JSON.stringify({ content: [{ type: 'text', text: '{"a":1}' }], usage: { input_tokens: 1000, output_tokens: 500 } }), { status: 200, headers: { 'content-type': 'application/json' } }) : asil(u, o));
    P.ai_kullanim = { kayit: [], sinir: 0, kapali: false };
    // asistan.js'nin gerçek AI_TEK'i sahte AI tarafından ezildi; yeniden yüklemek yerine kullanım API'sini doğrudan dene
    const K = window.AI_KULLANIM; const usd = K.maliyet('claude-sonnet-5-5', { input_tokens: 1000, output_tokens: 500 });
    return { usd, haiku: K.maliyet('claude-haiku-5-5', { input_tokens: 200000, output_tokens: 1000 }), opus: K.maliyet('claude-opus-5-5', { input_tokens: 1e6, output_tokens: 0, server_tool_use: { web_search_requests: 1 } }) };
  });
  ok(Math.abs(kg.usd - 0.007) < 1e-9, `maliyet: Sonnet 1000/500 token = ${kg.usd} $ (2 $ + 10 $ / milyon)`);
  ok(Math.abs(kg.haiku - (0.1 + 0.0025)) < 1e-9 && Math.abs(kg.opus - 4.01) < 1e-9, `maliyet: Haiku uzun istem fiyatı ${kg.haiku} $, Opus + web araması ${kg.opus} $`);
  await p.goto(U + '#/bugun'); await p.reload(); await p.waitForSelector('.bugun-oneri');
  const gun = await p.evaluate(async () => {
    localStorage.setItem('ai_anahtar', 'sk-ant-test'); P.ai_kullanim = { kayit: [], sinir: 0, kapali: false };
    const asil = window.fetch;
    window.fetch = async (u, o) => (String(u).includes('api.anthropic.com/v1/messages') ? new Response(JSON.stringify({ content: [{ type: 'text', text: 'Merhaba {"x":2} son' }], usage: { input_tokens: 1000, output_tokens: 500 } }), { status: 200 }) : asil(u, o));
    const j = await AI_TEK({ sistem: 's', istem: 'i', json: true, model: 'claude-sonnet-5-5', is: 'Özet' });
    const kayit = P.ai_kullanim.kayit.slice();
    P.ai_kullanim.sinir = 0.001; let sinirHata = '';
    try { await AI_TEK({ sistem: 's', istem: 'i', model: 'claude-sonnet-5-5' }); } catch (e) { sinirHata = e.message; }
    P.ai_kullanim.sinir = 0; P.ai_kullanim.kapali = true; let kapaliHata = '';
    try { await AI_TEK({ sistem: 's', istem: 'i' }); } catch (e) { kapaliHata = e.message; }
    P.ai_kullanim = { kayit: [], sinir: 0, kapali: false }; localStorage.removeItem('ai_anahtar'); window.fetch = asil; kaydet(true);
    return { j, kayit, sinirHata, kapaliHata };
  });
  ok(gun.j.x === 2 && gun.kayit.length === 1 && gun.kayit[0].is === 'Özet' && Math.abs(gun.kayit[0].usd - 0.007) < 1e-9, 'AI_TEK: JSON ayıklar, isteği günlüğe yazar (iş, token, maliyet)');
  ok(/sınır/.test(gun.sinirHata), 'aylık sınır aşılınca istek gönderilmez: ' + gun.sinirHata.slice(0, 50));
  ok(/kapalı/i.test(gun.kapaliHata), '"AI kapalı" iken istek gönderilmez');

  // --- Ayarlar: AI kullanımı kartı
  await p.evaluate(() => { location.hash = '#/ayarlar'; }); await p.waitForSelector('#ai-kullanim');
  ok(await p.isVisible('#ak-sinir') && await p.isVisible('#ak-model') && await p.isVisible('#ak-kapali'), 'Ayarlar: AI kullanımı (aylık sınır, masa modeli, AI kapat)');

  // --- seçim menüsü: AI eylemleri
  await p.evaluate((mid) => { location.hash = `#/modul/${mid}/ogren`; }, mid); await p.waitForSelector('.ders .metin, .ders p');
  await p.evaluate(() => { window.__gonder = []; window.asistanGonder = (m) => window.__gonder.push(m); const el = document.querySelector('.ders p'); const r = document.createRange(); r.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.dispatchEvent(new MouseEvent('mouseup', { bubbles: true })); });
  await p.waitForSelector('#alinti-balon:not([hidden]) [data-ab="ai:acikla"]');
  await p.click('#alinti-balon [data-ab="ai:acikla"]');
  ok(await p.evaluate(() => window.__gonder.length === 1 && /açıkla/i.test(window.__gonder[0])), 'seçim menüsü: "Açıkla" seçili metni asistana gönderir');

  // --- telefon: masa sekmeleri ve test kurulumu sığar
  const t = await (await b.newContext({ viewport: { width: 412, height: 915 }, isMobile: true, hasTouch: true })).newPage();
  await t.goto(U + `#/masa/${mid}/test`); await t.waitForSelector('#ts-basla');
  const tel = await t.evaluate(() => ({ tasma: document.documentElement.scrollWidth - innerWidth, tur: document.querySelectorAll('.masa-turler label').length }));
  ok(tel.tasma <= 1 && tel.tur === 10, `telefonda yatay taşma yok (${tel.tasma}px), 10 soru türü`);
  ok(hatalar.length === 0, 'sayfa hatası yok ' + hatalar.join(' | '));
  await b.close();
})();
