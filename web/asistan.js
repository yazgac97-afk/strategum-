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
  const AI = { mesajlar: [], mesgul: false, hata: "", ekler: [], iptal: null };   // ekler: kullanıcının tek tek kaldırabildiği bağlam parçaları (yalnız bellekte)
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
  function aracCalistir(ad, girdi) {
    if (ad === "kitaplarda_ara") {
      const s = ara(girdi.sorgu || "", girdi.kitap || null);
      if (!s.length) return "Sonuç bulunamadı. Farklı (İngilizce ya da Türkçe) anahtar kelimelerle tekrar ara.";
      return s.map((d) => `[[kaynak:${d.kod}/${d.ref}]] ${kitapAdi(d.kod)} — ${d.ders ? "uygulamadaki ders: " : ""}${d.baslik}\n${kesit(d.metin, girdi.sorgu)}`).join("\n\n---\n\n");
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

- Kitaptan gelen bilgiyi (yazarın görüşü) kendi açıklamandan ayır: kitaptan gelen her cümleye kaynak etiketi koy; etiketsiz cümleler senin açıklaman sayılır. Uygulamanın "Strategum özgün örneği" diye işaretlediği örnekleri kitap alıntısı gibi sunma.${ogretmenEki}

Şu anki bağlam:\n${AI.baglamKapali ? "(Kullanıcı sayfa bağlamını bu sohbet için kapattı.)" : baglam()}${eklerMetni()}`;
  }

  /* ---------- API ---------- */
  async function cagir(govde) {
    const anahtar = ls.al(ANAHTAR_LS);
    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "content-type": "application/json", "x-api-key": anahtar, "anthropic-version": "2023-06-01", "anthropic-dangerous-direct-browser-access": "true" },
      body: JSON.stringify(govde),
      signal: AI.iptal ? AI.iptal.signal : undefined,
    });
    let j = null; try { j = await r.json(); } catch (e) { /* yok */ }
    if (!r.ok) throw new Error(hataCevir(r.status, j?.error?.message, j?.error?.type));
    return j;
  }
  function araclar() {
    const t = [
      { name: "kitaplarda_ara", description: "Uygulamadaki kitapların tam metninde ve uygulamanın Türkçe derslerinde arama yapar; en ilgili pasajları kaynak etiketleriyle döndürür.", input_schema: { type: "object", properties: { sorgu: { type: "string", description: "Arama kelimeleri (İngilizce ya da Türkçe)" }, kitap: { type: "string", description: "İsteğe bağlı kitap kodu: " + Object.keys(D.kitaplar).join(", ") } }, required: ["sorgu"] } },
      { name: "modul_oku", description: "Bir modülün bütün derslerini getirir.", input_schema: { type: "object", properties: { modul_id: { type: "string" } }, required: ["modul_id"] } },
    ];
    if (ayar().web) t.push({ type: "web_search_20250305", name: "web_search", max_uses: 4 });
    return t;
  }
  function kaydetSohbet() {
    let m = AI.mesajlar; if (m.length > 40) m = m.slice(-40); while (m.length && (typeof m[0].content !== "string")) m = m.slice(1);
    AI.mesajlar = m; ls.koy(SOHBET_LS, JSON.stringify(m));
  }
  function taslakGeriKoy(metin) { const g = document.getElementById("ai-girdi"); if (g && !g.value) g.value = metin; }
  async function gonder(metin, secenek = {}) {
    if (AI.mesgul || !metin.trim()) return;
    if (document.body.classList.contains("sinav-modu")) { AI.hata = "Sınav modundasın: asistan ve ipuçları sınav bitene kadar kapalı."; taslakGeriKoy(metin); ciz(); return; }
    if (navigator.onLine === false) { AI.hata = "Çevrimdışısın. Mesajın taslak olarak kutuda duruyor; bağlantı gelince yeniden gönder."; taslakGeriKoy(metin); ciz(); return; }
    ogretmenEki = secenek.ogretmen ? "\n\nÖğretmen eylemi (" + secenek.ogretmen.ad + "): " + secenek.ogretmen.talimat : "";
    AI.mesgul = true; AI.hata = ""; AI.iptal = typeof AbortController === "function" ? new AbortController() : null;
    AI.mesajlar.push({ role: "user", content: metin.trim() });
    ciz();
    try {
      for (let tur = 0; tur < 10; tur++) {
        const j = await cagir({ model: ayar().model, max_tokens: 3000, system: sistem(), tools: araclar(), messages: AI.mesajlar });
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
        const son = AI.mesajlar.pop(); if (son.role === "user" && typeof son.content === "string") { $("#ai-girdi") && ($("#ai-girdi").value = son.content); break; }
      }
    }
    AI.mesgul = false; AI.iptal = null; ogretmenEki = ""; kaydetSohbet(); ciz();
  }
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
    h = h.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
    h = h.replace(/\*\*([^*]+)\*\*/g, "<b>$1</b>").replace(/(^|[^*])\*([^*\n]+)\*/g, "$1<i>$2</i>");
    const satirlar = h.split("\n"); let out = "", liste = false;
    for (const s of satirlar) {
      const m = /^\s*(?:[-•*]|\d+\.)\s+(.*)$/.exec(s);
      if (m) { if (!liste) { out += "<ul>"; liste = true; } out += `<li>${m[1]}</li>`; continue; }
      if (liste) { out += "</ul>"; liste = false; }
      const b = /^#{1,4}\s+(.*)$/.exec(s);
      if (b) out += `<h4>${b[1]}</h4>`; else if (s.trim()) out += `<p>${s}</p>`;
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
      } else if (b.type === "tool_use") html += `<div class="ai-arac">📚 Kitaplarda aranıyor: <i>${esc(b.input?.sorgu || b.input?.modul_id || "")}</i></div>`;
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
      else if (m.role === "assistant") { const ic = asistanHtml(m.content); if (ic) html += `<div class="ai-mesaj o"><div class="ai-tur"><span class="kv-etiket ai" title="Bu yanıt dil modeli tarafından üretildi. Kitaptan gelen bilgiler kaynak etiketleriyle gösterilir.">✦ Model üretimi</span></div>${ic}</div>`; }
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
  function panelAc(onDoldur) {
    const p = document.getElementById("ai-panel");
    const ilkAcilis = p.hidden;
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
    p.hidden = true; document.body.classList.remove("ai-acik", "ai-dok", "ai-tam");
    if (katmanli) { katmanli = false; if (!geriden && window.KABUK) KABUK.katmanKapat(); }
  }
  const MOD_LS = "ai_gorunum";
  function gorunum() { const m = ls.al(MOD_LS) || "yuzen"; return yuzenMi() ? m : "tam"; }
  function gorunumUygula(p) {
    const m = gorunum();
    document.body.classList.toggle("ai-dok", m === "dok"); document.body.classList.toggle("ai-tam", m === "tam" && yuzenMi());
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
  window.asistanBaglamEkle = (ek) => { baglamEkle(ek); };
  window.asistanGonder = (metin, secenek = {}) => {   // öğretmen eylemleri: paneli açar ve hemen gönderir
    panelAc();
    if (secenek.ekler) secenek.ekler.forEach(baglamEkle);
    if (!ls.al(ANAHTAR_LS)) { const g = $("#ai-girdi"); if (g) g.value = metin; return; }
    gonder(metin, secenek);
  };
  window.asistanDurdur = durdur;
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
      <form id="ai-form"><textarea id="ai-girdi" rows="2" placeholder="Kitaplarına sor… (Enter gönderir, Shift+Enter yeni satır)"></textarea><button class="dugme ana" type="submit">Gönder</button></form>`;
    document.body.append(d, p);
    pencereKur(p);
    d.onclick = () => (p.hidden ? panelAc() : panelKapat());
    $("#ai-kapat").onclick = () => panelKapat();
    $("#ai-mod").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; ls.koy(MOD_LS, b.dataset.m); gorunumUygula(p); };
    $("#ai-kucult").onclick = () => (p.classList.contains("yuzen") ? kucult(p) : panelKapat());
    d.innerHTML = '<span class="yildiz">✦</span><span>Sor</span>';
    $("#ai-yeni").onclick = () => { AI.mesajlar = []; AI.hata = ""; kaydetSohbet(); ciz(); };
    $("#ai-ayar").onclick = () => { const kutu = document.getElementById("ai-akis"); kutu.innerHTML = kurulumHtml(); kurulumBagla(); };
    $("#ai-form").onsubmit = (e) => { e.preventDefault(); const g = $("#ai-girdi"); const v = g.value; g.value = ""; gonder(v); };
    $("#ai-girdi").onkeydown = (e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); $("#ai-form").requestSubmit(); } };
    document.getElementById("ai-akis").addEventListener("click", (e) => {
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
