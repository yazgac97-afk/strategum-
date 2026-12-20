// J5 / S09: fotoğrafla sorma — sahte taşıma (gerçek API'ye istek yok), sentetik görsel.
const { chromium } = require('playwright');
const U = process.env.URL || 'http://127.0.0.1:8765/';
const FOTO = '/home/claude/strategum-/tests/fixtures/kollar_sentetik.jpg';
const KANIT = '/home/claude/strategum-/docs/kanit/';
const ok = (k, m) => { if (!k) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
const TR = "**Görülen:** Kollar göğüs hizasında çapraz duruyor. Yüz kadrajda görünmüyor.\n\n**Bu kareden bilinemeyen:** Bu tek kareden kişinin ne düşündüğünü veya neden böyle durduğunu bilemeyiz.\n\n**Kitapta geçen yorum:** Pease'e göre bu duruş çoğu zaman savunmacı bir tavır olarak okunur.\n\n[[gorsel:beden/r072]]\n\n**Diğer olası açıklamalar:** Ortamın sıcaklığı veya kişinin alışkanlığı da etkili olabilir.\n\n**Kontrol için soru:** Duruşu konuşmanın hangi anında değişti?";
const KOTU = "Kitaplara göre bu kişi savunmada. Kollarını kavuşturmuş, yani fikre karşı.";
(async () => {
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await c.addInitScript(() => { try { localStorage.setItem('ai_anahtar', 'sk-ant-api03-sentetik'); localStorage.removeItem('ai_sohbet'); } catch (e) { } });
  let istekler = []; let cevap = TR; let gecikme = 0;
  await c.route('https://api.anthropic.com/**', async (r) => {
    istekler.push(JSON.parse(r.request().postData() || '{}'));
    if (gecikme) await new Promise((x) => setTimeout(x, gecikme));
    r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ id: 'm', type: 'message', role: 'assistant', content: [{ type: 'text', text: cevap }], stop_reason: 'end_turn', usage: { input_tokens: 1, output_tokens: 1 } }) }).catch(() => {});
  });
  const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(U + '#/kavram/gozlem-cikarim/ogren'); await p.waitForSelector('.kv-govde');
  await p.evaluate(() => window.asistanAc()); await p.waitForTimeout(300);
  // dört fotoğraf + beşinci reddedilir, ilk dördü kalır
  await p.setInputFiles('#ai-foto-dosya', [FOTO, FOTO, FOTO, FOTO, FOTO]); await p.waitForTimeout(1200);
  ok(await p.locator('#ai-fotolar img').count() === 4, 'beşinci fotoğraf reddedildi, ilk dördü duruyor');
  // üçünü kaldır
  for (let k = 0; k < 3; k++) { await p.click('#ai-fotolar button >> nth=0'); await p.waitForTimeout(100); }
  ok(await p.locator('#ai-fotolar img').count() === 1, 'fotoğraf kaldırma çalışıyor');
  // bağlamı kaldır
  const cip = p.locator('#ai-baglam button').first(); if (await cip.count()) await cip.click();
  // çevrimdışı: gönderim yok, taslak ve fotoğraf yerinde
  await c.setOffline(true); await p.evaluate(() => window.dispatchEvent(new Event('offline')));
  await p.fill('#ai-girdi', 'Bu kollar ne anlatıyor olabilir?'); await p.click('#ai-form button[type=submit], #ai-form .gonder').catch(() => p.press('#ai-girdi', 'Enter'));
  await p.waitForTimeout(400);
  ok(istekler.length === 0, 'çevrimdışıyken istek yok');
  ok((await p.inputValue('#ai-girdi')).includes('kollar') && await p.locator('#ai-fotolar img').count() === 1, 'taslak ve fotoğraf korundu');
  await p.fill('#ai-girdi', 'Bu kollar ne anlatıyor olabilir? (düzenlendi)');
  await c.setOffline(false); await p.evaluate(() => window.dispatchEvent(new Event('online'))); await p.waitForTimeout(800);
  ok(istekler.length === 0, 'bağlantı gelince kendiliğinden gönderim yok');
  await p.click('#ai-form button[type=submit], #ai-form .gonder').catch(() => p.press('#ai-girdi', 'Enter'));
  await p.waitForSelector('.ai-mesaj.o .ai-gorsel, .ai-mesaj.o figure', { timeout: 5000 }).catch(() => {});
  await p.waitForTimeout(500);
  ok(istekler.length === 1, 'açık gönderimde tam bir istek: ' + istekler.length);
  const g = istekler[0] || {}; const son = (g.messages || []).at(-1) || {};
  ok(Array.isArray(son.content) && son.content.filter(x => x.type === 'image').length === 1 && son.content.some(x => x.type === 'text' && x.text.includes('düzenlendi')), 'yük: tek fotoğraf + düzenlenmiş metin');
  ok((g.messages || []).every(m => Object.keys(m).sort().join() === 'content,role'), 'mesajlarda yalnız role/content (iç alanlar sızmıyor)');
  ok(/bağlamını bu sohbet için kapattı/.test(g.system || ''), 'kaldırılan bağlam sistem metnine girmedi');
  ok(/Bu kareden bilinemeyen/.test(g.system || '') && /What this photo cannot tell us/.test(g.system || ''), 'model sözleşmesi (TR/EN başlıklar) sistem metninde');
  ok(!JSON.stringify(g).includes('sk-ant'), 'anahtar istek gövdesinde değil');
  const metin = await p.textContent('.ai-mesaj.o >> nth=-1');
  const sira = ['Görülen', 'Bu kareden bilinemeyen', 'Kitapta geçen yorum', 'Diğer olası açıklamalar', 'Kontrol için soru'].map(x => metin.indexOf(x));
  ok(sira.every((x, i) => x >= 0 && (i === 0 || x > sira[i - 1])), 'beş bölüm doğru sırada: ' + sira.join(','));
  ok(await p.locator('.ai-mesaj.ben .ai-ben-foto img').count() === 1 && await p.locator('.ai-mesaj.o .ai-gorsel, .ai-mesaj.o figure').count() >= 1, 'kullanıcının fotoğrafı ile kitap görseli ayrı gösteriliyor');
  ok(await p.locator('.ai-mesaj.o .ai-uyari').count() === 0, 'sözleşmeye uyan cevapta uyarı yok');
  await p.screenshot({ path: KANIT + 'j5_foto_cevap.png' });
  // sözleşmeye uymayan cevap → uygulama sınırı görünür kılar
  ok(/bilinemeyeceğini belirtmiyor/.test(await p.evaluate((t) => window.asistanFotoCevapDenetle(t), KOTU) || ''), 'sınır eksikse uyarı üretiliyor');
  ok(await p.evaluate(() => window.asistanFotoCevapDenetle("**What is visible:** Arms crossed.\n\n**What this photo cannot tell us:** We cannot know why.\n\n**What the book says:** According to Pease…")) === null, 'EN sözleşmeye uyan cevap kabul');
  // iptal: geç gelen cevap sohbete eklenmez, taslak geri gelir
  gecikme = 1500; const once = await p.locator('.ai-mesaj').count();
  await p.setInputFiles('#ai-foto-dosya', [FOTO]); await p.waitForTimeout(600);
  await p.fill('#ai-girdi', 'iptal edilecek soru'); await p.click('#ai-form button[type=submit], #ai-form .gonder').catch(() => p.press('#ai-girdi', 'Enter'));
  await p.waitForTimeout(300); await p.click('#ai-durdur'); await p.waitForTimeout(1800);
  ok((await p.inputValue('#ai-girdi')).includes('iptal edilecek') && await p.locator('#ai-fotolar img').count() === 1, 'iptal: metin ve fotoğraf geri kondu');
  ok(await p.locator('.ai-mesaj').count() === once, 'iptal: geç gelen cevap eklenmedi');
  gecikme = 0;
  // anahtar yok: istek yok
  await p.evaluate(() => localStorage.removeItem('ai_anahtar')); const n0 = istekler.length;
  await p.evaluate(() => window.asistanGonder && window.asistanGonder('anahtarsız')); await p.waitForTimeout(400);
  ok(istekler.length === n0, 'anahtar yokken istek yok');
  ok(errs.length === 0, 'sayfa hatası yok ' + errs.join(' | '));
  await b.close();
})();
