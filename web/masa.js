/* =====================================================================
   STRATEGUM 6.9 — ÇALIŞMA MASASI (Shredder mantığı, modül modül)
   #/masa                → masa ana sayfası: kaldığın modül, kitap seçimi, modül modül ilerleme özeti
   #/masa/<modül>/<sekme> → özet · ana fikirler · kavramlar · argümanlar · uygula · bana öğret · test · geçmiş
   Her şey isteğe bağlı. AI anahtarı yoksa özet, kavramlar, testler ve "bana öğret" derslerin kendi
   cümlelerinden bilgisayarda üretilir; AI varsa daha derin sürümler ve yeni soru türleri açılır.
   AI sonuçları bu cihazda saklanır (aynı işi ikinci kez ödememek için), son 3 sürüm tutulur.
   ===================================================================== */
(function () {
  "use strict";
  const $1 = (s, k = document) => k.querySelector(s);
  const enMi = () => !!(window.DIL && DIL.get().ai === "en");
  const katla = (s) => String(s || "").toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i");
  const DUR = new Set("ve veya ile bir bu su o da de ki mi mu ne icin gibi daha en cok az her hic kadar sonra once ama fakat yani olarak olan icin kitap kitaba yazar yazara gore the a an of to in and or is are be for on with as by at from that this it its".split(" "));
  const kel = (s) => katla(s).split(/[^a-z0-9]+/).filter((w) => w.length >= 4 && !DUR.has(w));
  const cumleler = (s) => String(s || "").replace(/\s+/g, " ").split(/(?<=[.!?…])\s+(?=[A-ZÇĞİÖŞÜ“"(])/).map((x) => x.trim()).filter((x) => x.length > 25);

  /* ---------- AI sonuç deposu (cihazda) ---------- */
  const DEPO = "strategum_masa_v1";
  const depo = () => { try { return JSON.parse(localStorage.getItem(DEPO) || "{}"); } catch (e) { return {}; } };
  function depoYaz(d) {
    try {
      let s = JSON.stringify(d);
      while (s.length > 3_500_000) { const en = Object.entries(d).sort((a, b) => (a[1]._t || 0) - (b[1]._t || 0))[0]; if (!en) break; delete d[en[0]]; s = JSON.stringify(d); }
      localStorage.setItem(DEPO, s);
    } catch (e) { /* depo dolu ya da kapalı: sonuç bu oturumda görünür */ }
  }
  const surumler = (mid, k) => depo()[mid]?.[k] || [];
  function sonucYaz(mid, k, veri, model) {
    const d = depo(); const m = (d[mid] ||= {}); const l = (m[k] ||= []);
    l.unshift({ t: Date.now(), model, veri }); if (l.length > 3) l.length = 3; m._t = Date.now(); depoYaz(d);
  }
  function sonucSil(mid) { const d = depo(); delete d[mid]; depoYaz(d); }

  /* ---------- masa kayıtları (ilerleme dosyasında: testler, anlatımlar) ---------- */
  const masaP = () => { const a = (P.masa ||= { testler: [], anlatim: [], son: null }); a.testler ||= []; a.anlatim ||= []; return a; };

  /* ---------- modül ilerlemesi ---------- */
  function ilerleme(m) {
    const p = mp(m.id); const ders = m.dersler.length || 1;
    const okuma = Math.min(1, p.okunan.length / ders);
    const qid = [...m.sorular.map((_, i) => `${m.id}:s${i}`), ...m.senaryolar.map((_, i) => `${m.id}:c${i}`), ...m.gorsel_sorular.map((_, i) => `${m.id}:g${i}`)];
    const cozulen = qid.filter((q) => P.sorular[q]); const dogru = cozulen.filter((q) => !P.sorular[q].hata);
    const kartId = m.kartlar.map((_, i) => `${m.id}:k${i}`); const ogrenilen = kartId.filter((k) => P.kartlar[k] && (P.kartlar[k].tekrar || 0) >= 1).length;
    const testler = masaP().testler.filter((t) => t.mid === m.id); const enIyi = testler.reduce((a, t) => Math.max(a, t.yuzde), 0);
    const anlatim = masaP().anlatim.filter((a) => a.mid === m.id);
    const ozetVar = ["ozet:kisa", "ozet:orta", "ozet:ayrintili", "ozet:kolay", "ozet:cocuk"].some((k) => surumler(m.id, k).length);
    const soru = qid.length ? cozulen.length / qid.length : null;
    const isabet = cozulen.length ? dogru.length / cozulen.length : null;
    const kart = kartId.length ? ogrenilen / kartId.length : null;
    const parcalar = [okuma, soru ?? okuma, kart ?? okuma, anlatim.length ? 1 : 0];
    const genel = Math.round((parcalar[0] * 0.35 + parcalar[1] * 0.3 + parcalar[2] * 0.2 + parcalar[3] * 0.15) * 100);
    return { okuma, soru, isabet, kart, testSay: testler.length, enIyi, anlatimSay: anlatim.length, ozetVar, genel, okunan: p.okunan.length, ders: m.dersler.length, cozulen: cozulen.length, qSay: qid.length, ogrenilen, kSay: kartId.length };
  }
  window.masaIlerleme = ilerleme;
  function siradaki(m, il) {
    if (il.okuma < 1) return { yazi: t("Dersleri oku"), neden: `${il.okunan} / ${il.ders} ${t("ders okundu")}`, link: `#/modul/${m.id}/ogren` };
    if (!il.ozetVar) return { yazi: t("Özeti çıkar"), neden: t("Modülü tek bakışta toparla"), link: `#/masa/${m.id}/ozet` };
    if (il.soru !== null && il.soru < 0.6) return { yazi: t("Test çöz"), neden: `${il.cozulen} / ${il.qSay} ${t("soru çözüldü")}`, link: `#/masa/${m.id}/test` };
    if (!il.anlatimSay) return { yazi: t("Bana öğret"), neden: t("Kendi cümlelerinle anlat, eksiklerini gör"), link: `#/masa/${m.id}/ogret` };
    if (il.isabet !== null && il.isabet < 0.75) return { yazi: t("Hatalarını kapat"), neden: `%${Math.round(il.isabet * 100)} ${t("isabet")}`, link: `#/masa/${m.id}/test` };
    return { yazi: t("Kartlarla pekiştir"), neden: `${il.ogrenilen} / ${il.kSay} ${t("kart")}`, link: `#/modul/${m.id}/kartlar` };
  }
  const halka = (y, b = 44) => `<span class="masa-halka" style="--p:${Math.round(y)};--b:${b}px"><b>${Math.round(y)}</b></span>`;
  const cubuk = (ad, v, alt) => `<div class="masa-cubuk"><span>${ad}</span><i><em style="width:${v === null ? 0 : Math.round(v * 100)}%"></em></i><small>${v === null ? "—" : alt}</small></div>`;

  /* ---------- AI yardımcıları ---------- */
  const anahtarVar = () => !!(window.AI_ANAHTAR_VAR && AI_ANAHTAR_VAR() && !(P.ai_kullanim?.kapali));
  const masaModel = () => P.ayarlar.ai?.masa_model || (window.AI_MODEL ? AI_MODEL() : "claude-sonnet-5-5");
  function modulMetni(m, dersler = null, sinir = 70000) {
    const l = m.dersler.map((d, i) => [d, i]).filter(([, i]) => !dersler || dersler.includes(i));
    let s = l.map(([d, i]) => `[D${i + 1}] ${d.baslik}\n${d.metin}\n${(d.noktalar || []).map((n) => "- " + n).join("\n")}`).join("\n\n");
    if (!dersler && m.puf?.length) s += `\n\n[PÜF NOKTALARI]\n${m.puf.map((x) => "- " + (typeof x === "string" ? x : x.metin || JSON.stringify(x))).join("\n")}`;
    return s.length > sinir ? s.slice(0, sinir) + "\n[…metin uzunluk sınırında kesildi]" : s;
  }
  const sistem = (m) => (enMi()
    ? `You are the study desk of Strategum, a personal learning app. The user (Eray) is studying the module "${m.baslik}" from the book "${kitapAd(m.kitap)}". Use ONLY the module text given; lessons are tagged [D1], [D2]…. Cite lesson numbers for every claim. When you go beyond the text, mark it as inference. Never invent page numbers, quotes or studies. Write in clear, warm, professional English. Return only what is asked.`
    : `Sen Strategum adlı kişisel öğrenme uygulamasının çalışma masasısın. Kullanıcı (Eray) "${kitapAd(m.kitap)}" kitabının "${m.baslik}" modülünü çalışıyor. YALNIZCA verilen modül metnine dayan; dersler [D1], [D2]… diye etiketli. Her iddia için ders numarası ver. Metnin ötesine geçtiğinde bunu "çıkarım" diye işaretle. Sayfa, alıntı ya da araştırma uydurma. Sade, sıcak, profesyonel Türkçe yaz. Yalnızca isteneni döndür.`);
  async function aiIste(m, istem, { json = true, max_tokens = 6000, is } = {}) {
    if (!anahtarVar()) throw new Error(P.ai_kullanim?.kapali ? t("AI kapalı. Ayarlar > AI kullanımı'ndan açabilirsin.") : "AI_ANAHTAR_YOK");
    return AI_TEK({ sistem: sistem(m), istem, json, max_tokens, model: masaModel(), is: is || t("Çalışma masası") });
  }
  function anahtarYokHtml() {
    return `<div class="masa-uyari"><b>${t("Bu araç için AI anahtarı gerekir.")}</b> ${t("Anahtarı bir kez asistan panelinden yapıştırırsın; ücret kendi Anthropic hesabından düşer. Anahtar olmadan özet, kavramlar, testler ve “Bana öğret” derslerin kendi cümleleriyle çalışır.")}
      <button class="dugme kucuk" onclick="window.asistanAyar && asistanAyar()">${t("Anahtarı gir")}</button></div>`;
  }
  const hataHtml = (e) => String(e?.message) === "AI_ANAHTAR_YOK" ? anahtarYokHtml() : `<div class="masa-uyari hata">${esc(e?.message || String(e))}</div>`;
  const bekleHtml = (yazi) => `<div class="masa-bekle"><span class="donen"></span>${esc(yazi)}<button class="dugme kucuk hayalet" data-iptal>${t("Vazgeç")}</button></div>`;
  // kaynak çipleri: [D3] → dersi çekmecede aç
  const dersCip = (m, l) => (l || []).filter((n) => n >= 1 && n <= m.dersler.length).map((n) => `<button class="masa-cip" data-ders="${n - 1}" title="${esc(m.dersler[n - 1].baslik)}">D${n}</button>`).join("");
  const turNokta = (tur) => tur === "cikarim" || tur === "inference" ? `<span class="masa-tur cikarim" title="${t("Çıkarım: metnin ötesinde")}"></span>` : `<span class="masa-tur belge" title="${t("Modül metninden")}"></span>`;
  function md(s) {   // küçük biçimlendirici: **kalın**, - madde, [D3] çipleri, paragraflar
    const satir = esc(String(s || "")).split(/\n/);
    let html = "", liste = false;
    for (const x of satir) {
      const y = x.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
      if (/^\s*[-•*]\s+/.test(y)) { if (!liste) { html += "<ul>"; liste = true; } html += `<li>${y.replace(/^\s*[-•*]\s+/, "")}</li>`; continue; }
      if (liste) { html += "</ul>"; liste = false; }
      if (/^#{1,4}\s/.test(y)) html += `<h4>${y.replace(/^#+\s/, "")}</h4>`; else if (y.trim()) html += `<p>${y}</p>`;
    }
    if (liste) html += "</ul>";
    return html.replace(/\[D(\d+)(?:[,–-]\s*D?(\d+))*\]/g, (a) => a.match(/\d+/g).map((n) => `<button class="masa-cip" data-ders="${n - 1}">D${n}</button>`).join(""));
  }
  const surumSecici = (mid, k, i) => { const l = surumler(mid, k); if (l.length < 2) return ""; return `<span class="masa-surum">${t("Sürüm")} <button data-sur="${i + 1}" ${i + 1 >= l.length ? "disabled" : ""}>‹</button> ${l.length - i} / ${l.length} <button data-sur="${i - 1}" ${i <= 0 ? "disabled" : ""}>›</button></span>`; };
  const zaman = (ms) => new Date(ms).toLocaleString(window.DIL?.arayuz?.() === "en" ? "en-GB" : "tr-TR", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });

  /* =================== ÇEVRİMDIŞI ÜRETİCİLER (AI olmadan) =================== */
  function ozetCevrimdisi(m, mod) {
    const n = { kisa: 1, orta: 2, ayrintili: 99, bolum: 6, kolay: 2, cocuk: 1 }[mod] || 2;
    return { bolumler: m.dersler.map((d, i) => ({ baslik: d.baslik, ders: [i + 1], cumleler: ((d.noktalar?.length ? d.noktalar : cumleler(d.metin)).slice(0, mod === "ayrintili" ? 99 : n)).map((x) => ({ m: x, d: [i + 1], tur: "belge" })) })) };
  }
  function kavramCevrimdisi(m) {
    const out = []; const gor = new Set();
    m.dersler.forEach((d, i) => {
      const metin = d.metin || "";
      const ekle = (terim, tanim) => { const k = katla(terim); if (terim.length < 3 || terim.length > 48 || gor.has(k)) return; gor.add(k); out.push({ terim, tanim, ders: [i + 1] }); };
      const tb = d.baslik.split(/[:—–]/)[0].trim(); if (tb.split(" ").length <= 5) ekle(tb, (d.noktalar?.[0]) || cumleler(metin)[0] || "");
      for (const r of metin.matchAll(/[“"]([^”"]{3,40})[”"]/g)) ekle(r[1], cumleler(metin).find((c) => c.includes(r[1])) || "");
      for (const r of metin.matchAll(/\(([A-Za-z][A-Za-z \-']{2,40})\)/g)) ekle(r[1], cumleler(metin).find((c) => c.includes(r[1])) || "");
    });
    return { kavramlar: out };
  }
  function fikirCevrimdisi(m) { return { fikirler: m.dersler.map((d, i) => ({ fikir: d.baslik, dayanak: (d.noktalar || [])[0] || cumleler(d.metin)[0] || "", sonuc: (d.noktalar || [])[1] || "", sinir: "", ders: [i + 1] })) }; }

  /* =================== SAYFA ÇERÇEVESİ =================== */
  const SEKME = [["ozet", "Özet", "◧"], ["fikir", "Ana fikirler", "◆"], ["kavram", "Kavramlar", "Aa"], ["sayi", "Sayılar", "#"], ["arguman", "Argümanlar", "⚖"], ["uygula", "Uygula", "➜"], ["ogret", "Bana öğret", "✎"], ["test", "Test", "✓"], ["gecmis", "Geçmiş", "↺"]];
  let aktifIptal = null;
  function iptalEt() { if (aktifIptal) { aktifIptal.iptal = true; aktifIptal = null; } }
  window.sayfaMasa = function (mid, sekme) {
    iptalEt();
    if (!mid) return masaAna();
    const m = MOD[mid]; if (!m) { location.hash = "#/masa"; return; }
    sekme = SEKME.some((s) => s[0] === sekme) ? sekme : "ozet";
    masaP().son = { mid, sekme, t: Date.now() };
    baslikYaz(m.baslik);
    const il = ilerleme(m); const sr = siradaki(m, il);
    const l = kitapMod(m.kitap); const i = l.indexOf(m);
    ana().innerHTML = `<div class="masa" style="--kitap:${D.kitaplar[m.kitap].renk}">
      <div class="masa-ust">
        <div class="masa-ust-sol">${halka(il.genel, 56)}<div><a class="soluk kucuk" href="#/masa?kitap=${m.kitap}" data-icerik>${esc(kitapAd(m.kitap))} · ${t("modül")} ${i + 1} / ${l.length}</a>
          <h1 data-icerik>${esc(m.baslik)}</h1>
          <div class="masa-cubuklar">${cubuk(t("Okuma"), il.okuma, `${il.okunan}/${il.ders}`)}${cubuk(t("Sorular"), il.soru, `${il.cozulen}/${il.qSay}${il.isabet !== null ? ` · %${Math.round(il.isabet * 100)}` : ""}`)}${cubuk(t("Kartlar"), il.kart, `${il.ogrenilen}/${il.kSay}`)}</div></div></div>
        <div class="masa-ust-sag"><a class="masa-siradaki" href="${sr.link}"><small>${t("Sıradaki adım")}</small><b>${esc(sr.yazi)} →</b><span>${esc(sr.neden)}</span></a>
          <div class="satir">${i > 0 ? `<a class="dugme kucuk" href="#/masa/${l[i - 1].id}/${sekme}" title="${t("Önceki modül")}">‹</a>` : ""}<a class="dugme kucuk" href="#/modul/${m.id}/ogren">📖 ${t("Dersler")}</a>${i < l.length - 1 ? `<a class="dugme kucuk" href="#/masa/${l[i + 1].id}/${sekme}" title="${t("Sonraki modül")}">›</a>` : ""}</div></div>
      </div>
      <nav class="masa-sekme" role="tablist">${SEKME.map(([s, ad, ic]) => `<a role="tab" href="#/masa/${m.id}/${s}" class="${s === sekme ? "aktif" : ""}" aria-selected="${s === sekme}"><i>${ic}</i>${t(ad)}</a>`).join("")}</nav>
      <div id="masa-govde" class="masa-govde"></div></div>`;
    const g = $1("#masa-govde");
    g.addEventListener("click", (e) => { const c = e.target.closest("[data-ders]"); if (c) { e.preventDefault(); dersCekmecesi(m, null, { i: +c.dataset.ders, donusYazi: t("Kapat") }); } });
    ({ ozet: sOzet, fikir: sFikir, kavram: sKavram, arguman: sArguman, uygula: sUygula, ogret: sOgret, test: sTest, gecmis: sGecmis, sayi: sSayi }[sekme])(m, g);
  };

  /* ---------- masa ana sayfası: modül modül ilerleme ---------- */
  function masaAna() {
    baslikYaz(t("Çalışma masası"));
    const q = new URLSearchParams(location.hash.split("?")[1] || "");
    const kitaplar = kitapSirali();
    const son = masaP().son && MOD[masaP().son.mid] ? MOD[masaP().son.mid] : (P.son?.mid && MOD[P.son.mid] ? MOD[P.son.mid] : null);
    const kid = q.get("kitap") || (son ? son.kitap : kitaplar[0][0]);
    const ml = kitapMod(kid).map((m) => ({ m, il: ilerleme(m) }));
    const ort = ml.length ? Math.round(ml.reduce((a, x) => a + x.il.genel, 0) / ml.length) : 0;
    ana().innerHTML = `<div class="masa">
      <div class="ust"><div><span class="ust-etiket">${t("Shredder mantığı")}</span><h1>${t("Çalışma masası")}</h1>
        <p class="soluk">${t("Her modül için özet, ana fikirler, kavramlar, argümanlar, uygulama, bana öğret ve test. Hepsi isteğe bağlı; AI olmadan da çalışır.")}</p></div></div>
      ${son ? `<a class="kart tik masa-devam" href="#/masa/${son.id}/${masaP().son?.sekme || "ozet"}" style="--kitap:${D.kitaplar[son.kitap].renk}">${halka(ilerleme(son).genel)}<div><small class="soluk">${t("Kaldığın yer")}</small><b data-icerik>${esc(son.baslik)}</b><span class="soluk kucuk" data-icerik>${esc(kitapAd(son.kitap))}</span></div><span class="dugme ana">${t("Devam et")}</span></a>` : ""}
      <div class="masa-kitap-sec"><label>${t("Kitap")} <select id="masa-kitap">${kitaplar.map(([k]) => `<option value="${k}" ${k === kid ? "selected" : ""}>${esc(kitapAd(k))}</option>`).join("")}</select></label>
        <span class="soluk">${t("Kitap ilerlemesi")}: <b>%${ort}</b> · ${ml.length} ${t("modül")}</span></div>
      <div class="masa-liste">${ml.map(({ m, il }, j) => `<a class="masa-satir" href="#/masa/${m.id}/ozet">
        <span class="masa-no">${j + 1}</span>
        <span class="masa-satir-ad"><b data-icerik>${esc(m.baslik)}</b>
          <span class="masa-mini"><i style="--v:${Math.round(il.okuma * 100)}%" title="${t("Okuma")}"></i><i style="--v:${il.soru === null ? 0 : Math.round(il.soru * 100)}%" title="${t("Sorular")}"></i><i style="--v:${il.kart === null ? 0 : Math.round(il.kart * 100)}%" title="${t("Kartlar")}"></i></span></span>
        <span class="masa-rozetler">${il.ozetVar ? `<span title="${t("Özet hazır")}">◧</span>` : ""}${il.testSay ? `<span title="${t("En iyi test")}">✓ ${il.enIyi}%</span>` : ""}${il.anlatimSay ? `<span title="${t("Bana öğret yapıldı")}">✎</span>` : ""}</span>
        ${halka(il.genel, 38)}</a>`).join("")}</div></div>`;
    $1("#masa-kitap").onchange = (e) => { location.hash = `#/masa?kitap=${e.target.value}`; };
  }

  /* =================== ÖZET =================== */
  const OZET_MOD = [["kisa", "Kısa"], ["orta", "Orta"], ["ayrintili", "Her ayrıntıyla"], ["bolum", "Bölüm bölüm"], ["kolay", "Kolay okunur"], ["cocuk", "12 yaşındaymışım gibi"]];
  function ozetIstemi(m, mod) {
    const tarif = { kisa: T("5–8 cümlelik tek bir özet: modülün amacı, ana noktalar, sonuç.", "One summary of 5–8 sentences: purpose, main points, conclusion."),
      orta: T("Her ders için 2–4 cümle; amaç, ana noktalar, sonuç ve sonraki derse bağ.", "2–4 sentences per lesson: purpose, main points, result and link to the next lesson."),
      ayrintili: T("Her ders için ayrı bölüm; HİÇBİR noktayı, örneği, sayıyı ya da istisnayı atlama. Uzunluk sorun değil.", "A section per lesson; skip NO point, example, number or exception. Length is fine."),
      bolum: T("Bölüm bölüm: her ders ayrı bölüm; her bölümde 3–6 kısa madde cümlesi ve bölümün tek cümlelik çıkarımı (son cümle).", "Section by section: one section per lesson; 3–6 short bullet sentences each and a one-sentence takeaway (last sentence)."),
      kolay: T("Kolay okunur: kısa cümleler, günlük dil, her ders için 2–3 cümle, teknik terimi hemen açıkla.", "Easy to read: short sentences, everyday words, 2–3 sentences per lesson, explain any term at once."),
      cocuk: T("12 yaşındaki birine anlatır gibi: basit kelimeler, somut örnekler, her ders için 1–2 cümle. Doğruluktan ödün verme.", "As if explaining to a 12-year-old: simple words, concrete examples, 1–2 sentences per lesson. Stay accurate.") }[mod];
    return `${T("Görev", "Task")}: ${tarif}\n${T("Her cümle için hangi derslerden geldiğini (sayı) ve türünü ver: belge (metinde var) ya da cikarim (metnin ötesinde).", "For every sentence give the lesson numbers and its type: belge (in the text) or cikarim (beyond the text).")}
${T("Yalnızca şu JSON'u döndür", "Return only this JSON")}: {"bolumler":[{"baslik":"…","ders":[1],"cumleler":[{"m":"…","d":[1],"tur":"belge"}]}]}\n\n${T("MODÜL METNİ", "MODULE TEXT")}:\n${modulMetni(m)}`;
  }
  function T(tr, en) { return enMi() ? en : tr; }
  function sOzet(m, g) {
    let mod = sessionStorage.getItem("masa_ozet_mod") || "orta"; let sur = 0;
    const ciz = (durum) => {
      const l = surumler(m.id, "ozet:" + mod); const s = l[sur];
      const veri = s?.veri || ozetCevrimdisi(m, mod);
      g.innerHTML = `<div class="masa-arac">
        <div class="secim-grup" id="oz-mod">${OZET_MOD.map(([v, a]) => `<button data-v="${v}" class="${v === mod ? "aktif" : ""}">${t(a)}</button>`).join("")}</div>
        <span class="ara-bosluk"></span>${s ? surumSecici(m.id, "ozet:" + mod, sur) : ""}
        <button class="dugme ana" id="oz-ai">✦ ${s ? t("Yeniden özetle") : t("AI ile özetle")}</button><button class="dugme hayalet" id="oz-kopya" title="${t("Kopyala")}">⧉</button></div>
        ${durum || ""}
        <div class="masa-bilgi soluk kucuk">${s ? `✦ ${t("AI özeti")} · ${esc(s.model)} · ${zaman(s.t)} · <span class="masa-tur belge"></span> ${t("modül metninden")} <span class="masa-tur cikarim"></span> ${t("çıkarım")}` : `${t("AI olmadan: derslerin kendi cümleleri ve önemli noktaları. AI ile özetleyince yerini akıcı bir özet alır.")}`}</div>
        <article class="masa-ozet ${mod === "bolum" ? "bolum" : ""}" id="oz-govde">${(veri.bolumler || []).map((b) => `<section><h3>${esc(b.baslik || "")} ${dersCip(m, b.ders)}</h3>${mod === "bolum" ? `<ul>${(b.cumleler || []).map((c) => `<li class="masa-cumle">${s ? turNokta(c.tur) : ""}${esc(c.m)} ${dersCip(m, c.d)}</li>`).join("")}</ul>` : `<p>${(b.cumleler || []).map((c) => `<span class="masa-cumle">${s ? turNokta(c.tur) : ""}${esc(c.m)} ${dersCip(m, c.d)}</span>`).join(" ")}</p>`}</section>`).join("")}</article>`;
      $1("#oz-mod", g).onclick = (e) => { const b = e.target.closest("button"); if (!b) return; mod = b.dataset.v; sur = 0; sessionStorage.setItem("masa_ozet_mod", mod); ciz(); };
      g.querySelectorAll("[data-sur]").forEach((b) => b.onclick = () => { sur = +b.dataset.sur; ciz(); });
      $1("#oz-kopya", g).onclick = () => kopyala($1("#oz-govde", g).innerText);
      $1("#oz-ai", g).onclick = () => calistir(m, g, () => aiIste(m, ozetIstemi(m, mod), { max_tokens: mod === "ayrintili" ? 12000 : 5000, is: t("Özet") + " · " + t(OZET_MOD.find((x) => x[0] === mod)[1]) }), (v) => { sonucYaz(m.id, "ozet:" + mod, v, masaModel()); sur = 0; ciz(); }, ciz, t("Modül okunup özetleniyor…"));
    };
    ciz();
  }
  // AI işini çalıştır: bekleme çubuğu, vazgeç, hata
  async function calistir(m, g, is, bitti, ciz, yazi) {
    const isaret = { iptal: false }; aktifIptal = isaret;
    ciz(bekleHtml(yazi));
    g.querySelector("[data-iptal]")?.addEventListener("click", () => { isaret.iptal = true; ciz(); });
    try { const v = await is(); if (isaret.iptal || !g.isConnected) return; aktifIptal = null; bitti(v); }
    catch (e) { if (isaret.iptal || !g.isConnected) return; aktifIptal = null; ciz(hataHtml(e)); }
  }

  /* =================== ANA FİKİRLER =================== */
  function sFikir(m, g) {
    let sur = 0;
    const ciz = (durum) => {
      const s = surumler(m.id, "fikir")[sur]; const veri = s?.veri || fikirCevrimdisi(m);
      g.innerHTML = `<div class="masa-arac"><span class="soluk">${t("Modülün asıl söyledikleri: fikir, dayanağı, sonucu, sınırı.")}</span><span class="ara-bosluk"></span>${s ? surumSecici(m.id, "fikir", sur) : ""}<button class="dugme ana" id="fk-ai">✦ ${s ? t("Yeniden çıkar") : t("Ana fikirleri çıkar")}</button></div>${durum || ""}
        ${s ? "" : `<div class="masa-bilgi soluk kucuk">${t("AI olmadan: her dersin başlığı ve ilk önemli noktası.")}</div>`}
        <div class="masa-fikirler">${(veri.fikirler || []).map((f, j) => `<div class="masa-fikir"><span class="masa-no">${j + 1}</span><div><b>${esc(f.fikir)}</b> ${dersCip(m, f.ders)}
          ${f.dayanak ? `<div><small>${t("Dayanağı")}</small>${esc(f.dayanak)}</div>` : ""}${f.sonuc ? `<div><small>${t("Sonucu")}</small>${esc(f.sonuc)}</div>` : ""}${f.sinir ? `<div><small>${t("Sınırı")}</small>${esc(f.sinir)}</div>` : ""}</div></div>`).join("")}</div>`;
      g.querySelectorAll("[data-sur]").forEach((b) => b.onclick = () => { sur = +b.dataset.sur; ciz(); });
      $1("#fk-ai", g).onclick = () => calistir(m, g, () => aiIste(m, `${T("Modülün ana fikirlerini çıkar (6–12 tane, önem sırasıyla). Her biri için: fikir (tek cümle), dayanak (metindeki gerekçe ya da örnek), sonuç (bu fikir doğruysa ne yapmalı / ne olur), sınır (ne zaman geçerli değil), ders numaraları.", "Extract the module's main ideas (6–12, by importance). For each: idea (one sentence), basis (reason or example in the text), consequence (what follows / what to do), limit (when it does not hold), lesson numbers.")}
${T("Yalnızca JSON", "Only JSON")}: {"fikirler":[{"fikir":"…","dayanak":"…","sonuc":"…","sinir":"…","ders":[1]}]}\n\n${modulMetni(m)}`, { is: t("Ana fikirler") }), (v) => { sonucYaz(m.id, "fikir", v, masaModel()); sur = 0; ciz(); }, ciz, t("Ana fikirler çıkarılıyor…"));
    };
    ciz();
  }

  /* =================== KAVRAMLAR =================== */
  function sKavram(m, g) {
    let sur = 0, ara = "";
    const ciz = (durum) => {
      const s = surumler(m.id, "kavram")[sur]; const veri = s?.veri || kavramCevrimdisi(m);
      const l = (veri.kavramlar || []).filter((k) => !ara || katla(k.terim + " " + k.tanim).includes(katla(ara)));
      g.innerHTML = `<div class="masa-arac"><input type="search" id="kv-ara" placeholder="${t("Kavramlarda ara")}" value="${esc(ara)}"><span class="ara-bosluk"></span>${s ? surumSecici(m.id, "kavram", sur) : ""}
        <button class="dugme" id="kv-kart" title="${t("Kavramları hızlı ezber turu olarak çalış")}">🃏 ${t("Ezber turu")}</button><button class="dugme ana" id="kv-ai">✦ ${s ? t("Yeniden çıkar") : t("Kavram sözlüğü çıkar")}</button></div>${durum || ""}
        ${s ? "" : `<div class="masa-bilgi soluk kucuk">${t("AI olmadan: ders başlıkları, tırnak içindeki ve parantezdeki terimler, geçtikleri cümleyle.")}</div>`}
        <dl class="masa-sozluk">${l.map((k) => `<div><dt>${esc(k.terim)} ${dersCip(m, k.ders)}</dt><dd>${esc(k.tanim || "")}${k.ornek ? `<em>${t("Örnek")}: ${esc(k.ornek)}</em>` : ""}</dd></div>`).join("") || `<p class="soluk">${t("Bu modülde kavram bulunamadı.")}</p>`}</dl>`;
      const a = $1("#kv-ara", g); a.oninput = () => { ara = a.value; const p = a.selectionStart; ciz(); const b = $1("#kv-ara", g); b.focus(); b.setSelectionRange(p, p); };
      g.querySelectorAll("[data-sur]").forEach((b) => b.onclick = () => { sur = +b.dataset.sur; ciz(); });
      $1("#kv-kart", g).onclick = () => ezberTuru(m, veri.kavramlar || []);
      $1("#kv-ai", g).onclick = () => calistir(m, g, () => aiIste(m, `${T("Modüldeki bütün önemli kavramları çıkar (terim, 1–2 cümlelik tanım, metindeki somut örnek, ders numaraları). İngilizce terimleri de yaz.", "Extract every important concept (term, 1–2 sentence definition, concrete example from the text, lesson numbers).")}
${T("Yalnızca JSON", "Only JSON")}: {"kavramlar":[{"terim":"…","tanim":"…","ornek":"…","ders":[1]}]}\n\n${modulMetni(m)}`, { is: t("Kavramlar") }), (v) => { sonucYaz(m.id, "kavram", v, masaModel()); sur = 0; ciz(); }, ciz, t("Kavramlar çıkarılıyor…"));
    };
    ciz();
  }
  /* =================== SAYILAR VE LİSTELER =================== */
  function sayiCevrimdisi(m) {
    const rakamlar = []; const gor = new Set();
    m.dersler.forEach((d, i) => { for (const c of [...cumleler(d.metin || ""), ...(d.noktalar || [])]) {
      if (!/\d/.test(c) || gor.has(c)) continue; gor.add(c);
      const deger = (c.match(/%\s?\d+(?:[.,]\d+)?|\d+(?:[.,]\d+)?\s?(?:%|saniye|dakika|saat|gün|hafta|ay|yıl|kez|kişi|adım|cm|metre|kg)?/i) || [""])[0].trim();
      rakamlar.push({ deger, anlam: c, ders: [i + 1] }); } });
    const listeler = m.dersler.map((d, i) => ({ baslik: d.baslik, maddeler: d.noktalar || [], ders: [i + 1] })).filter((x) => x.maddeler.length >= 3);
    return { rakamlar, listeler };
  }
  function sSayi(m, g) {
    let sur = 0;
    const ciz = (durum) => {
      const s = surumler(m.id, "sayi")[sur]; const veri = s?.veri || sayiCevrimdisi(m);
      g.innerHTML = `<div class="masa-arac"><p class="soluk">${t("Modüldeki sayılar, oranlar, süreler ve adım adım listeler, ne anlama geldikleriyle.")}</p><span class="ara-bosluk"></span>${s ? surumSecici(m.id, "sayi", sur) : ""}
        <button class="dugme ana" id="sy-ai">✦ ${s ? t("Yeniden çıkar") : t("Sayıları ve listeleri çıkar")}</button></div>${durum || ""}
        ${s ? "" : `<div class="masa-bilgi soluk kucuk">${t("AI olmadan: rakam geçen cümleler ve derslerin madde listeleri.")}</div>`}
        <section class="masa-sayilar"><h3>${t("Sayılar")}</h3>${(veri.rakamlar || []).length ? `<table class="masa-tablo"><thead><tr><th>${t("Değer")}</th><th>${t("Ne anlatıyor")}</th><th></th></tr></thead><tbody>${veri.rakamlar.map((x) => `<tr><td><b>${esc(x.deger || "—")}</b></td><td>${esc(x.anlam || "")}</td><td>${dersCip(m, x.ders)}</td></tr>`).join("")}</tbody></table>` : `<p class="soluk">${t("Bu modülde sayı geçmiyor.")}</p>`}</section>
        <section class="masa-listeler"><h3>${t("Listeler ve adımlar")}</h3>${(veri.listeler || []).map((x) => `<div class="masa-liste-kutu"><b>${esc(x.baslik || "")} ${dersCip(m, x.ders)}</b><ol>${(x.maddeler || []).map((y) => `<li>${esc(y)}</li>`).join("")}</ol></div>`).join("") || `<p class="soluk">${t("Liste bulunamadı.")}</p>`}</section>`;
      g.querySelectorAll("[data-sur]").forEach((b) => b.onclick = () => { sur = +b.dataset.sur; ciz(); });
      $1("#sy-ai", g).onclick = () => calistir(m, g, () => aiIste(m, `${T("Modüldeki bütün sayıları, oranları, süreleri, eşikleri ve sayılı listeleri/adımları çıkar. Her sayı için ne anlattığını tek cümleyle yaz. Metinde olmayan sayı uydurma.", "Extract every number, ratio, duration, threshold and numbered list/steps in the module. For each number say in one sentence what it means. Never invent numbers.")}
${T("Yalnızca JSON", "Only JSON")}: {"rakamlar":[{"deger":"…","anlam":"…","ders":[1]}],"listeler":[{"baslik":"…","maddeler":["…"],"ders":[1]}]}\n\n${modulMetni(m)}`, { is: t("Sayılar") }), (v) => { sonucYaz(m.id, "sayi", v, masaModel()); sur = 0; ciz(); }, ciz, t("Sayılar ve listeler çıkarılıyor…"));
    };
    ciz();
  }
  function ezberTuru(m, kavramlar) {
    const l = karistir(kavramlar.filter((k) => k.tanim)).slice(0, 20); if (!l.length) return bildir(t("Kavram yok."));
    let i = 0, ac = false, bilinen = 0;
    const kap = document.createElement("div");
    const as = KABUK.altSayfa({ baslik: `🃏 ${t("Ezber turu")}`, govde: kap });
    const ciz = () => {
      if (i >= l.length) { kap.innerHTML = `<div class="masa-ezber-son"><h3>${bilinen} / ${l.length}</h3><p class="soluk">${t("kavramı bildin.")}</p><button class="dugme ana" data-e="kapat">${t("Kapat")}</button></div>`; return; }
      const k = l[i];
      kap.innerHTML = `<div class="soluk kucuk">${i + 1} / ${l.length}</div><div class="masa-ezber ${ac ? "acik" : ""}"><b>${esc(k.terim)}</b>${ac ? `<p>${esc(k.tanim)}</p>${k.ornek ? `<em>${esc(k.ornek)}</em>` : ""}` : `<p class="soluk">${t("Tanımı düşün, sonra çevir.")}</p>`}</div>
        <div class="satir">${ac ? `<button class="dugme" data-e="bilmedim">${t("Bilmedim")}</button><span class="ara-bosluk"></span><button class="dugme ana" data-e="bildim">${t("Bildim")}</button>` : `<span class="ara-bosluk"></span><button class="dugme ana" data-e="cevir">${t("Çevir")}</button>`}</div>`;
    };
    kap.onclick = (e) => { const b = e.target.closest("[data-e]"); if (!b) return; const v = b.dataset.e; if (v === "cevir") ac = true; if (v === "bildim") { bilinen++; i++; ac = false; } if (v === "bilmedim") { i++; ac = false; } if (v === "kapat") return as.kapat(); ciz(); };
    ciz();
  }

  /* =================== ARGÜMANLAR =================== */
  function sArguman(m, g) {
    let sur = 0;
    const ciz = (durum) => {
      const s = surumler(m.id, "arguman")[sur]; const a = s?.veri;
      g.innerHTML = `<div class="masa-arac"><span class="soluk">${t("Yazarın ana argümanı, en güçlü hâli, en güçlü itirazlar, gizli varsayımlar ve en zayıf nokta.")}</span><span class="ara-bosluk"></span>${s ? surumSecici(m.id, "arguman", sur) : ""}<button class="dugme ana" id="ar-ai">✦ ${s ? t("Yeniden incele") : t("Argümanları çıkar")}</button></div>${durum || ""}
        ${!a ? (anahtarVar() ? `<div class="masa-bos"><p>${t("Argüman incelemesi AI ile yapılır. Düğmeye bas; sonuç bu cihazda saklanır.")}</p></div>` : anahtarYokHtml()) : `
        <div class="masa-arguman">
          <section class="ana"><small>${t("Ana argüman")}</small><p>${esc(a.ana_arguman || "")} ${dersCip(m, a.ders)}</p></section>
          <section><small>${t("En güçlü hâli")}</small><p>${esc(a.en_guclu_hali || "")}</p></section>
          <section><small>${t("Dayanakları")}</small><ul>${(a.dayanaklar || []).map((d) => `<li>${esc(d.m || d)} ${dersCip(m, d.d)}</li>`).join("")}</ul></section>
          <section><small>${t("En güçlü itirazlar")}</small><ul>${(a.itirazlar || []).map((x) => `<li>${esc(x)}</li>`).join("")}</ul></section>
          <section><small>${t("Gizli varsayımlar")}</small><ul>${(a.gizli_varsayimlar || []).map((x) => `<li><b>${esc(x.varsayim || x)}</b>${x.coker_ise ? `<br><span class="soluk">${t("Çökerse")}: ${esc(x.coker_ise)}</span>` : ""}</li>`).join("")}</ul></section>
          <section class="zayif"><small>${t("En zayıf nokta")}</small><p>${esc(a.en_zayif_nokta || "")}</p></section>
          ${a.kanit ? `<section><small>${t("Kanıt durumu")}</small><p>${esc(a.kanit)}</p></section>` : ""}
          <div class="satir"><button class="dugme kucuk" data-sor="${esc(T("Bu modülün ana argümanına en güçlü itirazı savun, sonra yazarın cevabını ver.", "Defend the strongest objection to this module's main argument, then give the author's reply."))}">⚔ ${t("İtirazı tartış")}</button><button class="dugme kucuk" data-sor="${esc(T("Bu modüldeki gizli varsayımlardan biri yanlışsa geriye ne kalır? Adım adım anlat.", "If one hidden assumption in this module is false, what remains? Step by step."))}">⚠ ${t("Bir varsayım çökerse")}</button></div>
        </div>`}`;
      g.querySelectorAll("[data-sur]").forEach((b) => b.onclick = () => { sur = +b.dataset.sur; ciz(); });
      g.querySelectorAll("[data-sor]").forEach((b) => b.onclick = () => { window.asistanBaglamEkle?.({ tur: "masa", ad: m.baslik, metin: JSON.stringify(a).slice(0, 6000) }); window.asistanGonder?.(b.dataset.sor); });
      $1("#ar-ai", g).onclick = () => calistir(m, g, () => aiIste(m, `${T("Modülün argüman yapısını incele.", "Analyse the module's argument structure.")}
${T("Yalnızca JSON", "Only JSON")}: {"ana_arguman":"…","ders":[1],"en_guclu_hali":"…","dayanaklar":[{"m":"…","d":[1]}],"itirazlar":["…"],"gizli_varsayimlar":[{"varsayim":"…","coker_ise":"…"}],"en_zayif_nokta":"…","kanit":"${T("yazarın iddialarının kanıt durumu, metinde kanıt yoksa açıkça söyle", "evidence status of the author's claims; say plainly if the text gives none")}"}\n\n${modulMetni(m)}`, { is: t("Argümanlar") }), (v) => { sonucYaz(m.id, "arguman", v, masaModel()); sur = 0; ciz(); }, ciz, t("Argümanlar inceleniyor…"));
    };
    ciz();
  }

  /* =================== UYGULA =================== */
  function sUygula(m, g) {
    const k = `uygula`;
    const ciz = (durum) => {
      const l = surumler(m.id, k);
      g.innerHTML = `<div class="masa-uygula"><p class="soluk">${t("Bir durumu anlat; modülü o duruma uygulasın: ne gözlemlemeli, ne yapmalı, neye dikkat etmeli. Sıradan bir gün, bir toplantı, bir tanışma…")}</p>
        <textarea id="uy-metin" rows="4" placeholder="${t("Örn. Yarın yeni ekibimle ilk toplantıyı yapacağım; biri sürekli kollarını kavuşturuyor…")}"></textarea>
        <div class="satir"><div class="secim-grup" id="uy-tur"><button data-v="uygula" class="aktif">${t("Duruma uygula")}</button><button data-v="nasil">${t("Bunu nasıl kullanırım?")}</button><button data-v="plan">${t("7 günlük alıştırma planı")}</button></div><span class="ara-bosluk"></span><button class="dugme ana" id="uy-git">✦ ${t("Uygula")}</button></div>
        ${durum || ""}
        <div class="masa-uygula-gecmis">${l.map((x) => `<article class="kart"><div class="soluk kucuk">${zaman(x.t)} · ${esc(x.veri.tur_ad || "")}</div><blockquote>${esc(x.veri.soru || "")}</blockquote><div class="masa-md">${md(x.veri.cevap)}</div></article>`).join("")}</div></div>`;
      let tur = "uygula";
      $1("#uy-tur", g).onclick = (e) => { const b = e.target.closest("button"); if (!b) return; tur = b.dataset.v; g.querySelectorAll("#uy-tur button").forEach((x) => x.classList.toggle("aktif", x === b)); };
      $1("#uy-git", g).onclick = () => {
        const soru = $1("#uy-metin", g).value.trim();
        if (tur === "uygula" && soru.length < 10) { bildir(t("Önce durumu birkaç cümleyle anlat.")); return; }
        const istem = { uygula: T(`Kullanıcının durumu: "${soru}"\nBu modülü bu duruma uygula. Başlıklar: **Ne gözlemlemeli**, **Ne yapmalı (adım adım)**, **Dikkat / yanlış okuma riski**, **Hangi dersler** ([D3] gibi). Tek bir jestten kesin hüküm verme; rıza ve saygı sınırlarını koru.`, `User's situation: "${soru}"\nApply this module to it. Headings: **What to observe**, **What to do (step by step)**, **Caution / misreading risk**, **Which lessons** ([D3]). No firm verdict from a single cue; respect consent.`),
          nasil: T(`Bu modülü günlük hayatta nasıl kullanırım? 5–8 somut kullanım, her biri için kısa örnek ve ilgili ders [D…].${soru ? ` Kullanıcının notu: "${soru}"` : ""}`, `How do I use this module in daily life? 5–8 concrete uses with a short example each and lesson tags [D…].${soru ? ` User note: "${soru}"` : ""}`),
          plan: T(`Bu modül için 7 günlük kısa alıştırma planı yaz: her gün 10–15 dakikalık bir görev, nasıl yapılacağı, neyi gözlemleyeceği ve ilgili ders [D…].${soru ? ` Kullanıcının notu: "${soru}"` : ""}`, `Write a 7-day practice plan for this module: a 10–15 min task per day, how to do it, what to observe, lesson tags [D…].${soru ? ` User note: "${soru}"` : ""}`) }[tur];
        const ad = { uygula: t("Duruma uygula"), nasil: t("Bunu nasıl kullanırım?"), plan: t("7 günlük alıştırma planı") }[tur];
        calistir(m, g, () => aiIste(m, `${istem}\n\n${T("MODÜL METNİ", "MODULE TEXT")}:\n${modulMetni(m)}`, { json: false, max_tokens: 3000, is: t("Uygula") }), (v) => { sonucYaz(m.id, k, { soru: soru || ad, cevap: v, tur_ad: ad }, masaModel()); ciz(); }, ciz, t("Modül durumuna uygulanıyor…"));
      };
    };
    ciz();
  }

  /* =================== BANA ÖĞRET (anlat, kaçırdığını göstersin) =================== */
  function kapsamOlc(d, yazi) {
    const benim = new Set(kel(yazi));
    const noktalar = (d.noktalar?.length ? d.noktalar : cumleler(d.metin).slice(0, 8));
    const sonuc = noktalar.map((n) => { const k = [...new Set(kel(n))]; const tut = k.filter((w) => benim.has(w) || [...benim].some((b) => b.length >= 6 && w.length >= 6 && b.slice(0, 6) === w.slice(0, 6))); return { n, oran: k.length ? tut.length / k.length : 0 }; });
    const kapsanan = sonuc.filter((x) => x.oran >= 0.4);
    return { yuzde: noktalar.length ? Math.round((kapsanan.length / noktalar.length) * 100) : 0, eksik: sonuc.filter((x) => x.oran < 0.4).map((x) => x.n), tamam: kapsanan.map((x) => x.n) };
  }
  function sOgret(m, g) {
    let secili = 0; let son = null; let ai = null;
    const ciz = (durum) => {
      const d = m.dersler[secili];
      const gecmis = masaP().anlatim.filter((a) => a.mid === m.id).slice(-6).reverse();
      g.innerHTML = `<div class="masa-ogret"><p class="soluk">${t("Bir dersi seç, onu hiç bilmeyen birine anlatır gibi kendi cümlelerinle yaz. Anlatımın dersin önemli noktalarıyla karşılaştırılır; kaçırdıkların gösterilir. İstersen AI da değerlendirir.")}</p>
        <label>${t("Ders")} <select id="og-ders">${m.dersler.map((x, i) => `<option value="${i}" ${i === secili ? "selected" : ""}>D${i + 1} · ${esc(x.baslik)}</option>`).join("")}</select></label>
        <textarea id="og-metin" rows="8" placeholder="${t("Bu dersi hiç bilmeyen birine anlatır gibi yaz…")}">${esc(sessionStorage.getItem("masa_og_" + m.id + "_" + secili) || "")}</textarea>
        <div class="satir"><span class="soluk kucuk" id="og-say"></span><span class="ara-bosluk"></span><button class="dugme" id="og-kontrol">${t("Kontrol et")}</button><button class="dugme ana" id="og-ai">✦ ${t("AI değerlendirsin")}</button></div>
        ${durum || ""}
        ${son ? `<div class="masa-ogret-sonuc">${halka(son.yuzde)}<div><b>${t("Dersin önemli noktalarının")} %${son.yuzde} ${t("kadarını anlattın")}</b>
          ${son.eksik.length ? `<h4>${t("Kaçırdıkların")}</h4><ul class="eksik">${son.eksik.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>` : `<p>${t("Önemli noktaların hepsine değindin.")}</p>`}
          ${son.tamam.length ? `<details><summary>${t("Değindiklerin")} (${son.tamam.length})</summary><ul class="tamam">${son.tamam.map((x) => `<li>${esc(x)}</li>`).join("")}</ul></details>` : ""}
          <p class="soluk kucuk">${t("Bu karşılaştırma kelime eşleşmesine dayanır; kendi kelimelerinle anlattığın bir noktayı kaçırmış görünebilir.")}</p>
          <button class="dugme kucuk" data-ders="${secili}">📖 ${t("Dersi yeniden oku")}</button></div></div>` : ""}
        ${ai ? `<div class="masa-ogret-ai kart"><div class="satir"><b>✦ ${t("AI değerlendirmesi")}</b><span class="ara-bosluk"></span>${ai.puan != null ? `<b class="masa-puan">${ai.puan} / 100</b>` : ""}</div>
          ${ai.guclu?.length ? `<h4>${t("Güçlü yanların")}</h4><ul>${ai.guclu.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}
          ${ai.eksik?.length ? `<h4>${t("Eksik kalanlar")}</h4><ul>${ai.eksik.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}
          ${ai.yanlis?.length ? `<h4>${t("Yanlış ya da belirsiz")}</h4><ul class="eksik">${ai.yanlis.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}
          ${ai.daha_iyi ? `<h4>${t("Daha iyi bir anlatım")}</h4><p>${esc(ai.daha_iyi)}</p>` : ""}</div>` : ""}
        ${gecmis.length ? `<h4 class="masa-ara-baslik">${t("Önceki anlatımların")}</h4><div class="masa-mini-liste">${gecmis.map((a) => `<div><span>D${a.i + 1} · ${esc(m.dersler[a.i]?.baslik || "")}</span><span class="soluk">${zaman(a.t)}</span><b>%${a.kapsam}${a.puan != null ? ` · ✦ ${a.puan}` : ""}</b></div>`).join("")}</div>` : ""}</div>`;
      const ta = $1("#og-metin", g); const say = () => { $1("#og-say", g).textContent = `${ta.value.trim().split(/\s+/).filter(Boolean).length} ${t("kelime")}`; sessionStorage.setItem("masa_og_" + m.id + "_" + secili, ta.value); };
      ta.oninput = say; say();
      $1("#og-ders", g).onchange = (e) => { secili = +e.target.value; son = null; ai = null; ciz(); };
      $1("#og-kontrol", g).onclick = () => {
        if (ta.value.trim().split(/\s+/).length < 15) { bildir(t("Biraz daha yaz: en az 15 kelime.")); return; }
        son = kapsamOlc(d, ta.value); masaP().anlatim.push({ t: Date.now(), mid: m.id, i: secili, kapsam: son.yuzde, kelime: ta.value.trim().split(/\s+/).length });
        if (masaP().anlatim.length > 300) masaP().anlatim = masaP().anlatim.slice(-300); kaydet(); ai = null; ciz();
      };
      $1("#og-ai", g).onclick = () => {
        if (ta.value.trim().split(/\s+/).length < 15) { bildir(t("Biraz daha yaz: en az 15 kelime.")); return; }
        if (!son) { son = kapsamOlc(d, ta.value); masaP().anlatim.push({ t: Date.now(), mid: m.id, i: secili, kapsam: son.yuzde, kelime: ta.value.trim().split(/\s+/).length }); }
        const yazi = ta.value;
        calistir(m, g, () => aiIste(m, `${T(`Kullanıcı D${secili + 1} dersini kendi cümleleriyle anlattı. Bir öğretmen gibi değerlendir: güçlü yanlar, eksik kalan önemli noktalar, yanlış ya da belirsiz ifadeler, 0–100 puan ve daha iyi bir kısa anlatım (en çok 120 kelime).`, `The user explained lesson D${secili + 1} in their own words. Assess like a teacher: strengths, important points missed, wrong or vague statements, a 0–100 score and a better short explanation (max 120 words).`)}
${T("Yalnızca JSON", "Only JSON")}: {"puan":70,"guclu":["…"],"eksik":["…"],"yanlis":["…"],"daha_iyi":"…"}\n\n${T("KULLANICININ ANLATIMI", "USER'S EXPLANATION")}:\n${yazi}\n\n${T("DERS METNİ", "LESSON TEXT")}:\n${modulMetni(m, [secili])}`, { max_tokens: 2500, is: t("Bana öğret") }), (v) => { ai = v; const a = masaP().anlatim; const sonA = a[a.length - 1]; if (sonA && sonA.mid === m.id) sonA.puan = v.puan; kaydet(); ciz(); }, ciz, t("Anlatımın değerlendiriliyor…"));
      };
    };
    ciz();
  }

  /* =================== TEST =================== */
  const TURLER = [
    ["hazir", "Hazır sorular", false, "Modülün kendi çoktan seçmeli ve senaryo soruları"],
    ["bosluk", "Boşluk doldur", false, "Önemli bir kelimesi silinmiş cümle"],
    ["eslestir", "Eşleştir", false, "Ders başlığını doğru noktayla eşleştir"],
    ["bumu", "Bu modülde mi?", false, "Bu cümle bu modülde anlatılıyor mu, başka modülde mi?"],
    ["ai_coktan", "Yeni çoktan seçmeli", true, "AI'ın yazdığı yeni sorular"],
    ["ai_dy", "Doğru / yanlış", true, "AI'ın yazdığı ifadeler"],
    ["ai_coklu", "Birden çok doğru", true, "Hepsini seç"],
    ["ai_hata", "Hatayı bul", true, "Bir hata eklenmiş cümle: yanlış olanı ve doğrusunu yaz"],
    ["ai_acik", "Açık uçlu", true, "Neden / nasıl / bu durumda ne olur; AI değerlendirir"],
    ["ai_senaryo", "Senaryo", true, "Yeni bir durum, en iyi tepki"],
  ];
  function sTest(m, g) {
    const ayar = (P.ayarlar.masa_test ||= { turler: ["hazir", "bosluk", "eslestir"], sayi: 10, duzey: "karisik", kapsam: "hepsi" });
    const ciz = (durum) => {
      const ai = anahtarVar();
      // AI yokken kayıtlı seçimde yalnız AI türleri kaldıysa çevrimdışı türlere dön (test başlatılamaz kalmasın)
      const secili = ai ? ayar.turler : ayar.turler.filter((v) => !v.startsWith("ai_"));
      const gorunen = secili.length ? secili : ["hazir", "bosluk", "eslestir"];
      g.innerHTML = `<div class="masa-test-kur">
        <h3>${t("Soru türleri")}</h3>
        <div class="masa-turler">${TURLER.map(([v, a, aiMi, acik]) => `<label class="${aiMi && !ai ? "kapali" : ""}"><input type="checkbox" value="${v}" ${gorunen.includes(v) ? "checked" : ""} ${aiMi && !ai ? "disabled" : ""}><span><b>${t(a)}${aiMi ? " ✦" : ""}</b><small>${t(acik)}</small></span></label>`).join("")}</div>
        ${ai ? "" : `<p class="soluk kucuk">✦ ${t("işaretli türler AI anahtarı ister. Anahtar olmadan sorular modülün kendi soruları ve cümlelerinden bilgisayarında üretilir.")}</p>`}
        <div class="masa-test-sec">
          <label>${t("Soru sayısı")} <select id="ts-sayi">${[5, 10, 15, 20, 30].map((n) => `<option ${ayar.sayi === n ? "selected" : ""}>${n}</option>`).join("")}</select></label>
          <label>${t("Düzey")} <select id="ts-duzey">${[["kolay", "Kolay"], ["orta", "Orta"], ["zor", "Zor"], ["karisik", "Karışık (1, 2, 3 eşit)"], ["uyarlanir", "Uyarlanır (bildikçe zorlaşır)"]].map(([v, a]) => `<option value="${v}" ${ayar.duzey === v ? "selected" : ""}>${t(a)}</option>`).join("")}</select></label>
          <label>${t("Kapsam")} <select id="ts-kapsam"><option value="hepsi">${t("Bütün modül")}</option>${m.dersler.map((d, i) => `<option value="${i}" ${String(ayar.kapsam) === String(i) ? "selected" : ""}>D${i + 1} · ${esc(d.baslik.slice(0, 60))}</option>`).join("")}<option value="zayif" ${ayar.kapsam === "zayif" ? "selected" : ""}>${t("Zayıf olduğum yerler")}</option></select></label>
        </div>
        ${durum || ""}
        <div class="satir"><span class="ara-bosluk"></span><button class="dugme ana buyuk" id="ts-basla">${t("Testi başlat")}</button></div></div>`;
      $1("#ts-basla", g).onclick = async () => {
        ayar.turler = [...g.querySelectorAll(".masa-turler input:checked")].map((x) => x.value); ayar.sayi = +$1("#ts-sayi", g).value; ayar.duzey = $1("#ts-duzey", g).value; ayar.kapsam = $1("#ts-kapsam", g).value; kaydet();
        if (!ayar.turler.length) { bildir(t("En az bir soru türü seç.")); return; }
        const dersler = ayar.kapsam === "hepsi" ? null : ayar.kapsam === "zayif" ? zayifDersler(m) : [+ayar.kapsam];
        const yerel = ayar.turler.filter((x) => !x.startsWith("ai_")); const aiTur = ayar.turler.filter((x) => x.startsWith("ai_"));
        const aiPay = aiTur.length ? Math.max(aiTur.length, Math.round(ayar.sayi * aiTur.length / ayar.turler.length)) : 0;
        let sorular = yerelSorular(m, yerel, ayar.sayi - aiPay, dersler, ayar.duzey);
        if (aiTur.length) {
          await calistir(m, g, () => aiSorular(m, aiTur, Math.max(aiPay, ayar.sayi - sorular.length), dersler, ayar.duzey), (v) => { sorular = karistir([...sorular, ...v]); if (ayar.duzey !== "uyarlanir") sorular = sorular.slice(0, ayar.sayi); kosucu(m, g, sorular, ayar); }, ciz, t("Sorular hazırlanıyor…"));
          return;
        }
        if (!sorular.length) { ciz(`<div class="masa-uyari">${t("Bu kapsamdan bu türlerde soru çıkmadı. Başka tür ya da kapsam seç.")}</div>`); return; }
        kosucu(m, g, ayar.duzey === "uyarlanir" ? karistir(sorular) : karistir(sorular).slice(0, ayar.sayi), ayar);   // uyarlanır: bütün havuz kalır, düzeye göre seçilir, sayıya ulaşınca biter
      };
    };
    ciz();
  }
  function zayifDersler(m) {
    const say = m.dersler.map(() => 0);
    m.sorular.forEach((q, i) => { const s = P.sorular[`${m.id}:s${i}`]; if (s?.hata) { const d = dersBul(m, q); if (d >= 0) say[d] += 2; } });
    masaP().testler.filter((x) => x.mid === m.id).forEach((x) => (x.yanlis_ders || []).forEach((d) => { if (say[d] != null) say[d]++; }));
    const l = say.map((v, i) => [v, i]).filter(([v]) => v > 0).sort((a, b) => b[0] - a[0]).map(([, i]) => i);
    return l.length ? l.slice(0, 4) : null;
  }
  function yerelSorular(m, turler, n, dersler, duzey) {
    const out = []; const dIcinde = (i) => !dersler || dersler.includes(i);
    if (turler.includes("hazir")) {
      m.sorular.forEach((q, i) => { const d = dersBul(m, q); if (!dIcinde(d)) return; if (!["karisik", "uyarlanir"].includes(duzey) && q.zorluk && q.zorluk !== { kolay: 1, orta: 2, zor: 3 }[duzey]) return; out.push({ tur: "coktan", soru: q.soru, secenekler: q.secenekler, dogru: q.dogru, aciklama: q.aciklama, ders: d, qid: `${m.id}:s${i}`, kaynak: "hazir", z: q.zorluk || 2 }); });
      m.senaryolar.forEach((q, i) => { const d = dersBul(m, q); if (!dIcinde(d)) return; out.push({ tur: "coktan", durum: q.durum, soru: q.soru, secenekler: q.secenekler, dogru: q.dogru, aciklama: q.aciklama, ders: d, qid: `${m.id}:c${i}`, kaynak: "hazir", z: q.zorluk || 3 }); });
    }
    if (turler.includes("bosluk")) m.dersler.forEach((d, i) => { if (!dIcinde(i)) return; for (const n of (d.noktalar?.length ? d.noktalar : cumleler(d.metin).slice(0, 4))) {
      const adaylar = n.split(/\s+/).map((w, j) => [w.replace(/[^\p{L}\p{N}'’-]/gu, ""), j]).filter(([w]) => w.length >= 6 && !DUR.has(katla(w)));
      if (!adaylar.length) continue; const [w, j] = adaylar.sort((a, b) => b[0].length - a[0].length)[0];
      out.push({ tur: "bosluk", soru: n.split(/\s+/).map((x, k) => (k === j ? x.replace(w, "_____") : x)).join(" "), cevap: w, aciklama: n, ders: i, kaynak: "yerel", z: w.length >= 10 ? 3 : w.length >= 8 ? 2 : 1 }); } });
    if (turler.includes("eslestir")) {
      const uygun = m.dersler.map((d, i) => [d, i]).filter(([d, i]) => dIcinde(i) && (d.noktalar?.[0] || cumleler(d.metin)[0]));
      for (let k = 0; k < uygun.length; k += 4) { const grup = uygun.slice(k, k + 4); if (grup.length < 3) break; out.push({ tur: "eslestir", soru: t("Her başlığı doğru noktayla eşleştir"), ciftler: grup.map(([d, i]) => ({ sol: d.baslik, sag: d.noktalar?.[0] || cumleler(d.metin)[0], ders: i })), ders: grup[0][1], kaynak: "yerel", z: 2 }); }
    }
    if (turler.includes("bumu")) {
      const digerleri = kitapMod(m.kitap).filter((x) => x !== m); const dg = digerleri.length ? digerleri : D.moduller.filter((x) => x !== m);
      m.dersler.forEach((d, i) => { if (!dIcinde(i)) return; const n = d.noktalar?.[1] || d.noktalar?.[0]; if (n) out.push({ tur: "dy", soru: `“${n}”`, ek: t("Bu ifade bu modülde anlatılıyor mu?"), dogru: true, aciklama: `${t("Evet")}: D${i + 1} · ${d.baslik}`, ders: i, kaynak: "yerel", z: 1 });
        const om = dg[Math.floor(Math.random() * dg.length)]; const od = om?.dersler[Math.floor(Math.random() * om.dersler.length)]; const on = od?.noktalar?.[0];
        if (on) out.push({ tur: "dy", soru: `“${on}”`, ek: t("Bu ifade bu modülde anlatılıyor mu?"), dogru: false, aciklama: `${t("Hayır, başka modülden")}: ${om.baslik} · ${od.baslik}`, ders: i, kaynak: "yerel", z: 1 }); });
    }
    return karistir(out).slice(0, Math.max(n, 0) || out.length);
  }
  async function aiSorular(m, turler, n, dersler, duzey) {
    const tarif = { ai_coktan: T("coktan: 4 seçenekli, tek doğru", "coktan: 4 options, one correct"), ai_dy: T("dy: doğru/yanlış ifade", "dy: true/false statement"), ai_coklu: T("coklu: 4–5 seçenek, birden çok doğru", "coklu: 4–5 options, several correct"),
      ai_hata: T("hata: modülden bir cümle, içine TEK bir olgusal hata eklenmiş; cevap: yanlış kısım ve doğrusu", "hata: a sentence from the module with ONE factual error inserted; answer: the wrong part and the correct one"),
      ai_acik: T("acik: neden/nasıl/bu durumda ne olur sorusu; model_cevap ve değerlendirme ölçütleri", "acik: why/how/what-if question; model_cevap and criteria"), ai_senaryo: T("senaryo: gerçekçi yeni bir durum + 4 seçenekli en iyi tepki", "senaryo: a realistic new situation + 4-option best response") };
    const duz = { kolay: T("kolay (düzey 1)", "easy (level 1)"), orta: T("orta (düzey 2)", "medium (level 2)"), zor: T("zor (düzey 3)", "hard (level 3)"), karisik: T("1, 2 ve 3. düzeyden eşit karışım", "an even mix of levels 1, 2 and 3"), uyarlanir: T("1, 2 ve 3. düzeyden eşit karışım; her soruya duzey alanı yaz (uyarlanır test, zorluğa göre sıralanacak)", "an even mix of levels 1, 2 and 3; give every question a duzey field (adaptive test, ordered by difficulty)") }[duzey];
    const v = await aiIste(m, `${T("Bu modülden", "Write")} ${n} ${T("soru yaz. Türler (eşit dağıt)", "questions from this module. Types (spread evenly)")}: ${turler.map((x) => tarif[x]).join("; ")}. ${T("Düzey", "Level")}: ${duz}. ${T("Ezber değil anlama ve uygulama ölçsün; çeldiriciler makul olsun; her soruya açıklama ve ders numarası ekle.", "Test understanding and application, plausible distractors, an explanation and lesson number for each.")}
${T("Yalnızca JSON", "Only JSON")}: {"sorular":[{"tur":"coktan|dy|coklu|hata|acik|senaryo","durum":"(senaryo için)","soru":"…","secenekler":["…"],"dogru":0,"dogrular":[0,2],"dogru_mu":true,"hatali_kisim":"…","dogrusu":"…","model_cevap":"…","olcutler":["…"],"aciklama":"…","ders":1,"duzey":2}]}\n\n${modulMetni(m, dersler)}`, { max_tokens: 9000, is: t("Test soruları") });
    return (v.sorular || []).map((q) => {
      const ders = Math.max(0, Math.min(m.dersler.length - 1, (q.ders || 1) - 1));
      const z = [1, 2, 3].includes(+q.duzey) ? +q.duzey : 2;
      const sor = sorBicim(q, ders); if (sor) sor.z = z; return sor;
    }).filter(Boolean);
  }
  function sorBicim(q, ders) {
    {
      if (q.tur === "coktan" || q.tur === "senaryo") return Array.isArray(q.secenekler) && q.secenekler.length >= 2 && q.dogru >= 0 && q.dogru < q.secenekler.length ? { tur: "coktan", durum: q.durum, soru: q.soru, secenekler: q.secenekler, dogru: q.dogru, aciklama: q.aciklama, ders, kaynak: "ai" } : null;
      if (q.tur === "dy") return { tur: "dy", soru: q.soru, dogru: q.dogru_mu !== false, aciklama: q.aciklama, ders, kaynak: "ai" };
      if (q.tur === "coklu") return Array.isArray(q.dogrular) && q.dogrular.length ? { tur: "coklu", soru: q.soru, secenekler: q.secenekler, dogrular: q.dogrular, aciklama: q.aciklama, ders, kaynak: "ai" } : null;
      if (q.tur === "hata") return { tur: "hata", soru: q.soru, hatali: q.hatali_kisim, dogrusu: q.dogrusu, aciklama: q.aciklama, ders, kaynak: "ai" };
      if (q.tur === "acik") return { tur: "acik", soru: q.soru, model: q.model_cevap, olcutler: q.olcutler || [], aciklama: q.aciklama, ders, kaynak: "ai" };
      return null;
    }
  }
  const benzer = (a, b) => { const x = katla(a).replace(/[^a-z0-9]/g, ""), y = katla(b).replace(/[^a-z0-9]/g, ""); if (!x || !y) return false; if (x === y) return true; if (Math.abs(x.length - y.length) > 2) return x.length >= 5 && (y.includes(x) || x.includes(y)); let fark = 0; for (let i = 0; i < Math.max(x.length, y.length); i++) if (x[i] !== y[i]) fark++; return fark <= (y.length >= 8 ? 2 : 1); };

  /* test koşucusu: tek soru, anında geri bildirim; açık uçlular sonda AI ile değerlendirilir */
  function kosucu(m, g, sorular, ayar) {
    if (!sorular.length) { sTest(m, g); return; }
    let i = 0; const cev = []; const bas = Date.now();
    // uyarlanır düzey: 2'den başlar; doğru → bir üst, yanlış → bir alt; sıradaki soru o düzeye en yakın olandır
    const uyar = ayar.duzey === "uyarlanir"; let seviye = 2;
    const siraDiz = () => { if (!uyar || i >= sorular.length) return; let en = i; for (let k = i; k < sorular.length; k++) if (Math.abs((sorular[k].z || 2) - seviye) < Math.abs((sorular[en].z || 2) - seviye)) en = k; if (en !== i) [sorular[i], sorular[en]] = [sorular[en], sorular[i]]; };
    const hedef = uyar ? Math.min(ayar.sayi || sorular.length, sorular.length) : sorular.length;
    const ilerle = () => { const c = cev[i]; if (uyar && c && c.dogru !== null && c.dogru !== undefined) seviye = Math.max(1, Math.min(3, seviye + (c.dogru ? 1 : -1))); i++; if (uyar && i >= hedef) sorular.length = i; siraDiz(); };
    siraDiz();
    KABUK.oturumKorumasi?.(true, () => sonuc());
    const ciz = () => {
      const q = sorular[i]; const cv = cev[i];
      const ust = `<div class="masa-kos-ust"><span class="soluk">${i + 1} / ${hedef} · ${q.kaynak === "ai" ? "✦ " : ""}${esc(t(TUR_AD[q.tur] || q.tur))}</span><i class="masa-kos-cubuk"><em style="width:${(i / hedef) * 100}%"></em></i><button class="dugme kucuk hayalet tehlike-metin" data-k="bitir">✕ ${t("Bitir")}</button></div>`;
      let govde = "";
      if (q.tur === "coktan") govde = `${q.durum ? `<div class="durum">${esc(q.durum)}</div>` : ""}<h2>${esc(q.soru)}</h2><div class="secenekler">${q.secenekler.map((s, j) => `<button class="secenek ${cv ? (j === q.dogru ? "dogru" : j === cv.v ? "yanlis" : "") : ""}" data-v="${j}" ${cv ? "disabled" : ""}><span class="harf">${"ABCDE"[j]}</span>${esc(s)}</button>`).join("")}</div>`;
      if (q.tur === "dy") govde = `<h2>${esc(q.soru)}</h2>${q.ek ? `<p class="soluk">${esc(q.ek)}</p>` : ""}<div class="secenekler iki">${[[true, t("Doğru")], [false, t("Yanlış")]].map(([v, a]) => `<button class="secenek ${cv ? (v === q.dogru ? "dogru" : v === cv.v ? "yanlis" : "") : ""}" data-v="${v}" ${cv ? "disabled" : ""}>${a}</button>`).join("")}</div>`;
      if (q.tur === "coklu") govde = `<h2>${esc(q.soru)}</h2><p class="soluk">${t("Birden çok doğru var, hepsini seç.")}</p><div class="secenekler">${q.secenekler.map((s, j) => `<label class="secenek ${cv ? (q.dogrular.includes(j) ? "dogru" : cv.v.includes(j) ? "yanlis" : "") : ""}"><input type="checkbox" value="${j}" ${cv ? "disabled" : ""} ${cv?.v.includes(j) ? "checked" : ""}> ${esc(s)}</label>`).join("")}</div>${cv ? "" : `<button class="dugme ana" data-k="onay">${t("Yanıtla")}</button>`}`;
      if (q.tur === "bosluk") govde = `<h2>${esc(q.soru)}</h2><div class="satir"><input id="k-girdi" autocomplete="off" placeholder="${t("Eksik kelime")}" value="${cv ? esc(cv.v) : ""}" ${cv ? "disabled" : ""}>${cv ? "" : `<button class="dugme ana" data-k="onay">${t("Yanıtla")}</button>`}</div>${cv && !cv.dogru ? `<p>${t("Doğrusu")}: <b>${esc(q.cevap)}</b></p>` : ""}`;
      if (q.tur === "hata") govde = `<h2>${t("Hatayı bul")}</h2><blockquote>${esc(q.soru)}</blockquote><label>${t("Yanlış olan")} <input id="k-hata" value="${cv ? esc(cv.v.hata) : ""}" ${cv ? "disabled" : ""}></label><label>${t("Doğrusu")} <input id="k-dogru" value="${cv ? esc(cv.v.dogru) : ""}" ${cv ? "disabled" : ""}></label>${cv ? `<p>${t("Hatalı kısım")}: <b>${esc(q.hatali || "")}</b> → ${t("doğrusu")}: <b>${esc(q.dogrusu || "")}</b></p>` : `<button class="dugme ana" data-k="onay">${t("Yanıtla")}</button>`}`;
      if (q.tur === "acik") govde = `<h2>${esc(q.soru)}</h2><textarea id="k-acik" rows="5" ${cv ? "disabled" : ""} placeholder="${t("Yanıtını yaz; test sonunda AI değerlendirir.")}">${cv ? esc(cv.v) : ""}</textarea>${cv ? "" : `<button class="dugme ana" data-k="onay">${t("Kaydet ve devam")}</button>`}`;
      if (q.tur === "eslestir") { const sag = q._sag ||= karistir(q.ciftler.map((c, j) => j)); govde = `<h2>${esc(q.soru)}</h2><div class="masa-eslestir">${q.ciftler.map((c, j) => `<div><b>${esc(c.sol)}</b><select data-es="${j}" ${cv ? "disabled" : ""}><option value="">—</option>${sag.map((k) => `<option value="${k}" ${cv && +cv.v[j] === k ? "selected" : ""}>${esc(q.ciftler[k].sag.slice(0, 110))}</option>`).join("")}</select>${cv ? (+cv.v[j] === j ? " ✓" : ` ✗ <span class="soluk kucuk">${esc(c.sag.slice(0, 110))}</span>`) : ""}</div>`).join("")}</div>${cv ? "" : `<button class="dugme ana" data-k="onay">${t("Yanıtla")}</button>`}`; }
      const geri = cv && q.tur !== "acik" ? `<div class="geri ${cv.dogru ? "iyi" : "kotu"}"><b>${cv.dogru ? t("Doğru.") : t("Yanlış.")}</b> ${esc(q.aciklama || "")}<div class="satir" style="margin-top:10px">${q.ders >= 0 ? `<button class="dugme kucuk${cv.dogru ? "" : " vurgulu"}" data-ders="${q.ders}">📖 ${t("Dersi oku")} · D${q.ders + 1}</button>` : ""}<span class="ara-bosluk"></span><button class="dugme ana" data-k="ileri">${i + 1 < hedef ? t("Devam") : t("Sonucu gör")}</button></div></div>` : "";
      g.innerHTML = `<div class="masa-kos">${ust}<div class="soru-kart">${govde}${geri}</div></div>`;
      g.querySelector('[data-k="ileri"]')?.focus();
    };
    const yanitla = (v) => {
      const q = sorular[i]; let dogru = false;
      if (q.tur === "coktan") dogru = v === q.dogru;
      if (q.tur === "dy") dogru = v === q.dogru;
      if (q.tur === "coklu") dogru = v.length === q.dogrular.length && v.every((x) => q.dogrular.includes(x));
      if (q.tur === "bosluk") dogru = benzer(v, q.cevap);
      if (q.tur === "eslestir") dogru = v.every((x, j) => +x === j);
      if (q.tur === "hata") dogru = !!q.hatali && benzer(v.hata, q.hatali) || (!!q.hatali && katla(q.hatali).includes(katla(v.hata)) && v.hata.length >= 3);
      if (q.tur === "acik") dogru = null;
      cev[i] = { v, dogru };
      if (q.qid && dogru !== null) soruKaydet(q.qid, dogru);
      if (q.tur === "acik") { ilerle(); i < sorular.length ? ciz() : sonuc(); return; }
      ciz();
    };
    const sonuc = async () => {
      KABUK.oturumKorumasi?.(false);
      const aciklar = sorular.map((q, j) => [q, j]).filter(([q, j]) => q.tur === "acik" && cev[j]?.v);
      if (aciklar.length && anahtarVar()) {
        g.innerHTML = bekleHtml(t("Açık uçlu yanıtların değerlendiriliyor…"));
        try {
          const v = await aiIste(m, `${T("Kullanıcının açık uçlu yanıtlarını model cevap ve ölçütlere göre değerlendir. Her biri için 0–100 puan, kısa geri bildirim, eksik nokta.", "Grade the open answers against the model answer and criteria. For each: score 0–100, short feedback, missing point.")}
${T("Yalnızca JSON", "Only JSON")}: {"degerlendirme":[{"no":0,"puan":80,"geri":"…","eksik":"…"}]}\n\n${aciklar.map(([q, j]) => `#${j}\n${T("SORU", "Q")}: ${q.soru}\n${T("MODEL", "MODEL")}: ${q.model}\n${T("ÖLÇÜT", "CRITERIA")}: ${(q.olcutler || []).join("; ")}\n${T("YANIT", "ANSWER")}: ${cev[j].v}`).join("\n\n")}`, { max_tokens: 3000, is: t("Açık uçlu değerlendirme") });
          for (const d of v.degerlendirme || []) if (cev[d.no]) { cev[d.no].puan = d.puan; cev[d.no].geri = d.geri; cev[d.no].eksik = d.eksik; cev[d.no].dogru = (d.puan || 0) >= 60; }
        } catch (e) { /* değerlendirilemeyenler puansız kalır */ }
      }
      const sayilan = cev.filter((c) => c && c.dogru !== null && c.dogru !== undefined);
      const dogruSay = sayilan.filter((c) => c.dogru).length;
      const yuzde = sayilan.length ? Math.round((dogruSay / sayilan.length) * 100) : 0;
      const turSay = {}; sorular.forEach((q, j) => { const k = TUR_AD[q.tur] || q.tur; (turSay[k] ||= [0, 0]); if (cev[j]?.dogru !== null && cev[j]?.dogru !== undefined) { turSay[k][1]++; if (cev[j].dogru) turSay[k][0]++; } });
      const yanlisDers = [...new Set(sorular.map((q, j) => (cev[j] && cev[j].dogru === false ? q.ders : null)).filter((x) => x != null && x >= 0))];
      masaP().testler.push({ t: Date.now(), mid: m.id, yuzde, dogru: dogruSay, toplam: sayilan.length, sure: Math.round((Date.now() - bas) / 1000), turler: Object.fromEntries(Object.entries(turSay)), yanlis_ders: yanlisDers, duzey: ayar.duzey });
      if (masaP().testler.length > 400) masaP().testler = masaP().testler.slice(-400);
      xpEkle(dogruSay * 2); kaydet(true);
      const yanlislar = sorular.map((q, j) => [q, j]).filter(([, j]) => cev[j] && cev[j].dogru === false);
      g.innerHTML = `<div class="masa-sonuc">${halka(yuzde, 96)}<div><h2>${dogruSay} / ${sayilan.length} ${t("doğru")}</h2><p class="soluk">${t("Süre")}: ${Math.round((Date.now() - bas) / 60000 * 10) / 10} ${t("dk")}${aciklar.length && !anahtarVar() ? ` · ${t("açık uçlular puanlanmadı (AI yok)")}` : ""}</p>
        <div class="masa-tur-dokum">${Object.entries(turSay).map(([k, [d, n]]) => `<span>${esc(t(k))}: <b>${d}/${n}</b></span>`).join("")}</div>
        ${yanlisDers.length ? `<p>${t("Yeniden oku")}: ${dersCip(m, yanlisDers.map((x) => x + 1))}</p>` : ""}
        <div class="satir">${yanlislar.length ? `<button class="dugme ana" id="ms-yanlis">${t("Yanlışları yeniden sor")} (${yanlislar.length})</button>` : ""}<button class="dugme" id="ms-yeni">${t("Yeni test")}</button><button class="dugme hayalet" data-sor-ai>${t("AI'dan değerlendirme iste")}</button></div></div></div>
        <div class="masa-gozden">${sorular.map((q, j) => `<div class="masa-gz ${cev[j]?.dogru === false ? "kotu" : cev[j]?.dogru ? "iyi" : ""}"><span class="soluk kucuk">${j + 1} · ${esc(t(TUR_AD[q.tur] || q.tur))}${q.kaynak === "ai" ? " ✦" : ""}</span><b>${esc(q.soru)}</b>
          ${q.tur === "acik" ? `<p><i>${esc(cev[j]?.v || "—")}</i></p>${cev[j]?.puan != null ? `<p><b>${cev[j].puan}/100</b> · ${esc(cev[j].geri || "")}${cev[j].eksik ? ` · ${t("Eksik")}: ${esc(cev[j].eksik)}` : ""}</p>` : ""}<details><summary>${t("Model cevap")}</summary><p>${esc(q.model || "")}</p></details>` : `<p class="soluk">${esc(q.aciklama || "")}</p>`}
          ${q.ders >= 0 ? `<button class="dugme kucuk" data-ders="${q.ders}">📖 D${q.ders + 1}</button>` : ""}</div>`).join("")}</div>`;
      $1("#ms-yeni", g).onclick = () => sTest(m, g);
      if ($1("#ms-yanlis", g)) $1("#ms-yanlis", g).onclick = () => kosucu(m, g, yanlislar.map(([q]) => ({ ...q, _sag: null })), ayar);
      $1("[data-sor-ai]", g).onclick = () => window.asistanGonder?.(T(`"${m.baslik}" modülünde az önce bir test çözdüm: ${dogruSay}/${sayilan.length}. Yanlışlarım: ${yanlislar.map(([q]) => q.soru).join(" | ").slice(0, 1500)}. Güçlü ve zayıf olduğum yerleri, hangi dersleri yeniden okumam gerektiğini kısaca söyle.`, `I just took a test on "${m.baslik}": ${dogruSay}/${sayilan.length}. Wrong: ${yanlislar.map(([q]) => q.soru).join(" | ").slice(0, 1500)}. Briefly: strengths, weaknesses, which lessons to reread.`));
    };
    g.onclick = (e) => {
      const b = e.target.closest("[data-v],[data-k]"); if (!b || !g.querySelector(".masa-kos")) return;
      const q = sorular[i];
      if (b.dataset.k === "bitir") { KABUK.onayla({ baslik: t("Test bitirilsin mi?"), metin: t("Sonuç yalnız cevapladıklarından hesaplanır."), evet: t("Testi bitir") }).then((ok) => { if (ok) sonuc(); }); return; }
      if (b.dataset.k === "ileri") { ilerle(); i < sorular.length ? ciz() : sonuc(); return; }
      if (cev[i]) return;
      if (b.hasAttribute("data-v") && (q.tur === "coktan")) return yanitla(+b.dataset.v);
      if (b.hasAttribute("data-v") && q.tur === "dy") return yanitla(b.dataset.v === "true");
      if (b.dataset.k === "onay") {
        if (q.tur === "coklu") { const v = [...g.querySelectorAll(".secenekler input:checked")].map((x) => +x.value); if (!v.length) return bildir(t("En az bir seçenek seç.")); return yanitla(v); }
        if (q.tur === "bosluk") { const v = $1("#k-girdi", g).value.trim(); if (!v) return; return yanitla(v); }
        if (q.tur === "eslestir") { const v = [...g.querySelectorAll("[data-es]")].map((s) => s.value); if (v.some((x) => x === "")) return bildir(t("Hepsini eşleştir.")); return yanitla(v); }
        if (q.tur === "hata") return yanitla({ hata: $1("#k-hata", g).value.trim(), dogru: $1("#k-dogru", g).value.trim() });
        if (q.tur === "acik") { const v = $1("#k-acik", g).value.trim(); if (!v) return bildir(t("Bir şey yaz ya da Bitir.")); return yanitla(v); }
      }
    };
    g.onkeydown = (e) => {
      if (e.key === "Enter" && !e.shiftKey && e.target.matches("#k-girdi")) { e.preventDefault(); g.querySelector('[data-k="onay"]')?.click(); }
    };
    ciz();
  }
  const TUR_AD = { coktan: "Çoktan seçmeli", dy: "Doğru / yanlış", coklu: "Birden çok doğru", bosluk: "Boşluk doldur", eslestir: "Eşleştir", hata: "Hatayı bul", acik: "Açık uçlu" };
  document.addEventListener("keydown", (e) => {
    const g = document.querySelector(".masa-kos"); if (!g || e.target.closest?.("input, textarea, select")) return;
    if (/^[1-5]$/.test(e.key)) { const b = g.querySelectorAll(".secenekler button.secenek")[+e.key - 1]; if (b && !b.disabled) { e.preventDefault(); b.click(); } }
    if ((e.key === "Enter" || e.key === "ArrowRight") && g.querySelector('[data-k="ileri"]')) { e.preventDefault(); g.querySelector('[data-k="ileri"]').click(); }
  });

  /* =================== GEÇMİŞ =================== */
  function sGecmis(m, g) {
    const tl = masaP().testler.filter((x) => x.mid === m.id).slice().reverse(); const al = masaP().anlatim.filter((x) => x.mid === m.id).slice().reverse();
    const kayitlar = ["ozet:kisa", "ozet:orta", "ozet:ayrintili", "ozet:bolum", "ozet:kolay", "ozet:cocuk", "fikir", "kavram", "sayi", "arguman", "uygula"].flatMap((k) => surumler(m.id, k).map((s) => ({ k, s })));
    const ad = { "ozet:kisa": "Özet · Kısa", "ozet:orta": "Özet · Orta", "ozet:ayrintili": "Özet · Her ayrıntıyla", "ozet:bolum": "Özet · Bölüm bölüm", sayi: "Sayılar", "ozet:kolay": "Özet · Kolay okunur", "ozet:cocuk": "Özet · 12 yaşındaymışım gibi", fikir: "Ana fikirler", kavram: "Kavramlar", arguman: "Argümanlar", uygula: "Uygula" };
    const grafik = tl.slice(0, 12).reverse();
    g.innerHTML = `<div class="masa-gecmis">
      <section><h3>${t("Geçmiş testler")}</h3>${tl.length ? `<div class="masa-grafik">${grafik.map((x) => `<i style="--v:${x.yuzde}%" title="${zaman(x.t)} · %${x.yuzde}"><b>${x.yuzde}</b></i>`).join("")}</div>
        <div class="masa-mini-liste">${tl.map((x) => `<div><span>${zaman(x.t)}</span><span class="soluk">${x.toplam} ${t("soru")} · ${Math.round(x.sure / 60 * 10) / 10} ${t("dk")}</span><b>%${x.yuzde}</b></div>`).join("")}</div>` : `<p class="soluk">${t("Henüz test çözmedin. Bu sayfa yalnızca gerçek yanıtlarından hesaplanır.")}</p>`}</section>
      <section><h3>${t("Bana öğret")}</h3>${al.length ? `<div class="masa-mini-liste">${al.map((x) => `<div><span>D${x.i + 1} · ${esc(m.dersler[x.i]?.baslik || "")}</span><span class="soluk">${zaman(x.t)}</span><b>%${x.kapsam}${x.puan != null ? ` · ✦ ${x.puan}` : ""}</b></div>`).join("")}</div>` : `<p class="soluk">${t("Henüz anlatım yok.")}</p>`}</section>
      <section><h3>${t("AI sonuçları (bu cihazda)")}</h3>${kayitlar.length ? `<div class="masa-mini-liste">${kayitlar.map(({ k, s }) => `<div><span>${esc(t(ad[k] || k))}</span><span class="soluk">${esc(s.model || "")}</span><b>${zaman(s.t)}</b></div>`).join("")}</div>
        <button class="dugme kucuk tehlike" id="mg-sil">${t("Bu modülün AI sonuçlarını sil")}</button>` : `<p class="soluk">${t("Bu modül için henüz AI sonucu yok.")}</p>`}</section>
      <section><h3>${t("Dışa aktar")}</h3><p class="soluk kucuk">${t("Bu modülün özeti, ana fikirleri, kavramları, sayıları, argümanları, uygulamaları, anlatımların ve test geçmişin tek bir Markdown metninde.")}</p>
        <div class="satir"><button class="dugme" id="mg-kopya">⧉ ${t("Markdown kopyala")}</button><button class="dugme" id="mg-indir">⇩ ${t("Markdown indir")}</button></div></section></div>`;
    $1("#mg-kopya", g).onclick = () => kopyala(markdown(m));
    $1("#mg-indir", g).onclick = () => { try { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([markdown(m)], { type: "text/markdown" })); a.download = `Strategum_${m.id}.md`; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); } catch (e) { kopyala(markdown(m)); } };
    if ($1("#mg-sil", g)) $1("#mg-sil", g).onclick = () => KABUK.onayla({ baslik: t("AI sonuçları silinsin mi?"), metin: t("Özet, fikir, kavram, argüman ve uygulama sonuçları bu cihazdan silinir. Testlerin ve anlatımların kalır."), evet: t("Sil") }).then((ok) => { if (ok) { sonucSil(m.id); sGecmis(m, g); } });
  }

  function markdown(m) {
    const L = [`# ${m.baslik}`, `*${kitapAd(m.kitap)}* · Strategum ${new Date().toLocaleDateString()}`, ""];
    const il = ilerleme(m); L.push(`**${t("İlerleme")}:** %${il.genel} · ${t("Okuma")} ${il.okunan}/${il.ders} · ${t("Sorular")} ${il.cozulen}/${il.qSay} · ${t("Kartlar")} ${il.ogrenilen}/${il.kSay}`, "");
    const dr = (l) => (l && l.length ? ` [${l.map((n) => "D" + n).join(", ")}]` : "");
    for (const [mod, ad] of OZET_MOD) { const s = surumler(m.id, "ozet:" + mod)[0]; if (!s) continue; L.push(`## ${t("Özet")} · ${t(ad)}`, ""); for (const b of s.veri.bolumler || []) { L.push(`### ${b.baslik || ""}${dr(b.ders)}`); L.push((b.cumleler || []).map((c) => `- ${c.m}${dr(c.d)}${c.tur === "cikarim" ? ` _(${t("çıkarım")})_` : ""}`).join("\n"), ""); } }
    if (!OZET_MOD.some(([k]) => surumler(m.id, "ozet:" + k)[0])) { L.push(`## ${t("Özet")}`, ""); for (const b of ozetCevrimdisi(m, "bolum").bolumler) { L.push(`### ${b.baslik}`); L.push(b.cumleler.map((c) => `- ${c.m}`).join("\n"), ""); } }
    const f = surumler(m.id, "fikir")[0]; if (f) { L.push(`## ${t("Ana fikirler")}`, ""); for (const x of f.veri.fikirler || []) L.push(`- **${x.fikir}**${dr(x.ders)}`, `  - ${t("Dayanağı")}: ${x.dayanak || ""}`, `  - ${t("Sonucu")}: ${x.sonuc || ""}`, `  - ${t("Sınırı")}: ${x.sinir || ""}`); L.push(""); }
    const k = surumler(m.id, "kavram")[0]?.veri || kavramCevrimdisi(m); if ((k.kavramlar || []).length) { L.push(`## ${t("Kavramlar")}`, ""); for (const x of k.kavramlar) L.push(`- **${x.terim}**${dr(x.ders)}: ${x.tanim || ""}${x.ornek ? ` — _${x.ornek}_` : ""}`); L.push(""); }
    const sy = surumler(m.id, "sayi")[0]; if (sy) { L.push(`## ${t("Sayılar")}`, "", `| ${t("Değer")} | ${t("Ne anlatıyor")} |`, "|---|---|"); for (const x of sy.veri.rakamlar || []) L.push(`| ${String(x.deger || "").replace(/\|/g, "/")} | ${String(x.anlam || "").replace(/\|/g, "/")}${dr(x.ders)} |`); L.push(""); }
    const a = surumler(m.id, "arguman")[0]?.veri; if (a) { L.push(`## ${t("Argümanlar")}`, "", `**${t("Ana argüman")}:** ${a.ana_arguman || ""}`, "", `**${t("En güçlü hâli")}:** ${a.en_guclu_hali || ""}`, ""); if (a.itirazlar?.length) L.push(`**${t("En güçlü itirazlar")}:**`, ...a.itirazlar.map((x) => `- ${x}`), ""); if (a.gizli_varsayimlar?.length) L.push(`**${t("Gizli varsayımlar")}:**`, ...a.gizli_varsayimlar.map((x) => `- ${x.varsayim} → ${t("Çökerse")}: ${x.coker_ise}`), ""); L.push(`**${t("En zayıf nokta")}:** ${a.en_zayif_nokta || ""}`, ""); }
    const u = surumler(m.id, "uygula"); if (u.length) { L.push(`## ${t("Uygula")}`, ""); for (const x of u) L.push(`### ${x.veri.tur_ad || ""}`, `> ${x.veri.soru || ""}`, "", x.veri.cevap || "", ""); }
    const al = masaP().anlatim.filter((x) => x.mid === m.id); if (al.length) { L.push(`## ${t("Bana öğret")}`, ""); for (const x of al) L.push(`- ${zaman(x.t)} · D${x.i + 1} · %${x.kapsam}${x.puan != null ? ` · ✦ ${x.puan}` : ""}`); L.push(""); }
    const tl = masaP().testler.filter((x) => x.mid === m.id); if (tl.length) { L.push(`## ${t("Geçmiş testler")}`, ""); for (const x of tl) L.push(`- ${zaman(x.t)} · %${x.yuzde} (${x.dogru}/${x.toplam})`); L.push(""); }
    return L.join("\n");
  }

  /* =================== YÖNLENDİRME, MODÜL SAYFASI DÜĞMESİ =================== */
  const _y69 = yonlendir;
  yonlendir = function () {
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0]; const [a, b, c] = h.split("/");
    if (a !== "masa") { iptalEt(); return _y69.apply(this, arguments); }
    if (aktifTemizle) { aktifTemizle(); aktifTemizle = null; }
    document.body.classList.remove("menu-acik", "genis-icerik");
    navAktif(b ? `modul/${b}` : "masa"); document.querySelectorAll('#ana-nav a[data-r="masa"]').forEach((x) => x.classList.add("aktif"));
    KABUK.altAktif?.(); window.scrollTo(0, 0);
    return sayfaMasa(b, c);
  };
  const _sm = sayfaModul;
  sayfaModul = function (m) {
    _sm.apply(this, arguments);
    const sag = document.querySelector("#ana .ust > .satir"); if (!sag || !MOD[m?.id]) return;
    sag.insertAdjacentHTML("afterbegin", `<a class="dugme kucuk masa-git" href="#/masa/${m.id}/ozet" title="${t("Özet, ana fikirler, kavramlar, argümanlar, bana öğret ve test")}">✦ ${t("Çalışma masası")}</a>`);
  };

  /* =================== AYARLAR: AI kullanımı (günlük, aylık sınır, kapat, masa modeli) =================== */
  const _sa = sayfaAyarlar;
  sayfaAyarlar = function () {
    _sa.apply(this, arguments);
    const K = window.AI_KULLANIM; if (!K) return;
    const a = K.kullanim(); const ay = K.aylikHarcama(); const buAy = new Date().toISOString().slice(0, 7);
    const ayKayit = a.kayit.filter((k) => (k.t || "").startsWith(buAy));
    const isler = {}; ayKayit.forEach((k) => { const x = (isler[k.is] ||= { n: 0, usd: 0 }); x.n++; x.usd += k.usd || 0; });
    const mm = P.ayarlar.ai?.masa_model || "";
    ana().insertAdjacentHTML("beforeend", `<div class="kart ayar69" id="ai-kullanim"><h3>✦ ${t("AI kullanımı")}</h3>
      <p class="soluk kucuk">${t("AI'a giden her istek: zamanı, işi, modeli, token sayısı ve tahmini maliyeti. İçerik burada tutulmaz. Fiyatlar Anthropic'in fiyat sayfasındaki milyon token başı ücretlerdir (Opus 5.5: 4 $ / 20 $, Sonnet 5.5: 2 $ / 10 $, Haiku 5.5: 0,10 $ / 0,50 $; web araması 1.000 aramada 10 $).")}</p>
      <div class="masa-kullanim-ust"><div><small>${t("Bu ay")}</small><b>${ay.toFixed(ay < 1 ? 3 : 2)} $</b></div><div><small>${t("İstek")}</small><b>${ayKayit.length}</b></div><div><small>${t("Token (giren / çıkan)")}</small><b>${ayKayit.reduce((x, k) => x + k.giren, 0).toLocaleString()} / ${ayKayit.reduce((x, k) => x + k.cikan, 0).toLocaleString()}</b></div></div>
      ${Object.keys(isler).length ? `<div class="masa-tur-dokum">${Object.entries(isler).map(([k, v]) => `<span>${esc(t(k))}: <b>${v.n}</b> · ${v.usd.toFixed(3)} $</span>`).join("")}</div>` : ""}
      <div class="masa-ayar-satir"><label>${t("Aylık sınır (USD, 0 = sınırsız)")} <input type="number" min="0" step="1" id="ak-sinir" value="${a.sinir || 0}" style="width:90px"></label>
        <label>${t("Çalışma masası modeli")} <select id="ak-model"><option value="">${t("Asistanla aynı")}</option>${(window.AI_MODELLER || []).map(([v, ad]) => `<option value="${v}" ${mm === v ? "selected" : ""}>${esc(ad)}</option>`).join("")}</select></label>
        <label class="onay"><input type="checkbox" id="ak-kapali" ${a.kapali ? "checked" : ""}> ${t("AI'ı tamamen kapat (internete hiçbir istek gitmez)")}</label></div>
      <details><summary>${t("Son istekler")} (${a.kayit.length})</summary><div class="tablo-kap"><table class="kapsam-tablo"><thead><tr><th>${t("Zaman")}</th><th>${t("İş")}</th><th>${t("Model")}</th><th>${t("Giren")}</th><th>${t("Çıkan")}</th><th>${t("Web")}</th><th>$</th></tr></thead><tbody>${a.kayit.slice(-40).reverse().map((k) => `<tr><td>${zaman(Date.parse(k.t))}</td><td>${esc(t(k.is))}</td><td>${esc((k.model || "").replace("claude-", ""))}</td><td>${k.giren}</td><td>${k.cikan}</td><td>${k.web || 0}</td><td>${k.usd == null ? "—" : k.usd.toFixed(4)}</td></tr>`).join("")}</tbody></table></div></details>
      <div class="satir"><button class="dugme kucuk tehlike" id="ak-sifirla" ${a.kayit.length ? "" : "disabled"}>${t("Günlüğü temizle")}</button></div></div>`);
    $1("#ak-sinir").onchange = (e) => { a.sinir = Math.max(0, +e.target.value || 0); kaydet(); bildir(t("Aylık sınır kaydedildi")); };
    $1("#ak-model").onchange = (e) => { (P.ayarlar.ai ||= {}).masa_model = e.target.value; kaydet(); };
    $1("#ak-kapali").onchange = (e) => { a.kapali = e.target.checked; kaydet(); bildir(a.kapali ? t("AI kapatıldı") : t("AI açıldı")); };
    $1("#ak-sifirla").onclick = () => KABUK.onayla({ baslik: t("Günlük temizlensin mi?"), metin: t("Aylık maliyet hesabı da sıfırlanır."), evet: t("Temizle") }).then((ok) => { if (ok) { a.kayit = []; kaydet(true); sayfaAyarlar(); } });
  };
})();
