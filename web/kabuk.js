/* Strategum — uygulama kabuğu: çalışma alanı gezinmesi, mobil alt gezinme, kenar çubuğu (yeniden boyutlandırma/daraltma),
   komut paleti (Ctrl+K), odak modu, alt sayfa (bottom sheet), çoklu seçici, Android geri davranışı, dil menüsü. */
(function () {
  const $ = (s, el = document) => el.querySelector(s);
  const escH = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const yerel = { al(k, v) { try { const x = localStorage.getItem(k); return x == null ? v : JSON.parse(x); } catch (e) { return v; } }, koy(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* yok say */ } } };

  /* ---------------- simgeler (çizgi, 24×24) ---------------- */
  const S = {
    bugun: '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
    kutuphane: '<path d="M4 4h4v16H4zM10 4h4v16h-4z"/><path d="m16 5 3.6-1 2.4 15-3.6 1z"/>',
    test: '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="m8 12 3 3 5-6"/>',
    okuma: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    senaryo: '<circle cx="6" cy="18" r="2.5"/><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="8" r="2.5"/><path d="M6 8.5v7M18 10.5c0 4-5 3.5-10.5 6"/>',
    kurslar: '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4.5 6h.01M4.5 12h.01M4.5 18h.01" stroke-width="2.6"/>',
    kartlar: '<rect x="3" y="7" width="14" height="14" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v12"/>',
    hata: '<path d="M6 3h10l4 4v14H6z"/><path d="m10.5 11 4 4m0-4-4 4"/>',
    arsiv: '<path d="M2 5h7a3 3 0 0 1 3 3v12a2 2 0 0 0-2-2H2zM22 5h-7a3 3 0 0 0-3 3v12a2 2 0 0 1 2-2h8z"/>',
    atlas: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5L5 20"/>',
    alinti: '<path d="M7 7h4v4c0 3-1.7 5-4 6M14 7h4v4c0 3-1.7 5-4 6"/>',
    ara: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    ilerleme: '<path d="M4 20V11M10 20V5M16 20v-6M2 20h20"/>',
    ayarlar: '<path d="M4 6h9M17 6h3M4 12h3M11 12h9M4 18h11M19 18h1"/><circle cx="15" cy="6" r="2"/><circle cx="9" cy="12" r="2"/><circle cx="17" cy="18" r="2"/>',
    ai: '<path d="M12 3.5 13.7 8.3 18.5 10l-4.8 1.7L12 16.5l-1.7-4.8L5.5 10l4.8-1.7z"/><path d="M18.5 15.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
    odak: '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    masa: '<path d="M3 10h18M5 10v9M19 10v9M8 6h8l2 4H6z"/>',
    harita: '<path d="M9 4 3 6.5v13.5l6-2.5 6 2.5 6-2.5V4l-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>',
    yol: '<path d="M5 21V8a3 3 0 0 1 3-3h11"/><path d="m16 2 3 3-3 3"/><circle cx="5" cy="21" r="0.5"/>',
  };
  const svg = (ad) => `<svg viewBox="0 0 24 24" aria-hidden="true">${S[ad] || ""}</svg>`;

  /* ---------------- gezinme yapısı ---------------- */
  const GRUPLAR = [
    // 6.7: Trader Math düzeni — üstte başlıksız ana bölümler, altta gruplar; Ayarlar kenar çubuğunun altında
    { ad: "", ogeler: [["", "Bugün", "bugun"], ["masa", "Çalışma masası", "masa"], ["kartlar", "Kart tekrarı", "kartlar", "vade-rozet"], ["test", "Test merkezi", "test"], ["kavram", "Kavram dersleri", "yol"], ["alintilar", "Alıntılarım", "alinti", "alinti-rozet"]] },
    { ad: "Akademi", ogeler: [["kutuphane", "Kütüphane", "kutuphane"], ["yollar", "Öğrenme yolları", "harita"], ["arsiv", "Orijinal kitaplar", "arsiv"], ["atlas", "Görsel atlas", "atlas"]] },
    { ad: "Pratik", ogeler: [["okuma", "Gözlem testleri", "okuma"], ["test?mod=senaryo", "Senaryo maratonu", "senaryo"], ["hatalarim", "Hatalarım", "hata"]] },
    { ad: "Kişisel", ogeler: [["istatistik", "İlerleme", "ilerleme"], ["ara", "Ara", "ara"]] },
  ];
  const ALT_SECENEK = {
    bugun: ["#/", "Bugün", "bugun"], ogren: ["#/kutuphane", "Kurslar", "kurslar"], pratik: ["#/test", "Pratik", "test"],
    kutuphane: ["#/arsiv", "Kütüphane", "arsiv"], ai: ["ai", "AI", "ai"], kartlar: ["#/kartlar", "Kartlar", "kartlar"],
    okuma: ["#/okuma", "Gözlem", "okuma"], ilerleme: ["#/istatistik", "İlerleme", "ilerleme"], ara: ["ara", "Ara", "ara"],
  };
  const altNavSecim = () => { const v = yerel.al("strategum_altnav", null); return Array.isArray(v) && v.length === 5 && v.every((x) => ALT_SECENEK[x]) ? v : ["bugun", "ogren", "ai", "kartlar", "pratik"]; };

  function navCiz() {
    $("#ana-nav").innerHTML = GRUPLAR.map((g) => `<div class="yan-grup${g.ad ? "" : " yan-ana"}">${g.ad ? `<div class="yan-baslik"><span>${g.ad}</span></div>` : ""}${g.ogeler.map(([r, ad, ik, rozet]) =>
      `<a href="#/${r}" data-r="${r.split("?")[0] === r ? r : r}" title="${ad}">${svg(ik)}<span>${ad}</span>${rozet ? `<span id="${rozet}" class="rozet"></span>` : ""}</a>`).join("")}</div>`).join("");
    altNavCiz();
  }
  function altNavCiz() {
    $("#alt-nav").innerHTML = altNavSecim().map((k) => {
      const [hedef, ad, ik] = ALT_SECENEK[k];
      if (hedef === "ai") return `<button type="button" data-alt="ai" class="alt-ai"><i class="alt-hap">${svg(ik)}</i><span>${ad}</span></button>`;
      if (hedef === "ara") return `<button type="button" data-alt="ara">${svg(ik)}<span>${ad}</span></button>`;
      return `<a href="${hedef}" data-alt="${k}" data-r="${hedef.slice(2)}">${svg(ik)}<span>${ad}</span></a>`;
    }).join("");
    $("#alt-nav").querySelectorAll("button[data-alt]").forEach((b) => b.onclick = () => {
      if (b.dataset.alt === "ai") { if (window.asistanAc) window.asistanAc(); }
      else paletAc();
    });
    altAktif();
  }
  function altAktif() {
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0];
    const bolum = h.split("/")[0];
    const esle = { "": "bugun", kutuphane: "ogren", kitap: "ogren", modul: "ogren", yollar: "ogren", kavram: "ogren", test: "pratik", okuma: "okuma", kartlar: "kartlar", arsiv: "kutuphane", oku: "kutuphane", atlas: "kutuphane", alintilar: "kutuphane", ara: "kutuphane", istatistik: "ilerleme", ayarlar: "ilerleme" };
    let hedef = esle[bolum] ?? "";
    const secili = altNavSecim();
    if (!secili.includes(hedef)) hedef = { okuma: "pratik", kartlar: "pratik", ilerleme: "bugun" }[hedef] || hedef;
    document.querySelectorAll("#alt-nav [data-alt]").forEach((a) => a.classList.toggle("aktif", a.dataset.alt === hedef));
  }

  /* ---------------- kenar çubuğu: boyut ve daraltma ---------------- */
  function yanKur() {
    const gen = yerel.al("strategum_yan_gen", 288);
    document.documentElement.style.setProperty("--yan-gen", Math.min(420, Math.max(208, gen)) + "px");
    if (yerel.al("strategum_yan_dar", false)) document.body.classList.add("yan-dar");
    const t = $("#yan-tutamak");
    t.addEventListener("pointerdown", (e) => {
      e.preventDefault(); t.setPointerCapture(e.pointerId); t.classList.add("surukle");
      const tasi = (ev) => { const w = Math.min(420, Math.max(208, ev.clientX)); document.documentElement.style.setProperty("--yan-gen", w + "px"); };
      const birak = (ev) => { t.classList.remove("surukle"); t.removeEventListener("pointermove", tasi); t.removeEventListener("pointerup", birak);
        yerel.koy("strategum_yan_gen", parseInt(getComputedStyle(document.documentElement).getPropertyValue("--yan-gen"))); };
      t.addEventListener("pointermove", tasi); t.addEventListener("pointerup", birak);
    });
    t.addEventListener("dblclick", () => { document.documentElement.style.setProperty("--yan-gen", "288px"); yerel.koy("strategum_yan_gen", 288); });
    $("#yan-daralt").onclick = () => { const dar = document.body.classList.toggle("yan-dar"); yerel.koy("strategum_yan_dar", dar); };
    $("#kitap-katla").onclick = () => { const kapali = $("#kitap-nav").hidden = !$("#kitap-nav").hidden; $("#kitap-ara").hidden = kapali; $("#kitap-katla").textContent = kapali ? "▸" : "▾"; yerel.koy("strategum_kitap_kapali", kapali); };
    if (yerel.al("strategum_kitap_kapali", false)) { $("#kitap-nav").hidden = true; $("#kitap-ara").hidden = true; $("#kitap-katla").textContent = "▸"; }
    $("#kitap-ara").addEventListener("input", (e) => {
      const q = katla(e.target.value);
      document.querySelectorAll("#kitap-nav .tm-k").forEach((k) => {
        const adEsle = !q || katla(k.querySelector(":scope > a .ad")?.textContent || "").includes(q); let modEsle = false;
        k.querySelectorAll(".kitap-mod a").forEach((m) => { const e = !q || katla(m.textContent).includes(q); if (e) modEsle = true; m.parentElement.hidden = !e && !adEsle; });
        k.hidden = !adEsle && !modEsle; });
    });
    // mobil çekmece
    $("#menu-ac").onclick = () => menuAc();
    $("#katman-menu").onclick = () => menuKapat();
    $("#yan").addEventListener("click", (e) => { if (e.target.closest("a[href]") && document.body.classList.contains("menu-acik")) menuKapat(true); });
    $("#ust-ara").onclick = () => paletAc();
    $("#yan-ara").onclick = () => paletAc();
    $("#dil-dugme").onclick = (e) => { const b = e.target.closest("button[data-dil]"); if (b && b.dataset.dil !== (window.DIL?.arayuz() || "tr")) dilDegistir(b.dataset.dil); };
    $("#dil-dugme").oncontextmenu = (e) => { e.preventDefault(); dilMenusu(); };   // sağ tık: ayrıntılı dil ayarları
    $("#ust-dil").onclick = dilMenusu;
    $("#ust-yazi").onclick = yaziBoyutu;
    $("#ust-sohbet").onclick = () => { if (window.asistanSohbet) window.asistanSohbet(); };
    $("#ust-ai").onclick = () => { const y = $("#yan-ai"); if (y) y.click(); };
    dilSegment();
  }
  function dilSegment() { const d = window.DIL?.arayuz() || "tr"; document.querySelectorAll("#dil-dugme [data-dil]").forEach((b) => { b.classList.toggle("on", b.dataset.dil === d); b.setAttribute("aria-pressed", b.dataset.dil === d); }); }
  /* Trader Math "Aa": yazı boyutunu adım adım büyütür, en büyükten sonra en küçüğe döner (Ayarlar > Görünüm ile aynı değer) */
  const YAZI_ADIM = [15, 16, 17, 18, 20];
  function yaziBoyutu() {
    if (!window.P?.ayarlar) return;
    const simdi = window.P.ayarlar.yazi || 16; const i = YAZI_ADIM.findIndex((v) => v > simdi);
    window.P.ayarlar.yazi = i < 0 ? YAZI_ADIM[0] : YAZI_ADIM[i];
    if (window.temaUygula) window.temaUygula(); if (window.kaydet) window.kaydet();
    if (window.bildir) window.bildir(t("Yazı boyutu") + ": " + window.P.ayarlar.yazi + " px");
  }
  function menuAc() {
    document.body.classList.add("menu-acik"); katmanAc(() => document.body.classList.remove("menu-acik"));
    requestAnimationFrame(() => { const a = $("#yan .kitap-mod a.aktif") || $("#yan .tm-k > a.aktif"); if (a) a.scrollIntoView({ block: "center" }); });   // 6.7: açık modül çekmecede görünür
  }
  function menuKapat(gezinti) { if (!document.body.classList.contains("menu-acik")) return; document.body.classList.remove("menu-acik"); katmanKapat(gezinti); }

  /* ---------------- Android/tarayıcı geri davranışı ----------------
     Öncelik: açılır pencere → alt sayfa → isteğe bağlı panel → önceki ekran → (aktif test: onay) → çıkış */
  const yigin = [];   // { kapat }
  let yokSay = 0;
  let oturum = null;  // { cik: fn }
  function katmanAc(kapat) { yigin.push({ kapat, hash: location.hash }); history.pushState({ strategumKatman: yigin.length }, ""); }
  function katmanKapat(gezintiVar) {
    // kullanıcı arayüzden kapattı: geçmiş kaydını da geri al (gezinti başlamışsa dokunma)
    if (!yigin.length) return;
    yigin.pop();
    if (!gezintiVar) { yokSay++; history.back(); }
  }
  window.addEventListener("popstate", () => {
    if (yokSay > 0) { yokSay--; return; }
    // bağlantıyla başka bir sayfaya gidildi (karma değişti): katmanları sessizce kapat, oturum korumasını bırak
    const hedefFarkli = (yigin.length && location.hash !== yigin[yigin.length - 1].hash) || (!yigin.length && oturum && location.hash !== oturum.hash);
    if (hedefFarkli) { while (yigin.length) { const k = yigin.pop(); try { k.kapat(); } catch (e) { /* yok say */ } } if (oturum) { oturum = null; document.body.classList.remove("sinavda"); } return; }
    if (yigin.length) { const k = yigin.pop(); try { k.kapat(); } catch (e) { console.error(e); } return; }
    if (oturum) {
      const o = oturum;
      history.pushState({ strategumOturum: 1 }, "");   // bulunduğu yerde kal
      onayla({ baslik: "Testten çıkılsın mı?", metin: "Bu oturumdaki cevaplar kaydedildi; çıkarsan test burada biter ve sonuç gösterilmez.", evet: "Testten çık", hayir: "Teste dön" })
        .then((evet) => { if (evet) { oturum = null; yokSay++; history.back(); setTimeout(() => o.cik(), 0); } });
    }
  });
  function oturumKorumasi(acik, cik) {
    if (acik) { if (!oturum) history.pushState({ strategumOturum: 1 }, ""); oturum = { cik, hash: location.hash }; document.body.classList.add("sinavda"); }
    else { if (oturum) { oturum = null; } document.body.classList.remove("sinavda"); }
  }
  window.addEventListener("hashchange", () => { if (oturum) { oturum = null; document.body.classList.remove("sinavda"); } yigin.length = 0; altAktif(); });

  /* ---------------- alt sayfa (bottom sheet / diyalog) ---------------- */
  let aktifSayfa = null;
  function altSayfa({ baslik, govde, alt = "", genis = false, kapaninca = null }) {
    if (aktifSayfa) aktifSayfa.kapat(true);
    const katman = document.createElement("div"); katman.id = "katman";
    const s = document.createElement("div"); s.className = "alt-sayfa"; s.setAttribute("role", "dialog"); s.setAttribute("aria-modal", "true");
    if (genis) s.style.width = "min(760px, calc(100vw - 32px))";
    s.innerHTML = `<div class="tutamak"></div><div class="alt-sayfa-ust"><h3>${baslik}</h3><span class="ara-bosluk"></span><button class="dugme kucuk hayalet" data-kapat aria-label="Kapat">✕</button></div>
      <div class="alt-sayfa-govde"></div>${alt ? `<div class="alt-sayfa-alt">${alt}</div>` : ""}`;
    const g = s.querySelector(".alt-sayfa-govde");
    if (typeof govde === "string") g.innerHTML = govde; else if (govde) g.appendChild(govde);
    document.body.append(katman, s);
    requestAnimationFrame(() => { katman.classList.add("acik"); s.classList.add("acik"); });
    const odakOnce = document.activeElement;
    const kapat = (geriden) => {
      if (!s.isConnected) return;
      katman.classList.remove("acik"); s.classList.remove("acik");
      setTimeout(() => { katman.remove(); s.remove(); }, 180);
      document.removeEventListener("keydown", tus);
      if (aktifSayfa && aktifSayfa.s === s) aktifSayfa = null;
      if (!geriden) katmanKapat();
      if (kapaninca) kapaninca();
      try { odakOnce && odakOnce.focus && odakOnce.focus(); } catch (e) { /* yok say */ }
    };
    const tus = (e) => { if (e.key === "Escape") { e.stopPropagation(); kapat(); } };
    document.addEventListener("keydown", tus);
    katman.onclick = () => kapat();
    s.querySelector("[data-kapat]").onclick = () => kapat();
    katmanAc(() => kapat(true));
    aktifSayfa = { s, kapat };
    setTimeout(() => (s.querySelector("input, button:not([data-kapat])") || s).focus?.(), 60);
    return { el: s, govde: g, kapat };
  }
  function onayla({ baslik, metin, evet = "Evet", hayir = "Vazgeç" }) {
    return new Promise((coz) => {
      let sonuc = false;
      const as = altSayfa({ baslik, govde: `<p style="margin:4px 0 8px;line-height:1.6">${escH(metin)}</p>`,
        alt: `<span class="ara-bosluk"></span><button class="dugme" data-h>${hayir}</button><button class="dugme ana" data-e>${evet}</button>`, kapaninca: () => coz(sonuc) });
      as.el.querySelector("[data-h]").onclick = () => as.kapat();
      as.el.querySelector("[data-e]").onclick = () => { sonuc = true; as.kapat(); };
    });
  }

  /* ---------------- çoklu seçici (kitap seçimi vb.) ---------------- */
  // gruplar: [{ad, ogeler:[{id, ad, renk, sayi}]}]; anahtar: kayıtlı ön ayarlar için
  function cokluSec({ baslik, gruplar, secili, anahtar = "genel", onay }) {
    const sec = new Set(secili);
    const tum = gruplar.flatMap((g) => g.ogeler.map((o) => o.id));
    const onAyarlar = yerel.al("strategum_onayar_" + anahtar, {});
    const son = yerel.al("strategum_son_" + anahtar, []);
    const govde = document.createElement("div");
    govde.innerHTML = `<input type="search" placeholder="Ara…" style="width:100%;margin-bottom:6px" data-ara>
      <div class="satir" style="margin:6px 0 2px"><button class="dugme kucuk" data-hepsi>Tümünü seç</button><button class="dugme kucuk" data-temizle>Temizle</button>
        ${Object.keys(onAyarlar).length ? `<select data-onayar><option value="">Kayıtlı seçimler…</option>${Object.keys(onAyarlar).map((k) => `<option>${escH(k)}</option>`).join("")}</select>` : ""}</div>
      ${son.length ? `<div class="coklu-grup">Son kullanılan</div><div class="satir">${son.slice(0, 3).map((l, i) => `<button class="dugme kucuk" data-son="${i}">${escH(l.map((id) => (gruplar.flatMap((g) => g.ogeler).find((o) => o.id === id) || {}).ad || id).slice(0, 2).join(", "))}${l.length > 2 ? ` +${l.length - 2}` : ""}</button>`).join("")}</div>` : ""}
      <div class="coklu-liste">${gruplar.map((g, gi) => `<div class="coklu-grup" data-g="${gi}">${escH(g.ad)}<button data-grup="${gi}">grubu seç</button></div>
        ${g.ogeler.map((o) => `<label class="coklu-oge" data-ad="${escH(katla(o.ad))}"><input type="checkbox" value="${escH(o.id)}" ${sec.has(o.id) ? "checked" : ""}>${o.renk ? `<span class="nokta" style="background:${o.renk}"></span>` : ""}<span>${escH(o.ad)}</span>${o.sayi != null ? `<small>${o.sayi}</small>` : ""}</label>`).join("")}`).join("")}</div>`;
    const as = altSayfa({ baslik, govde, alt: `<span class="soluk kucuk" data-sayac></span><span class="ara-bosluk"></span><button class="dugme kucuk" data-kaydet>Seçimi kaydet</button><button class="dugme ana" data-tamam>Uygula</button>` });
    const kutular = () => [...govde.querySelectorAll("input[type=checkbox]")];
    const yenile = () => { kutular().forEach((k) => k.checked = sec.has(k.value)); as.el.querySelector("[data-sayac]").textContent = `${sec.size} / ${tum.length} seçili`; };
    govde.addEventListener("change", (e) => { if (e.target.type === "checkbox") { e.target.checked ? sec.add(e.target.value) : sec.delete(e.target.value); yenile(); } });
    govde.querySelector("[data-hepsi]").onclick = () => { tum.forEach((x) => sec.add(x)); yenile(); };
    govde.querySelector("[data-temizle]").onclick = () => { sec.clear(); yenile(); };
    govde.querySelectorAll("[data-grup]").forEach((b) => b.onclick = () => { const g = gruplar[+b.dataset.grup]; const hepsi = g.ogeler.every((o) => sec.has(o.id)); g.ogeler.forEach((o) => hepsi ? sec.delete(o.id) : sec.add(o.id)); yenile(); });
    govde.querySelectorAll("[data-son]").forEach((b) => b.onclick = () => { sec.clear(); son[+b.dataset.son].forEach((x) => sec.add(x)); yenile(); });
    const oa = govde.querySelector("[data-onayar]"); if (oa) oa.onchange = () => { if (oa.value && onAyarlar[oa.value]) { sec.clear(); onAyarlar[oa.value].forEach((x) => sec.add(x)); yenile(); } };
    govde.querySelector("[data-ara]").addEventListener("input", (e) => { const q = katla(e.target.value); govde.querySelectorAll(".coklu-oge").forEach((l) => l.hidden = q && !l.dataset.ad.includes(q)); });
    as.el.querySelector("[data-kaydet]").onclick = () => {
      const ad = (prompt && false) || `Seçim ${Object.keys(onAyarlar).length + 1} (${sec.size})`;
      onAyarlar[ad] = [...sec]; yerel.koy("strategum_onayar_" + anahtar, onAyarlar); window.bildir ? window.bildir(t("Seçim kaydedildi") + ": " + ad) : 0;
    };
    as.el.querySelector("[data-tamam]").onclick = () => {
      if (!sec.size) { window.bildir && window.bildir(t("En az bir öğe seç.")); return; }
      const l = [...sec]; const yeniSon = [l, ...son.filter((x) => JSON.stringify(x) !== JSON.stringify(l))].slice(0, 5); yerel.koy("strategum_son_" + anahtar, yeniSon);
      as.kapat(); onay(l);
    };
    yenile();
    return as;
  }

  /* ---------------- Türkçe/İngilizce katlama (arama için) ---------------- */
  function katla(s) {
    return String(s || "").replace(/İ/g, "i").replace(/I/g, "ı").toLocaleLowerCase("tr")
      .replace(/ı/g, "i").replace(/ç/g, "c").replace(/ğ/g, "g").replace(/ö/g, "o").replace(/ş/g, "s").replace(/ü/g, "u").replace(/â/g, "a").replace(/î/g, "i").replace(/û/g, "u")
      .normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/\s+/g, " ").trim();
  }

  /* ---------------- komut paleti ---------------- */
  let dizin = null, dizinDil = null;
  function dizinKur() {
    const D = window.D; if (!D) return [];
    const l = [];
    const ekle = (tur, baslik, alt, link, metin, oncelik = 0) => l.push({ tur, baslik, alt, link, k: katla(baslik), m: katla(metin || ""), oncelik });
    const SAYFALAR = [["#/", "Bugün"], ["#/kutuphane", "Kütüphane"], ["#/yollar", "Öğrenme yolları"], ["#/test", "Test merkezi"], ["#/okuma", "Gözlem testleri"], ["#/kartlar", "Kart tekrarı"],
      ["#/masa", "Çalışma masası"], ["#/hatalarim", "Hatalarım"], ["#/test?mod=senaryo", "Senaryo maratonu"], ["#/arsiv", "Orijinal kitaplar"], ["#/atlas", "Görsel atlas"], ["#/alintilar", "Alıntılarım"], ["#/ara", "Tam metin arama"],
      ["#/istatistik", "İlerleme"], ["#/ayarlar", "Ayarlar"]];
    SAYFALAR.forEach(([h, a]) => ekle("sayfa", t(a), "", h, a + " " + t(a), 3));
    const AYAR = [["Tema", "tema"], ["Dil", "dil"], ["Yazı boyutu", "tipografi"], ["Sıralı mod ve geçme barajı", "ogrenme"], ["Günlük hedef", "ogrenme"], ["Yapay zekâ asistanı", "ai"], ["Yedekleme ve veri", "veri"], ["Alt gezinme", "gezinme"], ["Erişilebilirlik", "erisim"]];
    AYAR.forEach(([a, b]) => ekle("ayar", t(a), t("Ayarlar"), "#/ayarlar?b=" + b, a + " " + t(a), 1));
    ekle("komut", t("Odak modu"), t("Komut"), "komut:odak", "odak focus", 2);
    ekle("komut", t("Arayüz dili: English / Türkçe"), t("Komut"), "komut:dil", "dil language english turkce", 2);
    ekle("komut", t("Kenar çubuğunu daralt / genişlet"), t("Komut"), "komut:yan", "sidebar kenar", 1);
    for (const [kid, k] of Object.entries(D.kitaplar)) ekle("kitap", k.ad, k.yazar, "#/kitap/" + kid, [k.ad, k.yazar, k.en?.ad, k.aciklama].join(" "), 2);
    for (const m of D.moduller) {
      const ka = D.kitaplar[m.kitap]?.ad || "";
      ekle("modul", m.baslik, `${ka} · ${m.alt || m.bolum}`, `#/modul/${m.id}/ogren`, [m.baslik, m.alt, m.ozet, m.id].join(" "), 1);
      m.dersler.forEach((d, i) => ekle("ders", d.baslik, `${m.baslik} · ${ka}`, `#/modul/${m.id}/ogren?ders=${i}`, d.baslik + " " + (d.metin || "").slice(0, 400)));
      m.puf.forEach((p) => ekle("puf", p.length > 110 ? p.slice(0, 110) + "…" : p, `${t("Püf noktası")} · ${m.baslik}`, `#/modul/${m.id}/puf`, p));
      m.senaryolar.forEach((s) => ekle("senaryo", s.soru, `${t("Senaryo")} · ${m.baslik}`, `#/modul/${m.id}/uygula`, s.durum + " " + s.soru));
      m.sorular.forEach((s) => ekle("soru", s.soru, `${t("Soru")} · ${m.baslik}`, `#/modul/${m.id}/test`, s.soru + " " + s.secenekler.join(" ")));
      m.kartlar.forEach((c) => ekle("kart", c.on, `${t("Kart")} · ${(c.arka || "").slice(0, 80)}`, `#/modul/${m.id}/kartlar`, c.on + " " + c.arka));
      m.dersler.forEach((d) => (d.gorseller || []).forEach((y) => ekle("gorsel", d.baslik, `${t("Görsel")} · ${m.baslik}`, `#/atlas?q=${encodeURIComponent(d.baslik)}`, d.baslik)));
    }
    const P = window.P;
    (P?.alintilar || []).forEach((a) => { if (a.metin) ekle("alinti", a.metin.length > 110 ? a.metin.slice(0, 110) + "…" : a.metin, t("Alıntı"), "#/alintilar", a.metin + " " + (a.not || "")); });
    dizinDil = JSON.stringify(window.DIL?.get());
    return l;
  }
  const TUR_AD = { sayfa: "Sayfalar", komut: "Komutlar", ayar: "Ayarlar", kitap: "Kitaplar", modul: "Modüller", ders: "Dersler", puf: "Püf noktaları", senaryo: "Senaryolar", soru: "Sorular", kart: "Kartlar", gorsel: "Görseller", alinti: "Alıntılar" };
  const TUR_IK = { sayfa: "→", komut: "⌘", ayar: "⚙", kitap: "▤", modul: "◆", ders: "¶", puf: "✓", senaryo: "⑂", soru: "?", kart: "▭", gorsel: "▣", alinti: "❝" };
  const TUR_SINIR = { sayfa: 5, komut: 3, ayar: 4, kitap: 6, modul: 8, ders: 8, puf: 5, senaryo: 5, soru: 6, kart: 5, gorsel: 4, alinti: 4 };
  function ara(q) {
    if (!dizin || dizinDil !== JSON.stringify(window.DIL?.get())) dizin = dizinKur();
    const qq = katla(q); if (!qq) return [];
    const parca = qq.split(" ").filter(Boolean);
    const sonuc = [];
    for (const o of dizin) {
      let puan = 0, tamam = true;
      for (const p of parca) {
        const ib = o.k.indexOf(p);
        if (ib >= 0) puan += ib === 0 ? 30 : (o.k[ib - 1] === " " ? 20 : 10);
        else if (o.m.includes(p)) puan += 3;
        else { tamam = false; break; }
      }
      if (!tamam) continue;
      if (o.k === qq) puan += 50;
      puan += o.oncelik * 6 - Math.min(o.k.length, 120) / 40;
      sonuc.push([puan, o]);
    }
    sonuc.sort((a, b) => b[0] - a[0]);
    const say = {}; const cikti = [];
    for (const [, o] of sonuc) { say[o.tur] = (say[o.tur] || 0) + 1; if (say[o.tur] <= TUR_SINIR[o.tur]) cikti.push(o); if (cikti.length >= 60) break; }
    const sira = Object.keys(TUR_AD);
    return cikti.sort((a, b) => sira.indexOf(a.tur) - sira.indexOf(b.tur));
  }
  function vurgu(metin, q) {
    const e = escH(metin); const parca = katla(q).split(" ").filter((p) => p.length > 1);
    if (!parca.length) return e;
    const k = katla(metin); const isaret = new Array(metin.length).fill(false);
    if (k.length === metin.length) for (const p of parca) { let i = k.indexOf(p); while (i >= 0) { for (let j = i; j < i + p.length; j++) isaret[j] = true; i = k.indexOf(p, i + p.length); } }
    let s = "", ac = false;
    for (let i = 0; i < metin.length; i++) { if (isaret[i] && !ac) { s += "<mark>"; ac = true; } if (!isaret[i] && ac) { s += "</mark>"; ac = false; } s += escH(metin[i]); }
    return ac ? s + "</mark>" : s;
  }
  let paletEl = null;
  function paletAc(baslangic = "") {
    if (paletEl) return paletEl.querySelector("input").focus();
    const katman = document.createElement("div"); katman.id = "katman";
    const p = document.createElement("div"); p.className = "palet"; p.setAttribute("role", "dialog"); p.setAttribute("aria-label", "Komut paleti");
    p.innerHTML = `<div class="palet-girdi">${svg("ara").replace("<svg", '<svg width="20" height="20" style="stroke:currentColor;fill:none;stroke-width:1.8;flex:none"')}<input type="search" placeholder="Kitap, modül, ders, soru, kart, alıntı, ayar ara…" aria-label="Ara" autocomplete="off" spellcheck="false"><kbd>Esc</kbd><button class="dugme kucuk hayalet" data-kapat aria-label="Kapat">✕</button></div>
      <div class="palet-sonuc" role="listbox"></div>
      <div class="palet-alt"><span>↑↓ ${t("seç")}</span><span>Enter ${t("aç")}</span><span>Esc ${t("kapat")}</span><span>${t("Türkçe karakter gerekmez: “goz” → göz")}</span></div>`;
    document.body.append(katman, p); requestAnimationFrame(() => katman.classList.add("acik"));
    paletEl = p;
    const girdi = p.querySelector("input"), kutu = p.querySelector(".palet-sonuc");
    let liste = [], secili = 0, zam = null;
    const ciz = () => {
      const q = girdi.value;
      liste = q.trim() ? ara(q) : (dizin || (dizin = dizinKur())).filter((o) => o.tur === "sayfa" || o.tur === "komut");
      secili = Math.min(secili, Math.max(0, liste.length - 1));
      let grup = "";
      kutu.innerHTML = liste.length ? liste.map((o, i) => { const g = o.tur !== grup ? `<div class="palet-grup">${t(TUR_AD[o.tur])}</div>` : ""; grup = o.tur;
        return `${g}<a class="palet-oge ${i === secili ? "secili" : ""}" data-i="${i}" role="option" href="${o.link.startsWith("komut:") ? "javascript:void 0" : o.link}"><span class="po-tur">${TUR_IK[o.tur]}</span><span class="po-metin"><b data-icerik>${vurgu(o.baslik, q)}</b><span data-icerik>${escH(o.alt || "")}</span></span></a>`; }).join("")
        : `<div class="bos">${t("Sonuç yok.")}</div>`;
    };
    const ac = (i) => {
      const o = liste[i]; if (!o) return;
      // katman kaydını geri almadan yerine hedefi yaz (history.back ile yarışmasın)
      if (o.link.startsWith("komut:")) kapat(); else { kapat(true); yigin.pop(); }
      if (o.link === "komut:odak") return odak(true);
      if (o.link === "komut:dil") return dilDegistir(window.DIL.arayuz() === "en" ? "tr" : "en");
      if (o.link === "komut:yan") return $("#yan-daralt").click();
      history.replaceState(null, "", o.link); window.dispatchEvent(new HashChangeEvent("hashchange"));
    };
    girdi.addEventListener("input", () => { clearTimeout(zam); zam = setTimeout(() => { secili = 0; ciz(); }, 70); });
    girdi.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown") { e.preventDefault(); secili = Math.min(liste.length - 1, secili + 1); ciz(); kutu.querySelector(".secili")?.scrollIntoView({ block: "nearest" }); }
      else if (e.key === "ArrowUp") { e.preventDefault(); secili = Math.max(0, secili - 1); ciz(); kutu.querySelector(".secili")?.scrollIntoView({ block: "nearest" }); }
      else if (e.key === "Enter") { e.preventDefault(); ac(secili); }
      else if (e.key === "Escape") { e.preventDefault(); kapat(); }
    });
    kutu.addEventListener("click", (e) => { const a = e.target.closest(".palet-oge"); if (a) { e.preventDefault(); ac(+a.dataset.i); } });
    p.querySelector("[data-kapat]").onclick = () => kapat();
    katman.onclick = () => kapat();
    let kapandi = false;
    function kapat(geriden) { if (kapandi) return; kapandi = true; katman.remove(); p.remove(); paletEl = null; if (!geriden) katmanKapat(); }
    katmanAc(() => kapat(true));
    girdi.value = baslangic; ciz(); setTimeout(() => girdi.focus(), 30);
  }

  /* ---------------- odak modu ---------------- */
  function odak(ac) {
    const durum = ac ?? !document.body.classList.contains("odak");
    document.body.classList.toggle("odak", durum);
    if (durum) bildirG(t("Odak modu: Esc ile çık"));
  }
  const bildirG = (m) => window.bildir ? window.bildir(m) : 0;

  /* ---------------- dil ---------------- */
  function dilDegistir(arayuz) {
    window.DIL.ayarla({ arayuz });
    if (window.P?.ayarlar) { window.P.ayarlar.dil = window.DIL.get(); window.kaydet && window.kaydet(); }
    dizin = null;
    navCiz(); if (window.yanCiz && window.D) window.yanCiz();
    $("#ust-dil").textContent = arayuz.toUpperCase(); dilSegment();
    if (window.yonlendir && window.D) window.yonlendir();
  }
  function dilMenusu() {
    const d = window.DIL.get();
    const seg = (ad, secenek) => `<div class="segment" data-ad="${ad}">${secenek.map(([v, e]) => `<button type="button" data-v="${v}" class="${d[ad] === v ? "aktif" : ""}">${e}</button>`).join("")}</div>`;
    const enOran = window.D ? window.D.moduller.filter((m) => m._en).length : 0;
    const as = altSayfa({ baslik: t("Dil"), govde: `
      <div class="form-satir"><b>${t("Arayüz")}</b>${seg("arayuz", [["tr", "Türkçe"], ["en", "English"]])}</div>
      <div class="form-satir"><b>${t("Dersler")}</b>${seg("ders", [["tr", "TR"], ["en", "EN"], ["iki", t("İki dilli")]])}</div>
      <div class="form-satir"><b>${t("Sorular")}</b>${seg("soru", [["tr", "TR"], ["en", "EN"]])}</div>
      <div class="form-satir"><b>${t("Açıklamalar")}</b>${seg("aciklama", [["tr", "TR"], ["en", "EN"]])}</div>
      <div class="form-satir"><b>${t("Yapay zekâ")}</b>${seg("ai", [["tr", "TR"], ["en", "EN"]])}</div>
      <p class="soluk kucuk" style="margin:12px 0 0">${t("İngilizce içerik şu an {n} modülde var; diğerlerinde Türkçe gösterilir ve TR etiketi çıkar. Orijinal kitap metni her zaman kitabın kendi dilindedir. İlerleme dil değişince bölünmez.", { n: enOran })}</p>` });
    as.govde.querySelectorAll(".segment").forEach((sg) => sg.onclick = (e) => {
      const b = e.target.closest("button"); if (!b) return;
      const ad = sg.dataset.ad; const v = b.dataset.v;
      sg.querySelectorAll("button").forEach((x) => x.classList.toggle("aktif", x === b));
      if (ad === "arayuz") { as.kapat(); dilDegistir(v); return; }
      window.DIL.ayarla({ [ad]: v });
      if (window.P?.ayarlar) { window.P.ayarlar.dil = window.DIL.get(); window.kaydet && window.kaydet(); }
    });
  }

  /* ---------------- başlık senkronu (mobil üst çubuk) ---------------- */
  /* Trader Math üst çubuğu: konum izi (bölüm › sayfa) */
  const BOLUM = { "": ["#/", "Bugün"], kutuphane: ["#/kutuphane", "Kütüphane"], kitap: ["#/kutuphane", "Kütüphane"], modul: ["#/kutuphane", "Kütüphane"], yollar: ["#/yollar", "Öğrenme yolları"],
    kavram: ["#/kavram", "Kavram dersleri"], test: ["#/test", "Test merkezi"], okuma: ["#/okuma", "Gözlem testleri"], kartlar: ["#/kartlar", "Kart tekrarı"], arsiv: ["#/arsiv", "Orijinal kitaplar"],
    oku: ["#/arsiv", "Orijinal kitaplar"], atlas: ["#/atlas", "Görsel atlas"], alintilar: ["#/alintilar", "Alıntılarım"], ara: ["#/ara", "Ara"], istatistik: ["#/istatistik", "İlerleme"], ayarlar: ["#/ayarlar", "Ayarlar"], hatalarim: ["#/hatalarim", "Hatalarım"], masa: ["#/masa", "Çalışma masası"] };
  function yolCiz() {
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0]; const ilk = h.split("/")[0];
    const b = BOLUM[ilk]; const parca = [];
    let tt = document.title.replace(/ · Strategum$/, "") || "Strategum";
    if (tt === "Strategum" && b) tt = t(b[1]);
    $("#ust-baslik").textContent = tt;
    if (b && t(b[1]) !== tt && b[1] !== tt) parca.push(`<a href="${b[0]}">${escH(t(b[1]))}</a><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>`);
    parca.push(`<b>${escH(tt)}</b>`);
    $("#ust-yol").innerHTML = parca.join("");
  }
  window.addEventListener("hashchange", () => setTimeout(yolCiz, 0));
  new MutationObserver(yolCiz).observe(document.querySelector("title"), { childList: true, characterData: true, subtree: true });

  /* ---------------- klavye ---------------- */
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && (e.key === "k" || e.key === "K")) { e.preventDefault(); paletAc(); return; }
    if (e.key === "Escape" && document.body.classList.contains("odak") && !paletEl && !aktifSayfa) { odak(false); return; }
    if (e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName) && !document.activeElement?.isContentEditable) { e.preventDefault(); paletAc(); }
  });
  $("#odak-cik").onclick = () => odak(false);

  /* yapay zekâ düğmesi: aşağı kaydırırken gizlen, yukarı kaydırınca görün (içeriği örtmesin) */
  let sonY = 0;
  window.addEventListener("scroll", () => { const y = window.scrollY; const d = $("#ai-dugme"); if (d) d.classList.toggle("gizli", y > sonY + 4 && y > 200); if (Math.abs(y - sonY) > 4) sonY = y; }, { passive: true });

  /* ---------------- başlat ---------------- */
  navCiz(); yanKur();
  $("#ust-dil").textContent = (window.DIL?.arayuz() || "tr").toUpperCase();
  window.addEventListener("dil-degisti", () => { dizin = null; });
  window.KABUK = { navCiz, altNavCiz, altAktif, altSayfa, onayla, cokluSec, paletAc, odak, katla, katmanAc, katmanKapat, oturumKorumasi, svg, dilDegistir, dilMenusu, ALT_SECENEK, altNavSecim, yerel, menuKapat };
})();
