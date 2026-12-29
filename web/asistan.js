/* Yapay zekâ asistanı — kitaplarda arayan ve webe erişebilen sohbet paneli.
   Claude API'ye doğrudan tarayıcıdan bağlanır (anahtar kullanıcının kendi Anthropic hesabından). */
(function () {
  const ANAHTAR_LS = "ai_anahtar";
  const SOHBET_LS = "ai_sohbet";
  const MODELLER = [["claude-sonnet-5-5", "Claude Sonnet 5.5 (dengeli)"], ["claude-opus-5-5", "Claude Opus 5.5 (en güçlü)"], ["claude-haiku-5-5", "Claude Haiku 5.5 (hızlı, ucuz)"]];
  const bellek = {};   // localStorage yazılamazsa (dolu, kapalı) değer bu oturum boyunca burada tutulur
  const ls = {
    al: (k) => { try { return localStorage.getItem(k) || bellek[k] || ""; } catch (e) { return bellek[k] || ""; } },
    koy: (k, v) => { bellek[k] = v; try { localStorage.setItem(k, v); return localStorage.getItem(k) === v; } catch (e) { return false; } },
    sil: (k) => { delete bellek[k]; try { localStorage.removeItem(k); } catch (e) { /* yok */ } },
  };
  // Yapıştırılan metinden anahtarı ayıkla: boşluk, satır sonu, görünmez karakter, tırnak ve "ANTHROPIC_API_KEY=" gibi önekler temizlenir
  function anahtarAyikla(ham) {
    const t = String(ham || "").normalize("NFKC").replace(/[\u200B-\u200D\u2060\uFEFF\u00A0\s]/g, "").replace(/[‐‑‒–—―−]/g, "-");
    const m = t.match(/sk-ant-[A-Za-z0-9_-]+/);
    return m ? m[0] : t.replace(/^["'`]+|["'`]+$/g, "");
  }
  // API hatalarını Türkçe ve ne yapılacağını söyleyen bir cümleye çevir
  function hataCevir(durum, mesaj, tur) {
    const m = String(mesaj || "");
    if (durum === 401 || /invalid x-api-key|authentication/i.test(m)) return "Anthropic bu anahtarı tanımadı (invalid x-api-key). Anahtar silinmiş, yanlış kopyalanmış ya da eksik olabilir: console.anthropic.com → API Keys'ten yeni bir anahtar oluşturup tamamını kopyala.";
    if (durum === 403 || tur === "permission_error") return "Anahtarın bu işlem için izni yok (" + m + "). Konsolda anahtarın bağlı olduğu workspace'i ve model erişimini kontrol et.";
    if (/credit balance|billing|purchase credits/i.test(m)) return "Anthropic hesabında kredi yok. console.anthropic.com → Billing'den kredi yükleyince anahtar çalışır.";
    if (durum === 404 || tur === "not_found_error") return "Seçili model bu anahtarla kullanılamıyor (" + m + "). Ayarlardan başka bir model seç.";
    if (durum === 429 || tur === "rate_limit_error") return "Kullanım sınırına takıldın (rate limit). Biraz bekleyip tekrar dene.";
    if (durum === 529 || tur === "overloaded_error") return "Anthropic şu an yoğun (overloaded). Birkaç saniye sonra tekrar dene.";
    if (durum === 400 && /web_search|tool/i.test(m)) return "Web araması bu hesapta açık değil (" + m + "). Ayarlardan “Webde arama yapabilsin” işaretini kaldır ya da konsolda web aramayı etkinleştir.";
    return m || ("HTTP " + durum);
  }
  const AI = { mesajlar: [], mesgul: false, hata: "", ekler: [], iptal: null, foto: [] };   // foto: gönderilmeyi bekleyen fotoğraflar [{tam, kucuk}]
  const FOTO_KUCUK = new Map();   // tam base64 -> küçük kopya (sohbet kaydında yer kaplamasın diye)   // ekler: kullanıcının tek tek kaldırabildiği bağlam parçaları (yalnız bellekte)
  try { AI.mesajlar = JSON.parse(ls.al(SOHBET_LS) || "[]"); } catch (e) { AI.mesajlar = []; }
  const ayar = () => (P.ayarlar.ai ||= { model: "claude-sonnet-5-5", web: true });

  /* ---------- bilgi bankası ve arama ---------- */
  let dizin = null;
  function bilgiYukle() {
    if (window.BILGI) return Promise.resolve();
    return new Promise((ok, red) => { const s = document.createElement("script"); s.src = "web/bilgi.js"; s.onload = ok; s.onerror = red; document.head.append(s); });
  }
  const DUR = new Set("the a an and or of to in is it that for on as with be are was by this at from not but you your they he she his her we i ve ile bir bu da de ki için gibi daha çok en ne mi mı mu mü olarak olan veya ya ama hem şu o".split(" "));
  const kelimeler = (t) => (t || "").toLocaleLowerCase("tr").replace(/[^\p{L}\p{N}]+/gu, " ").split(" ").filter((w) => w.length > 1 && !DUR.has(w));
  function dizinKur() {
    if (dizin) return dizin;
    const belgeler = [];
    for (const [kod, ref, baslik, metin] of window.BILGI || []) belgeler.push({ kod, ref, baslik, metin });
    for (const m of D.moduller) m.dersler.forEach((d, i) => belgeler.push({ kod: m.kitap, ref: `ders:${m.id}:${i}`, baslik: `${m.baslik} › ${d.baslik}`, metin: [d.metin, ...(d.noktalar || [])].join(" "), ders: true }));
    const df = new Map(); let topUz = 0;
    for (const b of belgeler) {
      const tf = new Map(); const w = kelimeler(b.baslik + " " + b.metin); b.uz = w.length; topUz += w.length;
      for (const x of w) tf.set(x, (tf.get(x) || 0) + 1);
      b.tf = tf; for (const x of tf.keys()) df.set(x, (df.get(x) || 0) + 1);
    }
    dizin = { belgeler, df, ort: topUz / Math.max(1, belgeler.length), N: belgeler.length };
    return dizin;
  }
  function ara(sorgu, kitap) {
    const Z = dizinKur(); const q = [...new Set(kelimeler(sorgu))]; if (!q.length) return [];
    const k1 = 1.4, b = 0.75; const sonuc = [];
    for (const d of Z.belgeler) {
      if (kitap && d.kod !== kitap) continue;
      let s = 0;
      for (const w of q) { const f = d.tf.get(w); if (!f) continue; const idf = Math.log(1 + (Z.N - Z.df.get(w) + 0.5) / (Z.df.get(w) + 0.5)); s += idf * (f * (k1 + 1)) / (f + k1 * (1 - b + b * d.uz / Z.ort)); }
      if (s > 0) sonuc.push([s, d]);
    }
    sonuc.sort((a, c) => c[0] - a[0]);
    return sonuc.slice(0, 7).map(([, d]) => d);
  }
  function kesit(metin, sorgu, boy = 1400) {
    const q = kelimeler(sorgu); const kucuk = metin.toLocaleLowerCase("tr");
    let yer = -1; for (const w of q) { const i = kucuk.indexOf(w); if (i >= 0 && (yer < 0 || i < yer)) yer = i; }
    const bas = Math.max(0, Math.min(yer < 0 ? 0 : yer - 300, metin.length - boy));
    return (bas > 0 ? "…" : "") + metin.slice(bas, bas + boy) + (bas + boy < metin.length ? "…" : "");
  }
  const kitapAdi = (kod) => D.kitaplar[kod]?.ad || kod;

  /* ---------- kitap görselleri: asistan cevabını kitaptaki resimlerle gösterir ---------- */
  let katalog = null;
  function katalogKur() {
    if (katalog) return katalog;
    const harita = new Map();
    const ekle = (yol, kitap, baslik, metin, aciklama, mid, i) => {
      let g = harita.get(yol);
      if (!g) { g = { yol, anahtar: yol.replace(/^gorseller\//, "").replace(/\.[a-z]+$/i, ""), kitap, baslik, metin: "", aciklama: "", mid, i }; harita.set(yol, g); }
      if (aciklama && !g.aciklama) g.aciklama = aciklama;
      g.metin += " " + metin;
    };
    for (const m of D.moduller) {
      m.dersler.forEach((d, i) => (d.gorseller || []).forEach((y) => ekle(y, m.kitap, `${m.baslik} › ${d.baslik}`, `${m.baslik} ${d.baslik} ${d.metin} ${(d.noktalar || []).join(" ")}`, "", m.id, i)));
      for (const q of m.gorsel_sorular || []) { if (!q.gorsel) continue; const y = `gorseller/${m.kitap}/${q.gorsel}.jpg`; ekle(y, m.kitap, m.baslik, `${q.soru} ${q.aciklama || ""}`, q.aciklama || "", m.id, null); }
    }
    const belgeler = [...harita.values()]; const df = new Map(); let top = 0;
    for (const b of belgeler) { const tf = new Map(); const w = kelimeler(b.baslik + " " + b.aciklama + " " + b.aciklama + " " + b.metin); b.uz = w.length; top += w.length; for (const x of w) tf.set(x, (tf.get(x) || 0) + 1); b.tf = tf; for (const x of tf.keys()) df.set(x, (df.get(x) || 0) + 1); }
    katalog = { belgeler, df, ort: top / Math.max(1, belgeler.length), N: belgeler.length, anahtar: new Map(belgeler.map((b) => [b.anahtar, b])) };
    return katalog;
  }
  function gorselAra(sorgu, kitap, adet) {
    const Z = katalogKur(); const q = [...new Set(kelimeler(sorgu))]; if (!q.length) return [];
    const sonuc = [];
    for (const d of Z.belgeler) {
      if (kitap && d.kitap !== kitap) continue;
      let s = 0;
      for (const w of q) { const f = d.tf.get(w); if (!f) continue; const idf = Math.log(1 + (Z.N - Z.df.get(w) + 0.5) / (Z.df.get(w) + 0.5)); s += idf * (f * 2.4) / (f + 1.4 * (0.25 + 0.75 * d.uz / Z.ort)); }
      if (s > 0) sonuc.push([s, d]);
    }
    return sonuc.sort((a, c) => c[0] - a[0]).slice(0, Math.min(8, Math.max(1, adet || 6))).map(([, d]) => d);
  }
  function aracCalistir(ad, girdi) {
    if (ad === "kitaplarda_ara") {
      const s = ara(girdi.sorgu || "", girdi.kitap || null);
      if (!s.length) return "Sonuç bulunamadı. Farklı (İngilizce ya da Türkçe) anahtar kelimelerle tekrar ara.";
      return s.map((d) => `[[kaynak:${d.kod}/${d.ref}]] ${kitapAdi(d.kod)} — ${d.ders ? "uygulamadaki ders: " : ""}${d.baslik}\n${kesit(d.metin, girdi.sorgu)}`).join("\n\n---\n\n");
    }
    if (ad === "gorsel_bul") {
      const l = gorselAra(girdi.sorgu || "", girdi.kitap || null, girdi.adet);
      if (!l.length) return "Bu konuda kitaplarda görsel bulunamadı. Başka (Türkçe) kelimelerle dene ya da görselsiz cevap ver.";
      return "Kitaplardaki aday görseller (cevabında göstermek istediklerini köşeli çift parantezli etiketiyle, aşağıdaki listedeki gibi [[gorsel:…]] biçiminde aynen yaz, en fazla 3 tane; yalnızca açıklaması konuya gerçekten uyanları seç):\n" + l.map((g) => `- [[gorsel:${g.anahtar}]] ${kitapAdi(g.kitap)} — ${g.baslik}${g.aciklama ? " · Görselin kitaptaki anlamı: " + g.aciklama.slice(0, 300) : ""}`).join("\n");
    }
    if (ad === "modul_oku") {
      const m = MOD[girdi.modul_id]; if (!m) return "Böyle bir modül yok.";
      return `${kitapAdi(m.kitap)} — ${m.baslik}: ${m.ozet || ""}\n\n` + m.dersler.map((d, i) => `[[kaynak:${m.kitap}/ders:${m.id}:${i}]] ${d.baslik}\n${d.metin}\n- ${(d.noktalar || []).join("\n- ")}`).join("\n\n").slice(0, 14000);
    }
    return "Bilinmeyen araç.";
  }

  /* ---------- bağlam ---------- */
  function baglam() {
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0];
    const [a, b, c] = h.split("/");
    if (a === "modul" && MOD[b]) {
      const m = MOD[b];
      return `Kullanıcı şu an "${kitapAdi(m.kitap)}" kitabının "${m.baslik}" modülünü (id ${m.id}, sekme ${c || "ogren"}) okuyor.\nModül özeti: ${m.ozet || ""}\nDersler:\n` +
        m.dersler.map((d, i) => `${i + 1}. ${d.baslik} [[kaynak:${m.kitap}/ders:${m.id}:${i}]]: ${d.metin}`).join("\n").slice(0, 9000);
    }
    if (a === "oku") {
      const art = document.querySelector(".okuyucu-metin");
      return `Kullanıcı "${kitapAdi(b)}" kitabının orijinal metninde "${art?.dataset.baslik || ""}" bölümünü okuyor [[kaynak:${b}/${art?.dataset.pid || c}]]:\n${(art?.innerText || "").slice(0, 7000)}`;
    }
    if (a === "kitap" && D.kitaplar[b]) return `Kullanıcı "${kitapAdi(b)}" kitabının modül listesine bakıyor.`;
    if (a === "kavram" && typeof window.kavramBaglam === "function") return window.kavramBaglam(b) || "Kullanıcı bir kavram dersinde.";
    return "Kullanıcı uygulamanın genel bir sayfasında.";
  }
  function eklerMetni() {
    return AI.ekler.length ? "\n\nKullanıcının bu soruya eklediği bağlam parçaları:\n" + AI.ekler.map((e, i) => `(${i + 1}) [${e.tur}] ${e.ad}: ${String(e.metin || "").slice(0, 3000)}`).join("\n") : "";
  }
  let ogretmenEki = "";
  function sistem() {
    const kitaplar = Object.entries(D.kitaplar).map(([k, v]) => `- ${k}: ${v.ad} (${v.yazar})`).join("\n");
    const dilEn = window.DIL && DIL.get().ai === "en";
    return `Sen Strategum'un (Human Intelligence Academy) öğretim asistanısın: gözlem, psikoloji, strateji ve iletişim üzerine Eray'a ders veren bir profesör gibi davran. Bu öğrenme uygulamasının içindesin ve şu kitapların tam metnine "kitaplarda_ara" aracıyla erişebilirsin:\n${kitaplar}\n
Kurallar:
- Kitaplarla ilgili her soruda önce kitaplarda_ara aracını kullan. Kitap metinleri çoğunlukla İngilizce: aramayı İngilizce anahtar kelimelerle de yap (ör. "palm up gesture", "eye contact flirting"); uygulamanın Türkçe ders özetleri de aranır. Gerekirse birkaç kez, farklı kelimelerle ara. Belirli bir kitapta aramak için "kitap" alanına kodunu ver.
- Kitaplardan aldığın her bilgiyi, araç sonucunda gördüğün etiketle kaynak göster: [[kaynak:kod/ref]] (aynen kopyala). Uydurma etiket yazma.
- Kitaplarda olmayan, güncel ya da bilimsel doğrulama isteyen konularda web_search ile webe bak; web kaynaklarını belirt.
- Yanıt dili: ${dilEn ? "English. Answer in clear, warm, professional English (quote the books in their original English)." : "Türkçe. Sıcak ama net, profesyonel Türkçe yaz."} Kısa paragraflar, gerekiyorsa madde işaretleri. Pratik, uygulanabilir öneriler ver.
- Gözlem ile çıkarımı ayır: neyin doğrudan görülebildiğini, neyin yorum olduğunu, neyin bilinmediğini ve alternatif açıklamaları söyle. Tek bir jestten kesin niyet, yalan ya da kişilik çıkarma.
- Sayfa numarası, bölüm, alıntı ya da araştırma bulgusu uydurma; aradığın bilgi kitaplarda yoksa bunu açıkça söyle.
- Kitapların kaynaksız/tartışmalı iddialarını "kitaba göre" diye çerçevele; gerektiğinde bilimsel kanıtın ne dediğini de söyle.
- Rıza ve saygı: sinyaller olasılık bildirir, izin değildir; geri çekilme, belirsizlik ya da "hayır" duraksama demektir. Manipülatif ya da rızayı aşan taktikleri öğretme.

- Fotoğraflar: kullanıcı fotoğraf gönderebilir. Fotoğraflı her cevabı şu sırayla ve bu kalın başlıklarla yaz (yanıt dili İngilizceyse başlıkları İngilizce yaz: **What is visible**, **What this photo cannot tell us**, **What the book says**, **Other explanations**, **A question to check**):
  1. **Görülen:** Yalnızca karede doğrudan görülen ayrıntılar (vücut bölgeleri, el/kol konumu, ifade, mesafe, kadrajda olmayanlar). Yorum katma; ör. "Kollar göğüs hizasında çapraz duruyor. Yüz kadrajda görünmüyor."
  2. **Bu kareden bilinemeyen:** Tek kareden kişinin ne düşündüğünü, ne hissettiğini ya da neden böyle durduğunu bilemeyeceğimizi açıkça söyle; eksik bağlamı (öncesi/sonrası, ortam, kişinin olağan duruşu) say.
  3. **Kitapta geçen yorum:** Yazarın görüşünü koşullu kipte ver ("Pease'e göre bu duruş çoğu zaman … olarak okunur") ve kaynak etiketi koy; bulduysan ilgili kitap görselini [[gorsel:anahtar]] ile göster. Kitabın söylediği ile bu fotoğrafın gösterdiğini karıştırma.
  4. **Diğer olası açıklamalar:** En az iki makul alternatif (ör. ortamın sıcaklığı, rahatlık, alışkanlık, yorgunluk).
  5. **Kontrol için soru:** Kullanıcıya bağlamı netleştirecek tek bir soru sor (ör. "Duruşu konuşmanın hangi anında değişti?").
  Asla kişiyi tanımlama ya da kim olduğunu tahmin etme; bir jestin yalanı, saldırganlığı, ilgiyi, niyeti ya da kişiliği kanıtladığını söyleme. Kanıt yoksa boşluğu görünür kıl.
- Cevabını görsellerle destekle: bir jesti, ifadeyi ya da duruşu anlatırken veya kullanıcının fotoğrafını kitaptaki örneklerle karşılaştırırken gorsel_bul aracıyla kitaptaki görselleri ara ve en uygun 1-3 tanesini cevabının içinde [[gorsel:anahtar]] yazarak göster (anahtarı araç sonucundan aynen kopyala; uydurma). Görselin altına uygulama kitaptaki anlamını kendisi yazar.
- Kitaptan gelen bilgiyi (yazarın görüşü) kendi açıklamandan ayır: kitaptan gelen her cümleye kaynak etiketi koy; etiketsiz cümleler senin açıklaman sayılır. Uygulamanın "Strategum özgün örneği" diye işaretlediği örnekleri kitap alıntısı gibi sunma.${ogretmenEki}

Şu anki bağlam:\n${AI.baglamKapali ? "(Kullanıcı sayfa bağlamını bu sohbet için kapattı.)" : baglam()}${eklerMetni()}`;
  }

  /* ---------- API ---------- */
  /* 6.9: her AI isteği kullanım günlüğüne yazılır (zaman, iş, model, token, tahmini maliyet); aylık sınır ve "AI kapalı" burada uygulanır.
     Fiyatlar (USD / milyon token): Anthropic fiyat sayfası, platform.claude.com/docs/en/about-claude/pricing — web araması 1.000 aramada 10 $. */
  const FIYAT = { "claude-opus-5-5": [4, 20], "claude-sonnet-5-5": [2, 10], "claude-haiku-5-5": [0.10, 0.50] };
  function maliyet(model, u) {
    const f = FIYAT[model]; if (!f || !u) return null;
    const giren = (u.input_tokens || 0) + (u.cache_creation_input_tokens || 0) * 1.25 + (u.cache_read_input_tokens || 0) * 0.1;
    let k = f; if (model === "claude-haiku-5-5" && (u.input_tokens || 0) > 100000) k = [0.50, 2.50];
    return (giren * k[0] + (u.output_tokens || 0) * k[1]) / 1e6 + ((u.server_tool_use?.web_search_requests || 0) * 10) / 1000;
  }
  const kullanim = () => { const a = (P.ai_kullanim ||= { kayit: [], sinir: 0, kapali: false }); a.kayit ||= []; return a; };
  const buAy = () => new Date().toISOString().slice(0, 7);
  function aylikHarcama() { return kullanim().kayit.filter((k) => (k.t || "").startsWith(buAy())).reduce((x, k) => x + (k.usd || 0), 0); }
  function sinirDenetle() {
    const a = kullanim();
    if (a.kapali) throw new Error("AI kapalı: Ayarlar > AI kullanımı'ndan açabilirsin. Kitaplar, testler ve kartlar AI olmadan çalışır.");
    if (a.sinir > 0 && aylikHarcama() >= a.sinir) throw new Error(`Bu ayın AI sınırına ulaştın (${a.sinir} $). Ayarlar > AI kullanımı'ndan sınırı değiştirebilirsin.`);
  }
  function kullanimYaz(is, model, j, sure) {
    const u = j?.usage || {}; const a = kullanim();
    a.kayit.push({ t: new Date().toISOString(), is, model, giren: u.input_tokens || 0, cikan: u.output_tokens || 0, web: u.server_tool_use?.web_search_requests || 0, usd: maliyet(model, u), sn: Math.round(sure / 100) / 10 });
    if (a.kayit.length > 500) a.kayit = a.kayit.slice(-500);
    try { kaydet(); } catch (e) { /* yok */ }
  }
  async function cagir(govde, ops = {}) {
    sinirDenetle();
    const anahtar = ls.al(ANAHTAR_LS); const t0 = Date.now();
    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "content-type": "application/json", "x-api-key": anahtar, "anthropic-version": "2023-06-01", "anthropic-dangerous-direct-browser-access": "true" },
      body: JSON.stringify(govde),
      signal: ops.signal || (AI.iptal ? AI.iptal.signal : undefined),
    });
    let j = null; try { j = await r.json(); } catch (e) { /* yok */ }
    if (!r.ok) throw new Error(hataCevir(r.status, j?.error?.message, j?.error?.type));
    kullanimYaz(ops.is || "Asistan sohbeti", govde.model, j, Date.now() - t0);
    return j;
  }
  /* Çalışma masası ve seçim menüsü için tek seferlik çağrı: sistem + istem → metin (ya da JSON) */
  window.AI_TEK = async function ({ sistem, istem, model, max_tokens = 4000, is = "Çalışma masası", json = false, signal } = {}) {
    if (!ls.al(ANAHTAR_LS)) throw new Error("AI_ANAHTAR_YOK");
    const j = await cagir({ model: model || ayar().model, max_tokens, system: sistem, messages: [{ role: "user", content: istem }] }, { is, signal });
    const metin = (j.content || []).filter((b) => b.type === "text").map((b) => b.text).join("\n").trim();
    if (!json) return metin;
    const a = metin.indexOf("{"), b = metin.lastIndexOf("}");
    if (a < 0 || b < a) throw new Error("AI yanıtı beklenen biçimde gelmedi. Bir kez daha dene.");
    try { return JSON.parse(metin.slice(a, b + 1)); } catch (e) { throw new Error("AI yanıtı okunamadı (JSON). Bir kez daha dene."); }
  };
  window.AI_ANAHTAR_VAR = () => !!ls.al(ANAHTAR_LS);
  window.AI_MODEL = () => ayar().model;
  window.AI_MODELLER = MODELLER;
  window.AI_KULLANIM = { kullanim, aylikHarcama, maliyet, FIYAT };
  function araclar() {
    const t = [
      { name: "kitaplarda_ara", description: "Uygulamadaki kitapların tam metninde ve uygulamanın Türkçe derslerinde arama yapar; en ilgili pasajları kaynak etiketleriyle döndürür.", input_schema: { type: "object", properties: { sorgu: { type: "string", description: "Arama kelimeleri (İngilizce ya da Türkçe)" }, kitap: { type: "string", description: "İsteğe bağlı kitap kodu: " + Object.keys(D.kitaplar).join(", ") } }, required: ["sorgu"] } },
      { name: "modul_oku", description: "Bir modülün bütün derslerini getirir.", input_schema: { type: "object", properties: { modul_id: { type: "string" } }, required: ["modul_id"] } },
      { name: "gorsel_bul", description: "Kitaplardaki fotoğraf ve çizimlerde (jestler, yüz ifadeleri, duruşlar, oturma düzenleri…) arama yapar; cevabında kullanıcıya gösterebileceğin görselleri anahtarları ve kitaptaki anlamlarıyla döndürür. Bir jesti, ifadeyi ya da duruşu anlatırken ya da kullanıcının fotoğrafını kitaptaki örneklerle karşılaştırırken kullan.", input_schema: { type: "object", properties: { sorgu: { type: "string", description: "Türkçe arama kelimeleri (ör. 'avuç içi yukarı', 'kollar kavuşturulmuş', 'sahte gülümseme')" }, kitap: { type: "string", description: "İsteğe bağlı kitap kodu" }, adet: { type: "integer", description: "En fazla kaç aday (1-8)" } }, required: ["sorgu"] } },
    ];
    if (ayar().web) t.push({ type: "web_search_20250305", name: "web_search", max_uses: 4 });
    return t;
  }
  // kullanıcının yazdığı mesaj mı (araç sonucu değil): düz metin ya da fotoğraf + metin
  const kullaniciMi = (m) => m.role === "user" && (typeof m.content === "string" || (Array.isArray(m.content) && m.content.some((b) => b.type === "text" || b.type === "image") && !m.content.some((b) => b.type === "tool_result")));
  // API'ye giden kopya: son 2 kullanıcı mesajı dışındaki fotoğraflar küçük kopyayla gider (maliyet ve boyut)
  function gonderilecek() {
    const idx = AI.mesajlar.map((m, i) => (kullaniciMi(m) && Array.isArray(m.content) ? i : -1)).filter((i) => i >= 0).slice(-2);
    return AI.mesajlar.map(({ role, content }) => ({ role, content })).map((m, i) => (Array.isArray(m.content) && m.role === "user" && !idx.includes(i)) ? { ...m, content: m.content.map((b) => b.type === "image" && FOTO_KUCUK.has(b.source.data) ? { ...b, source: { ...b.source, data: FOTO_KUCUK.get(b.source.data) } } : b) } : m);
  }
  function kaydetSohbet() {
    let m = AI.mesajlar; if (m.length > 40) m = m.slice(-40); while (m.length && !kullaniciMi(m[0])) m = m.slice(1);
    AI.mesajlar = m;
    let kayit = m.map((x) => Array.isArray(x.content) && x.role === "user" ? { ...x, content: x.content.map((b) => b.type === "image" ? { ...b, source: { ...b.source, data: FOTO_KUCUK.get(b.source.data) || b.source.data } } : b) } : x);
    let j = JSON.stringify(kayit);
    // tarayıcı deposu sınırlı: çok büyürse en eski fotoğraflar kayıttan çıkarılır (bu oturumda görünmeye devam eder)
    for (let i = 0; j.length > 3_000_000 && i < kayit.length; i++) {
      if (Array.isArray(kayit[i].content) && kayit[i].content.some((b) => b.type === "image")) { kayit[i] = { ...kayit[i], content: kayit[i].content.map((b) => b.type === "image" ? { type: "text", text: "[Bu mesajdaki fotoğraf yer açmak için kayıttan çıkarıldı]" } : b) }; j = JSON.stringify(kayit); }
    }
    ls.koy(SOHBET_LS, j);
  }
  /* ---------- fotoğraf ekleme ---------- */
  function resimOku(dosya) {   // en uzun kenar 1568 px JPEG + 384 px küçük kopya
    return new Promise((ok, red) => {
      if (!dosya || !/^image\//.test(dosya.type)) return red(new Error("Bu bir resim dosyası değil"));
      const url = URL.createObjectURL(dosya); const img = new Image();
      img.onload = () => {
        const ciz = (en) => { const o = Math.min(1, en / Math.max(img.naturalWidth, img.naturalHeight)); const c = document.createElement("canvas"); c.width = Math.max(1, Math.round(img.naturalWidth * o)); c.height = Math.max(1, Math.round(img.naturalHeight * o)); const x = c.getContext("2d"); x.fillStyle = "#fff"; x.fillRect(0, 0, c.width, c.height); x.drawImage(img, 0, 0, c.width, c.height); return c.toDataURL("image/jpeg", en > 500 ? 0.86 : 0.7).split(",")[1]; };
        try { const tam = ciz(1568), kucuk = ciz(384); URL.revokeObjectURL(url); FOTO_KUCUK.set(tam, kucuk); ok({ tam, kucuk }); } catch (e) { red(e); }
      };
      img.onerror = () => { URL.revokeObjectURL(url); red(new Error("Resim açılamadı")); };
      img.src = url;
    });
  }
  async function fotoEkle(dosyalar) {
    if (document.body.classList.contains("sinav-modu")) { AI.hata = "Sınav modundasın: fotoğraf ekleme sınav bitene kadar kapalı."; ciz(); return; }
    const l = [...(dosyalar || [])].filter((f) => /^image\//.test(f.type));
    if (!l.length) return;
    for (const f of l) {
      if (AI.foto.length >= 4) { bildir("Bir mesajda en fazla 4 fotoğraf"); break; }
      try { AI.foto.push(await resimOku(f)); } catch (e) { bildir(String(e.message || e)); }
    }
    fotoCiz();
  }
  function fotoCiz() {
    const k = document.getElementById("ai-fotolar"); if (!k) return;
    k.hidden = !AI.foto.length;
    k.innerHTML = AI.foto.map((f, i) => `<span class="ai-foto"><img src="data:image/jpeg;base64,${f.kucuk}" alt="Eklenen fotoğraf ${i + 1}"><button type="button" data-fsil="${i}" aria-label="Fotoğrafı kaldır" title="Kaldır">✕</button></span>`).join("") + (AI.foto.length ? `<span class="soluk kucuk">Fotoğraf Anthropic'e gönderilir; uygulamada yalnızca küçük kopyası sohbet geçmişinde kalır.</span>` : "");
    k.querySelectorAll("[data-fsil]").forEach((b) => b.onclick = () => { AI.foto.splice(+b.dataset.fsil, 1); fotoCiz(); });
  }
  function taslakGeriKoy(metin) { const g = document.getElementById("ai-girdi"); if (g && !g.value) g.value = metin; }
  async function gonder(metin, secenek = {}) {
    const fotolar = secenek.fotolar || (secenek.ogretmen ? [] : AI.foto.splice(0));
    if (AI.mesgul || (!metin.trim() && !fotolar.length)) { if (fotolar.length && !secenek.fotolar) AI.foto.unshift(...fotolar); return; }
    if (!metin.trim()) metin = "Bu fotoğrafta beden dili açısından ne görüyorsun? Kitaplara göre yorumla.";
    const geriAl = () => { if (fotolar.length) { AI.foto.unshift(...fotolar); fotoCiz(); } };
    if (document.body.classList.contains("sinav-modu")) { AI.hata = "Sınav modundasın: asistan ve ipuçları sınav bitene kadar kapalı."; taslakGeriKoy(metin); geriAl(); ciz(); return; }
    if (navigator.onLine === false) { AI.hata = "Çevrimdışısın. Mesajın taslak olarak kutuda duruyor; bağlantı gelince yeniden gönder."; taslakGeriKoy(metin); geriAl(); ciz(); return; }
    ogretmenEki = secenek.ogretmen ? "\n\nÖğretmen eylemi (" + secenek.ogretmen.ad + "): " + secenek.ogretmen.talimat : "";
    AI.mesgul = true; AI.hata = ""; AI.iptal = typeof AbortController === "function" ? new AbortController() : null;
    AI.mesajlar.push({ role: "user", content: fotolar.length ? [...fotolar.map((f) => ({ type: "image", source: { type: "base64", media_type: "image/jpeg", data: f.tam } })), { type: "text", text: metin.trim() }] : metin.trim() });
    fotoCiz(); ciz();
    try {
      for (let tur = 0; tur < 10; tur++) {
        const j = await cagir({ model: ayar().model, max_tokens: 3000, system: sistem(), tools: araclar(), messages: gonderilecek() }, { is: "Asistan sohbeti" });
        AI.mesajlar.push({ role: "assistant", content: j.content });
        ciz();
        if (j.stop_reason === "tool_use") {
          const sonuc = j.content.filter((b) => b.type === "tool_use").map((b) => ({ type: "tool_result", tool_use_id: b.id, content: aracCalistir(b.name, b.input || {}) }));
          AI.mesajlar.push({ role: "user", content: sonuc });
          continue;
        }
        if (j.stop_reason === "pause_turn") continue;
        break;
      }
    } catch (e) {
      AI.hata = e && e.name === "AbortError" ? "İstek durduruldu. Mesajın kutuya geri kondu." : (navigator.onLine === false ? "Bağlantı koptu. Mesajın kutuya geri kondu." : String(e.message || e));
      // yarım kalan araç turunu temizle ki sohbet bozulmasın
      while (AI.mesajlar.length && !(AI.mesajlar.at(-1).role === "assistant" && !AI.mesajlar.at(-1).content.some?.((b) => b.type === "tool_use"))) {
        const son = AI.mesajlar.pop();
        if (son.role === "user" && typeof son.content === "string") { $("#ai-girdi") && ($("#ai-girdi").value = son.content); break; }
        if (son.role === "user" && kullaniciMi(son)) { $("#ai-girdi") && ($("#ai-girdi").value = son.content.filter((b) => b.type === "text").map((b) => b.text).join("\n")); geriAl(); break; }
      }
    }
    if (fotolar.length) fotoCevapDenetle();
    AI.mesgul = false; AI.iptal = null; ogretmenEki = ""; kaydetSohbet(); ciz();
  }
  /* 6.5 (S09): fotoğraflı cevapta "bu kareden ne bilinemez" bölümü yoksa ya da yorum sınırdan önce geldiyse
     uygulama bunu cevabın altında görünür kılar (modelin kendini doğrulamasına güvenmez). */
  const SINIR_RE = /bilinemeyen|bilinemez|bilemeyiz|bilemeyiz|cannot tell|can't tell|cannot know|can't know|what this photo cannot/i;
  const YORUM_RE = /kitapta geçen yorum|kitaplara göre|what the book says|according to/i;
  function fotoCevapDenetle() {
    const son = AI.mesajlar.at(-1); if (!son || son.role !== "assistant") return;
    const metin = (son.content || []).filter((b) => b.type === "text").map((b) => b.text).join("\n");
    if (!metin) return;
    const sinir = metin.search(SINIR_RE), yorum = metin.search(YORUM_RE);
    if (sinir < 0) son._not = "Bu cevap, fotoğraftan neyin bilinemeyeceğini belirtmiyor. Tek bir kare niyet, duygu ya da kişilik hakkında kesin bilgi vermez.";
    else if (yorum >= 0 && yorum < sinir) son._not = "Bu cevapta yorum, fotoğrafın sınırlarından önce geliyor. Önce yalnızca görüleni ve bilinemeyeni oku.";
  }
  window.asistanFotoCevapDenetle = (metin) => { const m = { role: "assistant", content: [{ type: "text", text: metin }] }; AI.mesajlar.push(m); fotoCevapDenetle(); AI.mesajlar.pop(); return m._not || null; };   // test için
  function durdur() { if (AI.iptal) AI.iptal.abort(); }

  /* ---------- görünüm ---------- */
  let basliklar = null;
  function parcaBasligi(kod, ref) {
    if (!window.BILGI) return "";
    if (!basliklar) { basliklar = new Map(); for (const [k, r, t] of window.BILGI) if (!basliklar.has(k + "/" + r)) basliklar.set(k + "/" + r, t); }
    const t = basliklar.get(kod + "/" + ref) || ""; return t.length > 48 ? t.slice(0, 46) + "…" : t;
  }
  function etiketCoz(kod, ref) {
    const ad = kitapAdi(kod);
    if (ref.startsWith("ders:")) { const [, mid, i] = ref.split(":"); const m = MOD[mid]; return { yazi: m ? `${m.baslik} › ${m.dersler[+i]?.baslik || ""}` : ad, link: `#/modul/${mid}/ogren`, ders: +i }; }
    if (/^k\d+/.test(ref)) { const bas = parcaBasligi(kod, ref); return { yazi: bas ? `${ad} · ${bas}` : ad, link: `#/oku/${kod}/${ref}` }; }
    if (/^s\d+/.test(ref)) return { yazi: `${ad} · s. ${+ref.slice(1)}`, sayfa: [kod, +ref.slice(1)] };
    return { yazi: ad };
  }
  function md(t) {
    let h = esc(t);
    h = h.replace(/\[\[kaynak:([a-z0-9_]+)\/([^\]\s]+)\]\]/g, (_, kod, ref) => { const e = etiketCoz(kod, ref); return `<a class="ai-kaynak" href="${e.link || "javascript:void 0"}" ${e.sayfa ? `data-sayfa-kod="${e.sayfa[0]}" data-sayfa-no="${e.sayfa[1]}"` : ""} ${Number.isInteger(e.ders) ? `data-ders="${e.ders}"` : ""}>📖 ${esc(e.yazi)}</a>`; });
    h = h.replace(/\[\[gorsel:([^\]\s]+)\]\]/g, (_, a) => { const g = katalogKur().anahtar.get(a); if (!g) return ""; return `<figure class="ai-gorsel" data-gyol="${esc(g.yol)}" data-gbas="${esc(kitapAdi(g.kitap) + " — " + g.baslik)}">${gorselHtml(g.yol, g.baslik)}<figcaption><b>📖 ${esc(kitapAdi(g.kitap))}</b> · ${esc(g.baslik)}${g.aciklama ? `<br><span>Kitaba göre: ${esc(g.aciklama.length > 220 ? g.aciklama.slice(0, 218) + "…" : g.aciklama)}</span>` : ""}</figcaption></figure>`; });
    h = h.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    h = h.replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/(^|[^*])\*([^*\n]+)\*/g, "$1<i>$2</i>");
    const satirlar = h.split("\n"); let out = "", liste = false;
    for (const s of satirlar) {
      const m = /^\s*(?:[-•*]|\d+\.)\s+(.*)$/.exec(s);
      if (m) { if (!liste) { out += "<ul>"; liste = true; } out += `<li>${m[1]}</li>`; continue; }
      if (liste) { out += "</ul>"; liste = false; }
      const b = /^#{1,4}\s+(.*)$/.exec(s);
      if (b) out += `<h4>${b[1]}</h4>`; else if (/^\s*(<figure[\s\S]*<\/figure>\s*)+$/.test(s)) out += `<div class="ai-gorseller">${s}</div>`; else if (s.trim()) out += `<p>${s.replace(/(<figure[\s\S]*?<\/figure>)/g, "</p><div class=\"ai-gorseller\">$1</div><p>")}</p>`.replace(/<p>\s*<\/p>/g, "");
    }
    if (liste) out += "</ul>";
    return out;
  }
  function asistanHtml(icerik) {
    let html = "", web = [];
    for (const b of icerik) {
      if (b.type === "text") {
        html += md(b.text);
        for (const c of b.citations || []) { if (!c.url) continue; const v = web.find((w) => w.url === c.url); if (v) v.sadece = false; else web.push({ url: c.url, title: c.title || c.url }); }
      } else if (b.type === "tool_use") html += `<div class="ai-arac">${b.name === "gorsel_bul" ? "🖼 Kitaplarda görsel aranıyor" : "📚 Kitaplarda aranıyor"}: <i>${esc(b.input?.sorgu || b.input?.modul_id || "")}</i></div>`;
      else if (b.type === "server_tool_use") html += `<div class="ai-arac">🌐 Webde aranıyor: <i>${esc(b.input?.query || "")}</i></div>`;
      else if (b.type === "web_search_tool_result" && Array.isArray(b.content)) for (const r of b.content) if (r.url && !web.some((w) => w.url === r.url) && web.length < 12) web.push({ url: r.url, title: r.title || r.url, sadece: true });
    }
    const atif = web.filter((w) => !w.sadece);
    if (atif.length) html += `<div class="ai-web"><b>Web kaynakları</b>${atif.map((w, i) => `<a href="${esc(w.url)}" target="_blank" rel="noopener">${i + 1}. ${esc(w.title)}</a>`).join("")}</div>`;
    return html;
  }
  function ciz() {
    const kutu = document.getElementById("ai-akis"); if (!kutu) return;
    const anahtar = ls.al(ANAHTAR_LS);
    if (!anahtar) { kutu.innerHTML = kurulumHtml(); kurulumBagla(); return; }
    let html = AI.mesajlar.length ? "" : `<div class="ai-bos"><div class="ai-yildiz">✦</div><b>Kitaplarına sor</b><p>Okuduğun modülü ya da bütün kitapları sorabilirsin. Asistan kitapların tam metninde arar, gerekirse webe bakar ve kaynak gösterir.</p>
      <div class="ai-oneriler">${["Bu modülün en önemli 3 dersini özetle", "Bunu basitçe açıkla", "Bunu akademik düzeyde açıkla", "Örnek ve karşı örnek ver", "Bu iddiayı sorgula: kanıt ne diyor?", "Bunu başka bir yazarla karşılaştır", "Bana Sokratik sorular sor", "Bu konuda bana bir alıştırma hazırla"].map((o) => `<button class="etiket" data-oneri>${o}</button>`).join("")}</div></div>`;
    for (const m of AI.mesajlar) {
      if (m.role === "user" && typeof m.content === "string") html += `<div class="ai-mesaj ben">${esc(m.content).replace(/\n/g, "<br>")}</div>`;
      else if (kullaniciMi(m)) html += `<div class="ai-mesaj ben"><div class="ai-ben-foto">${m.content.filter((b) => b.type === "image").map((b) => `<img src="data:${b.source.media_type};base64,${FOTO_KUCUK.get(b.source.data) || b.source.data}" alt="Gönderdiğin fotoğraf" data-buyut="${b.source.data.length > 60000 ? "tam" : "kucuk"}">`).join("")}</div>${m.content.filter((b) => b.type === "text").map((b) => esc(b.text).replace(/\n/g, "<br>")).join("<br>")}</div>`;
      else if (m.role === "assistant") { const ic = asistanHtml(m.content); if (ic) html += `<div class="ai-mesaj o"><div class="ai-tur"><span class="kv-etiket ai" title="Bu yanıt dil modeli tarafından üretildi. Kitaptan gelen bilgiler kaynak etiketleriyle gösterilir.">✦ Model üretimi</span></div>${ic}${m._not ? `<div class="ai-uyari" role="note">⚠ ${esc(m._not)}</div>` : ""}</div>`; }
    }
    if (AI.mesgul) html += `<div class="ai-mesaj o yaziyor"><span></span><span></span><span></span></div><button type="button" class="dugme kucuk" id="ai-durdur" style="align-self:flex-start">■ Durdur</button>`;
    else if (navigator.onLine === false) html += `<div class="ai-hata" style="border-style:dashed">Çevrimdışı: asistan şu an yanıt veremez. Dersler, kartlar ve testler çalışmaya devam eder.</div>`;
    if (AI.hata) html += `<div class="ai-hata">Hata: ${esc(AI.hata)}${/anahtar|kredi|model|izni/i.test(AI.hata) ? ` <button type="button" class="dugme kucuk" id="ai-hata-ayar">Anahtar ve model ayarı</button>` : ""}</div>`;
    kutu.innerHTML = html;
    kutu.scrollTop = kutu.scrollHeight;
    kutu.querySelectorAll("[data-oneri]").forEach((b) => b.onclick = () => gonder(b.textContent));
    const dd = document.getElementById("ai-durdur"); if (dd) dd.onclick = durdur;
    const ha = document.getElementById("ai-hata-ayar"); if (ha) ha.onclick = () => window.asistanAyar();
  }
  function kurulumHtml() {
    const a = ayar();
    return `<div class="ai-kurulum"><div class="ai-yildiz">✦</div><b>Asistanı kur</b>
      <p>Asistan, senin Anthropic hesabının API anahtarıyla çalışır (kullandıkça ücretlendirilir; web araması ayrıca 1.000 aramada 10 $). Anahtarı <a href="https://console.anthropic.com/settings/keys" target="_blank" rel="noopener">console.anthropic.com</a> → API Keys bölümünden oluşturup buraya yapıştır. Anahtar yalnızca bu cihazda saklanır, ilerleme dışa aktarımına girmez.</p>
      <div class="satir" style="gap:6px;flex-wrap:nowrap"><input type="password" id="ai-anahtar" placeholder="sk-ant-..." autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" style="flex:1;min-width:0"><button type="button" class="dugme kucuk" id="ai-goster" title="Anahtarı göster / gizle">👁</button></div>
      <div id="ai-anahtar-durum" class="soluk kucuk" role="status"></div>
      <select id="ai-model">${(MODELLER.some(([k]) => k === a.model) ? MODELLER : [...MODELLER, [a.model, a.model]]).map(([k, ad]) => `<option value="${k}" ${a.model === k ? "selected" : ""}>${ad}</option>`).join("")}</select>
      <label class="satir"><input type="checkbox" id="ai-web" ${a.web ? "checked" : ""}> Webde arama yapabilsin</label>
      <button class="dugme ana" id="ai-kaydet">Anahtarı dene ve kaydet</button>${ls.al(ANAHTAR_LS) ? `<button class="dugme hayalet kucuk" id="ai-sil">Kayıtlı anahtarı sil</button>` : ""}</div>`;
  }
  function kurulumBagla() {
    const k = $("#ai-kaydet"); if (!k) return;
    const anahtarVar = ls.al(ANAHTAR_LS); if (anahtarVar) $("#ai-anahtar").value = anahtarVar;
    const durum = (t, renk) => { const d = $("#ai-anahtar-durum"); if (d) { d.textContent = t; d.style.color = renk ? `var(${renk})` : ""; } };
    $("#ai-goster").onclick = () => { const i = $("#ai-anahtar"); i.type = i.type === "password" ? "text" : "password"; };
    const sil = $("#ai-sil"); if (sil) sil.onclick = () => { ls.sil(ANAHTAR_LS); $("#ai-anahtar").value = ""; sil.remove(); durum("Kayıtlı anahtar silindi."); };
    k.onclick = async () => {
      const v = anahtarAyikla($("#ai-anahtar").value);
      if (!v) { durum("Önce anahtarı yapıştır.", "--status-error"); return; }
      if (/^sk-ant-(oat|ort)/.test(v)) { durum("Bu bir Claude abonelik / Claude Code oturum jetonu; API anahtarı değil. console.anthropic.com → API Keys'ten “sk-ant-api…” ile başlayan bir anahtar oluştur.", "--status-error"); return; }
      if (!/^sk-ant-/.test(v)) { durum("Bu bir Anthropic API anahtarına benzemiyor (“sk-ant-” ile başlamalı). OpenAI vb. başka bir servisin anahtarı burada çalışmaz.", "--status-error"); return; }
      $("#ai-anahtar").value = v;
      if (navigator.onLine === false) { durum("Çevrimdışısın; anahtar denenemedi.", "--status-error"); return; }
      k.disabled = true; durum("Anahtar deneniyor…");
      let r, j = null;
      try {
        r = await fetch("https://api.anthropic.com/v1/models?limit=100", { headers: { "x-api-key": v, "anthropic-version": "2023-06-01", "anthropic-dangerous-direct-browser-access": "true" } });
        try { j = await r.json(); } catch (e) { /* yok */ }
      } catch (e) { k.disabled = false; durum("api.anthropic.com'a ulaşılamadı (" + (e.message || e) + "). İnternet bağlantını ya da güvenlik duvarını kontrol et.", "--status-error"); return; }
      k.disabled = false;
      if (!r.ok) { durum(hataCevir(r.status, j?.error?.message, j?.error?.type), "--status-error"); return; }
      const var_ = new Set((j?.data || []).map((m) => m.id));
      const a = ayar(); let model = $("#ai-model").value;
      if (var_.size && !var_.has(model)) {   // seçili model bu hesapta yoksa listedeki en uygun modele geç
        const yedek = MODELLER.map(([id]) => id).find((id) => var_.has(id)) || [...var_].find((id) => /sonnet/.test(id)) || [...var_][0];
        if (yedek) { bildir(`${model} bu anahtarla yok; ${yedek} seçildi`); model = yedek; }
      }
      const kalici = ls.koy(ANAHTAR_LS, v);
      a.model = model; a.web = $("#ai-web").checked; kaydet(); ciz();
      bildir(kalici ? "Anahtar çalışıyor ✦ Asistan hazır" : "Anahtar çalışıyor, ama bu cihaz kaydetmeye izin vermedi: uygulama kapanınca yeniden girmen gerekecek");
    };
  }
  let odakDonus = null;   // tam ekran pencere kapanınca odak açıldığı yere döner
  function panelAc(onDoldur) {
    const p = document.getElementById("ai-panel");
    const ilkAcilis = p.hidden;
    if (ilkAcilis && document.activeElement && document.activeElement !== document.body && !p.contains(document.activeElement)) odakDonus = document.activeElement;
    p.hidden = false; document.body.classList.add("ai-acik"); p.classList.remove("kucuk-pencere"); gorunumUygula(p); baglamCiz();
    if (ilkAcilis && gorunum() !== "dok" && (gorunum() === "tam" || !yuzenMi()) && window.KABUK) { katmanli = true; KABUK.katmanAc(() => panelKapat(true)); }
    bilgiYukle().then(() => { dizinKur(); if (AI.mesajlar.length && !AI.mesgul) ciz(); }).catch(() => { /* bilgi yüklenemezse dersler yine aranır */ });
    ciz();
    if (onDoldur) { const g = $("#ai-girdi"); if (g) { g.value = onDoldur; g.focus(); g.setSelectionRange(g.value.length, g.value.length); } }
    else setTimeout(() => $("#ai-girdi")?.focus(), 50);
  }
  let katmanli = false;
  function panelKapat(geriden) {
    const p = document.getElementById("ai-panel"); if (p.hidden) return;
    p.hidden = true; zorlaTam = false; document.body.classList.remove("ai-acik", "ai-dok", "ai-tam");
    const uy = document.getElementById("uygulama"); if (uy) uy.inert = false;
    if (odakDonus && document.contains(odakDonus)) { try { odakDonus.focus({ preventScroll: true }); } catch (e) { /* yok */ } } odakDonus = null;
    if (katmanli) { katmanli = false; if (!geriden && window.KABUK) KABUK.katmanKapat(); }
  }
  const MOD_LS = "ai_gorunum";
  /* 6.5 (S03): asistan canlı soru kontrollerinin üstüne binmez. Yan sütun ancak içerik ≥ 480 px ve panel ≥ 320 px
     sığıyorsa açılır; sığmazsa tam ekran pencere olur (kapatınca odak geri döner, taslak korunur).
     Yüzen pencere yalnızca kullanıcı açıkça seçerse ve geniş, fareli ekranda kullanılır. */
  function dokGenisligi() {
    const yan = document.getElementById("yan"); const ray = yan && getComputedStyle(yan).position !== "fixed" ? yan.getBoundingClientRect().width : 0;
    return Math.min(420, Math.floor(innerWidth - ray - 480 - 40));
  }
  let zorlaTam = false;   // 6.7: üst çubuktaki "Sohbet" düğmesi bu açılış için tam ekran ister; kalıcı tercihi değiştirmez
  function gorunum() {
    if (zorlaTam) return "tam";
    const m = ls.al(MOD_LS);
    if (m === "yuzen" && yuzenMi()) return "yuzen";
    if (m === "tam") return "tam";
    return dokGenisligi() >= 320 ? "dok" : "tam";
  }
  function gorunumUygula(p) {
    const m = gorunum();
    if (m === "dok") document.documentElement.style.setProperty("--sag-gen", dokGenisligi() + "px");
    document.body.classList.toggle("ai-dok", m === "dok"); document.body.classList.toggle("ai-tam", m === "tam");
    const uy = document.getElementById("uygulama"); if (uy) uy.inert = m === "tam";   // tam ekranda arkadaki kontroller klavyeyle de erişilemez
    const uyg = document.getElementById("uygulama");
    if (m === "dok") { if (p.parentElement !== uyg) uyg.appendChild(p); p.classList.remove("yuzen", "kucuk-pencere"); p.style.cssText = ""; }
    else { if (p.parentElement !== document.body) document.body.appendChild(p); if (m === "tam") { p.classList.remove("yuzen", "kucuk-pencere"); p.style.cssText = ""; } else yerlestir(p); }
    document.querySelectorAll("#ai-mod button").forEach((b) => b.classList.toggle("aktif", b.dataset.m === m));
    const mdg = document.getElementById("ai-mod"); if (mdg) mdg.hidden = !yuzenMi();
  }
  function baglamCiz() {
    const k = document.getElementById("ai-baglam"); if (!k) return;
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0]; const [a, b] = h.split("/");
    let ad = "";
    if (a === "kavram" && window.KAVRAMLAR) ad = (window.KAVRAMLAR.find((x) => x.id === b) || {}).baslik || ""; else if (a === "modul" && MOD[b]) ad = MOD[b].baslik; else if (a === "oku" && D.kitaplar[b]) ad = kitapAdi(b) + " — orijinal metin"; else if (a === "kitap" && D.kitaplar[b]) ad = kitapAdi(b);
    k.innerHTML = ad ? (AI.baglamKapali ? `<span class="etiket">Sayfa bağlamı gönderilmiyor <button data-bg="ac" title="Bağlamı ekle">＋</button></span>` : `<span class="etiket" title="Modele gönderilen bağlam: bu sayfanın dersleri / metni">Bağlam: <span data-icerik>${esc(ad)}</span> <button data-bg="kapat" title="Bağlamı kaldır">✕</button></span>`) : "";
    k.innerHTML += AI.ekler.map((e, i) => `<span class="etiket" title="${esc(String(e.metin || "").slice(0, 240))}">${esc(e.tur)}: <span data-icerik>${esc(e.ad.length > 42 ? e.ad.slice(0, 42) + "…" : e.ad)}</span> <button data-ek="${i}" title="Bu parçayı bağlamdan kaldır" aria-label="Kaldır">✕</button></span>`).join("");
    k.querySelectorAll("[data-bg]").forEach((x) => x.onclick = () => { AI.baglamKapali = x.dataset.bg === "kapat"; baglamCiz(); });
    k.querySelectorAll("[data-ek]").forEach((x) => x.onclick = () => { AI.ekler.splice(+x.dataset.ek, 1); baglamCiz(); });
  }
  function baglamEkle(ek) {   // {tur, ad, metin}; aynı ad ikinci kez eklenmez
    if (!ek || !ek.ad) return;
    if (!AI.ekler.some((e) => e.ad === ek.ad && e.tur === ek.tur)) AI.ekler.push({ tur: ek.tur || "not", ad: String(ek.ad), metin: String(ek.metin || "") });
    if (AI.ekler.length > 8) AI.ekler.shift();
    baglamCiz();
  }
  addEventListener("hashchange", () => { if (!document.getElementById("ai-panel")?.hidden) baglamCiz(); });
  window.asistanAc = panelAc;
  window.asistanSohbet = () => { const p = document.getElementById("ai-panel"); if (!p) return; if (!p.hidden && zorlaTam) { panelKapat(); return; } zorlaTam = true; if (p.hidden) panelAc(); else { gorunumUygula(p); if (window.KABUK && !katmanli) { katmanli = true; KABUK.katmanAc(() => panelKapat(true)); } } };
  window.asistanBaglamEkle = (ek) => { baglamEkle(ek); };
  window.asistanGonder = (metin, secenek = {}) => {   // öğretmen eylemleri: paneli açar ve hemen gönderir
    panelAc();
    if (secenek.ekler) secenek.ekler.forEach(baglamEkle);
    if (!ls.al(ANAHTAR_LS)) { const g = $("#ai-girdi"); if (g) g.value = metin; return; }
    gonder(metin, secenek);
  };
  window.asistanDurdur = durdur;
  window.asistanFotoEkle = (dosyalar) => { panelAc(); fotoEkle(dosyalar); };
  window.asistanGorselAra = (q, k, n) => gorselAra(q, k, n).map((g) => [g.anahtar, g.baslik, g.aciklama.slice(0, 90)]);   // test ve hata ayıklama için
  addEventListener("online", () => ciz()); addEventListener("offline", () => ciz());
  window.asistanAyar = () => { panelAc(); const kutu = document.getElementById("ai-akis"); kutu.innerHTML = kurulumHtml(); kurulumBagla(); };

  /* ---------- yüzen pencere (masaüstü): sürükle, boyutlandır, küçült ---------- */
  const PENCERE_LS = "ai_pencere";
  const yuzenMi = () => !window.ANDROID && window.innerWidth >= 760 && !matchMedia("(pointer: coarse)").matches;
  function geo() { try { return JSON.parse(ls.al(PENCERE_LS) || "null"); } catch (e) { return null; } }
  function yerlestir(p) {
    p.classList.toggle("yuzen", yuzenMi());
    if (!yuzenMi()) { p.style.cssText = ""; return; }
    const W = innerWidth, H = innerHeight; const g = geo() || {};
    const w = Math.min(Math.max(g.w || 430, 320), W - 16), h = Math.min(Math.max(g.h || Math.min(640, H - 120), 260), H - 16);
    const x = Math.min(Math.max(g.x ?? W - w - 24, 8), W - w - 8), y = Math.min(Math.max(g.y ?? H - h - 24, 8), H - 48);
    Object.assign(p.style, { left: x + "px", top: y + "px", width: w + "px", height: p.classList.contains("kucuk-pencere") ? "" : h + "px" });
  }
  function geoKaydet(p) {
    if (!p.classList.contains("yuzen")) return; const r = p.getBoundingClientRect(); const eski = geo() || {};
    ls.koy(PENCERE_LS, JSON.stringify({ x: Math.round(r.left), y: Math.round(r.top), w: Math.round(r.width), h: p.classList.contains("kucuk-pencere") ? eski.h : Math.round(r.height) }));
  }
  function pencereKur(p) {
    const ust = p.querySelector(".ai-ust");
    ust.addEventListener("pointerdown", (e) => {
      if (!p.classList.contains("yuzen") || e.target.closest("button") || e.button !== 0) return;
      e.preventDefault(); const r = p.getBoundingClientRect(); const dx = e.clientX - r.left, dy = e.clientY - r.top;
      p.classList.add("tasiniyor"); ust.setPointerCapture(e.pointerId);
      const hareket = (ev) => { p.style.left = Math.min(Math.max(ev.clientX - dx, 8 - r.width + 80), innerWidth - 80) + "px"; p.style.top = Math.min(Math.max(ev.clientY - dy, 0), innerHeight - 40) + "px"; };
      const bitir = () => { p.classList.remove("tasiniyor"); ust.removeEventListener("pointermove", hareket); ust.removeEventListener("pointerup", bitir); ust.removeEventListener("pointercancel", bitir); geoKaydet(p); };
      ust.addEventListener("pointermove", hareket); ust.addEventListener("pointerup", bitir); ust.addEventListener("pointercancel", bitir);
    });
    ust.addEventListener("dblclick", (e) => { if (!e.target.closest("button") && p.classList.contains("yuzen")) kucult(p); });
    // köşeden boyutlandırma (CSS resize) bitince kaydet
    let zaman; new ResizeObserver(() => { if (p.hidden || p.classList.contains("kucuk-pencere")) return; clearTimeout(zaman); zaman = setTimeout(() => geoKaydet(p), 300); }).observe(p);
    addEventListener("resize", () => { if (!p.hidden) gorunumUygula(p); });
  }
  function kucult(p) {
    const k = p.classList.toggle("kucuk-pencere");
    if (k) { geoKaydet(p); p.style.height = ""; } else yerlestir(p);
    document.getElementById("ai-kucult").textContent = k ? "▢" : "–"; document.getElementById("ai-kucult").title = k ? "Büyüt" : "Küçült";
    if (!k) { const kutu = document.getElementById("ai-akis"); kutu.scrollTop = kutu.scrollHeight; }
  }

  function kur() {
    const d = document.createElement("button"); d.id = "ai-dugme"; d.title = "Asistana sor"; d.innerHTML = "✦<span>Sor</span>";
    const p = document.createElement("aside"); p.id = "ai-panel"; p.hidden = true;
    p.innerHTML = `<div class="ai-ust"><b>✦ Asistan</b><span class="soluk kucuk" id="ai-model-ad"></span><span class="ara-bosluk"></span>
        <span class="segment" id="ai-mod" title="Görünüm"><button data-m="yuzen" title="Yüzen pencere">▣</button><button data-m="dok" title="Sağa sabitle">▥</button><button data-m="tam" title="Tam ekran">⛶</button></span><button class="dugme kucuk" id="ai-yeni" title="Yeni sohbet">Yeni</button><button class="dugme kucuk" id="ai-ayar" title="Ayarlar">⚙</button><button class="dugme kucuk" id="ai-kucult" title="Küçült" aria-label="Küçült">–</button><button class="dugme kucuk" id="ai-kapat" aria-label="Kapat">✕</button></div>
      <div id="ai-akis"></div>
      <div class="ai-baglam" id="ai-baglam"></div>
      <div class="ai-fotolar" id="ai-fotolar" hidden></div>
      <form id="ai-form"><button class="dugme" type="button" id="ai-foto-ekle" title="Fotoğraf ekle (yapıştırabilir ya da sürükleyebilirsin de)" aria-label="Fotoğraf ekle">🖼</button><input type="file" id="ai-foto-dosya" accept="image/*" multiple hidden><textarea id="ai-girdi" rows="2" placeholder="Kitaplarına sor ya da fotoğraf ekle…"></textarea><button class="dugme ana" type="submit">Gönder</button></form>`;
    document.body.append(d, p);
    pencereKur(p);
    d.onclick = () => (p.hidden ? panelAc() : panelKapat());
    const ya = document.getElementById("yan-ai"); if (ya) ya.onclick = () => (p.hidden ? panelAc() : panelKapat());   // 6.5 (S04): kalıcı yer: kenar çubuğu
    $("#ai-kapat").onclick = () => panelKapat();
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && !p.hidden && document.body.classList.contains("ai-tam") && !document.querySelector(".palet, .alt-sayfa")) panelKapat(); });   // 6.7: tam ekran sohbet Esc ile kapanır
    $("#ai-mod").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; zorlaTam = false; ls.koy(MOD_LS, b.dataset.m); gorunumUygula(p); };
    $("#ai-kucult").onclick = () => (p.classList.contains("yuzen") ? kucult(p) : panelKapat());
    d.innerHTML = '<span class="yildiz">✦</span><span>Sor</span>';
    $("#ai-yeni").onclick = () => { AI.mesajlar = []; AI.hata = ""; AI.foto = []; fotoCiz(); kaydetSohbet(); ciz(); };
    $("#ai-ayar").onclick = () => { const kutu = document.getElementById("ai-akis"); kutu.innerHTML = kurulumHtml(); kurulumBagla(); };
    $("#ai-form").onsubmit = (e) => { e.preventDefault(); const g = $("#ai-girdi"); const v = g.value; g.value = ""; gonder(v); };
    $("#ai-girdi").onkeydown = (e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); $("#ai-form").requestSubmit(); } };
    $("#ai-foto-ekle").onclick = () => $("#ai-foto-dosya").click();
    $("#ai-foto-dosya").onchange = (e) => { fotoEkle(e.target.files); e.target.value = ""; };
    $("#ai-girdi").addEventListener("paste", (e) => { const l = [...(e.clipboardData?.files || [])].filter((f) => /^image\//.test(f.type)); if (l.length) { e.preventDefault(); fotoEkle(l); } });
    p.addEventListener("dragover", (e) => { if ([...(e.dataTransfer?.items || [])].some((i) => i.kind === "file")) { e.preventDefault(); p.classList.add("surukle"); } });
    p.addEventListener("dragleave", (e) => { if (!p.contains(e.relatedTarget)) p.classList.remove("surukle"); });
    p.addEventListener("drop", (e) => { if (!e.dataTransfer?.files?.length) return; e.preventDefault(); p.classList.remove("surukle"); fotoEkle(e.dataTransfer.files); });
    document.getElementById("ai-akis").addEventListener("click", (e) => {
      const fig = e.target.closest(".ai-gorsel");
      if (fig) { const l = [...document.querySelectorAll("#ai-akis .ai-gorsel")]; isikKutusu(l.map((f) => ({ yol: f.dataset.gyol, baslik: f.dataset.gbas })), l.indexOf(fig)); return; }
      const bf = e.target.closest(".ai-ben-foto img");
      if (bf) { const k = document.createElement("div"); k.className = "ai-foto-buyuk"; k.setAttribute("role", "dialog"); k.setAttribute("aria-label", "Fotoğraf"); k.innerHTML = `<img src="${bf.src}" alt="Gönderdiğin fotoğraf"><button type="button" class="dugme kucuk" aria-label="Kapat">✕ Kapat</button>`; k.onclick = () => k.remove(); document.body.append(k); return; }
      const a = e.target.closest(".ai-kaynak"); if (!a) return;
      if (a.dataset.sayfaKod) {
        e.preventDefault();
        const kod = a.dataset.sayfaKod, no = +a.dataset.sayfaNo; const liste = D.kitaplar[kod]?.sayfalar || [];
        const i = liste.findIndex((y) => +((y.match(/s(\d+)\./) || [])[1]) === no);
        if (i >= 0) isikKutusu(liste.map((y) => ({ yol: y, baslik: `${kitapAdi(kod)} — sayfa ${+y.match(/s(\d+)\./)[1]}` })), i); else bildir("Bu sayfanın görüntüsü yok");
      } else if (a.dataset.ders !== undefined && typeof bekleyenDers !== "undefined") { bekleyenDers = +a.dataset.ders; }
      if (!p.classList.contains("yuzen") && !a.dataset.sayfaKod) panelKapat();
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", kur); else kur();
})();
