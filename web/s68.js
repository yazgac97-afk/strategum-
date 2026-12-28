/* =====================================================================
   STRATEGUM 6.8 — sorun defterinde açık kalanlar
   J4  Hata → ders → teste dönüş: yanlış cevapta ilgili ders yan çekmecede açılır, test yerinde kalır
   Hatalarım sayfası: kitap / tür / neden / zaman filtreleri, "Üçünü şimdi tekrar et"
   J2  Alıntı → orijinal metin → aynı paragraf (çapa + "Alıntılarıma dön")
   S11 Orijinal kitaplar: kapsam sayıları katalogdan (ders, soru, kart, görsel, sayfa, metin / eksik)
   Kısayol sayfası (?), "Bu öğeyi bildir", Atla / Bitir ayrımı (Bitir onay ister)
   ===================================================================== */
(function () {
  "use strict";
  const $1 = (s, k = document) => k.querySelector(s);
  const katla = (s) => String(s || "").toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i");
  const BOS = new Set("kitap kitaba kitapta kitabin yazar yazara yazarin gore olarak ozellikle sekilde ve veya ile bir bu şu o da de ki mi mu ne için gibi daha en çok az her hiç kadar sonra önce ama fakat yani the a an of to in and or is are be for on with as by at from that this it its".split(" ").map(katla));
  const kelimeler = (s) => katla(s).split(/[^a-z0-9ğüşöç]+/).filter((w) => w.length >= 4 && !BOS.has(w));

  /* ---------- J4: sorunun dersini bul (soru + doğru şık + açıklama ↔ ders başlığı/metni) ---------- */
  function dersBul(m, q) {
    if (!m?.dersler?.length) return -1;
    const sorgu = new Set(kelimeler([q.soru, q.durum, q.secenekler?.[q.dogru], q.aciklama].filter(Boolean).join(" ")));
    let en = -1, enP = 0;
    m.dersler.forEach((d, i) => {
      const k = kelimeler([d.baslik, d.baslik, d.metin, (d.noktalar || []).join(" ")].join(" "));
      let p = 0; const goruldu = new Set();
      for (const w of k) { if (goruldu.has(w)) continue; goruldu.add(w); if (sorgu.has(w)) p += w.length > 6 ? 2 : 1; else for (const s of sorgu) if (s.length >= 6 && w.startsWith(s.slice(0, 6))) { p += 1; break; } }
      if (p > enP) { enP = p; en = i; }
    });
    return en < 0 ? 0 : en;
  }
  window.dersBul = dersBul;

  function vurgula(kok, terimler) {
    if (!terimler.length) return;
    const yur = document.createTreeWalker(kok, NodeFilter.SHOW_TEXT); const dugum = [];
    while (yur.nextNode()) dugum.push(yur.currentNode);
    const re = new RegExp(`(${terimler.map((x) => x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|")})`, "gi");
    for (const n of dugum) {
      if (!re.test(n.nodeValue)) continue; re.lastIndex = 0;
      const span = document.createElement("span"); span.innerHTML = esc(n.nodeValue).replace(re, "<mark>$1</mark>"); n.replaceWith(...span.childNodes);
    }
  }

  /* ders çekmecesi: test ekranından çıkmadan dersi okut, kapatınca aynı soruya dön */
  window.dersCekmecesi = function (m, q, ops = {}) {
    if (!m || !MOD[m.id]) return;
    let i = Number.isInteger(ops.i) ? ops.i : dersBul(m, q);
    const anahtar = q ? [...new Set(kelimeler([q.secenekler?.[q.dogru], q.aciklama].join(" ")))].filter((w) => w.length >= 5).slice(0, 8) : [];
    const kap = document.createElement("div");
    const as = KABUK.altSayfa({ baslik: `📖 ${t("Ders")}`, govde: kap, genis: true,
      alt: `${ops.tekrarEt ? `<button class="dugme" data-c="sonra">${t("Turun sonunda yeniden sor")}</button>` : ""}<span class="ara-bosluk"></span><button class="dugme ana" data-c="don">${ops.donusYazi || t("Teste dön")}</button>`,
      kapaninca: ops.kapaninca });
    as.el.classList.add("ders-cekmece");
    const ciz = () => {
      const d = m.dersler[i];
      kap.innerHTML = `<div class="soluk kucuk"><span data-icerik>${esc(kitapAd(m.kitap))} · ${esc(m.baslik)}</span> · ${t("ders")} ${i + 1} / ${m.dersler.length}</div>
        <h2 data-icerik style="margin:6px 0 10px">${esc(d.baslik)}</h2>
        ${q ? `<div class="ders-cekmece-ipucu"><b>${t("Doğru cevap")}:</b> <span data-icerik>${esc(q.secenekler[q.dogru])}</span></div>` : ""}
        <div class="ders-cekmece-govde">${dersGovdeHtml(d)}</div>
        ${d.gorseller?.length ? `<div class="ders-cekmece-gorsel">${d.gorseller.slice(0, 4).map((g) => gorselHtml(g.yol || g, g.baslik || "")).join("")}</div>` : ""}
        <div class="satir" style="margin-top:14px">${i > 0 ? `<button class="dugme kucuk" data-c="onceki">‹ ${t("Önceki ders")}</button>` : ""}<span class="ara-bosluk"></span>
          <a class="dugme kucuk hayalet" href="#/modul/${m.id}/ogren?ders=${i}" data-c="tam">${t("Modülde aç")}</a>
          ${i < m.dersler.length - 1 ? `<button class="dugme kucuk" data-c="sonraki">${t("Sonraki ders")} ›</button>` : ""}</div>`;
      vurgula($1(".ders-cekmece-govde", kap), anahtar);
      kap.querySelectorAll(".ders-cekmece-gorsel img").forEach((im, j) => { im.style.cursor = "zoom-in"; im.onclick = () => isikKutusu(d.gorseller.map((g) => ({ yol: g.yol || g, baslik: d.baslik })), j); });
      as.govde.scrollTop = 0;
    };
    kap.addEventListener("click", (e) => {
      const b = e.target.closest("[data-c]"); if (!b) return;
      if (b.dataset.c === "onceki") { i--; ciz(); }
      if (b.dataset.c === "sonraki") { i++; ciz(); }
      if (b.dataset.c === "tam" && ops.oturumda) { e.preventDefault(); KABUK.onayla({ baslik: t("Testten çıkılsın mı?"), metin: t("Modül sayfasına geçersen bu test burada biter. Cevapladıkların kaydedildi."), evet: t("Modüle git") }).then((ok) => { if (ok) { as.kapat(); location.hash = `#/modul/${m.id}/ogren?ders=${i}`; } }); }
    });
    as.el.querySelector(".alt-sayfa-alt")?.addEventListener("click", (e) => {
      const b = e.target.closest("[data-c]"); if (!b) return;
      if (b.dataset.c === "don") as.kapat();
      if (b.dataset.c === "sonra" && ops.tekrarEt) { ops.tekrarEt(); b.disabled = true; b.textContent = t("Turun sonunda yeniden gelecek"); }
    });
    if (q && ops.qid && P.sorular[ops.qid]) { P.sorular[ops.qid].ders_bakti = bugun(); kaydet(); }
    ciz();
    setTimeout(() => { as.govde.scrollTop = 0; as.el.querySelector('[data-c="don"]')?.focus({ preventScroll: true }); }, 90);   // altSayfa ilk düğmeye odaklanınca metin ortadan açılmasın
    return as;
  };

  /* ---------- "Bu öğeyi bildir" ---------- */
  const BILDIR_NEDEN = [["anahtar", "Cevap anahtarı yanlış"], ["belirsiz", "Soru belirsiz / iki şık doğru"], ["ceviri", "Çeviri ya da yazım hatası"], ["gorsel", "Görsel sorunlu"], ["diger", "Başka bir şey"]];
  window.ogeBildir = function (bilgi) {
    const kap = document.createElement("div");
    kap.innerHTML = `<p class="soluk kucuk" style="margin:0 0 10px">${t("Not cihazında kalır; Ayarlar > Bildirdiklerim'den kopyalayıp bana iletebilirsin.")}</p>
      <div class="secim-grup" id="bn-neden">${BILDIR_NEDEN.map(([v, a], j) => `<button data-v="${v}" class="${j ? "" : "aktif"}">${t(a)}</button>`).join("")}</div>
      <textarea id="bn-not" rows="3" style="width:100%;margin-top:10px" placeholder="${t("Kısa not (isteğe bağlı)")}"></textarea>`;
    let neden = "anahtar";
    const as = KABUK.altSayfa({ baslik: `⚑ ${t("Bu öğeyi bildir")}`, govde: kap, alt: `<span class="ara-bosluk"></span><button class="dugme ana" id="bn-kaydet">${t("Kaydet")}</button>` });
    $1("#bn-neden", kap).onclick = (e) => { const b = e.target.closest("button"); if (!b) return; neden = b.dataset.v; kap.querySelectorAll("#bn-neden button").forEach((x) => x.classList.toggle("aktif", x === b)); };
    $1("#bn-kaydet", as.el).onclick = () => {
      (P.bildirimler ||= []).push({ t: new Date().toISOString(), ...bilgi, neden, not: $1("#bn-not", kap).value.trim() });
      if (P.bildirimler.length > 300) P.bildirimler = P.bildirimler.slice(-300);
      kaydet(true); as.kapat(); bildir(t("Bildirim kaydedildi ⚑"));
    };
  };

  /* ---------- test ekranı: çekmece, bildir, Atla / Bitir ---------- */
  // app.js oturum motoru #geri içine data-ders-ac / data-bildir düğmelerini koyar; burada bağlanır
  document.addEventListener("click", (e) => {
    const b = e.target.closest("[data-ders-ac],[data-bildir]"); if (!b || !window.OTURUM68) return;
    const og = OTURUM68.og(+b.dataset.dersAc >= 0 ? +b.dataset.dersAc : +b.dataset.bildir);
    if (!og) return;
    if (b.hasAttribute("data-ders-ac")) dersCekmecesi(og.m, og.q, { qid: og.qid, oturumda: !OTURUM68.bitti(), tekrarEt: OTURUM68.bitti() ? null : () => OTURUM68.sonaEkle(og), kapaninca: () => setTimeout(() => { const n = document.getElementById("ileri"); if (n) n.focus(); }, 0) });
    else ogeBildir({ qid: og.qid, tur: og.tip, soru: og.q.soru, modul: og.m.id });
  });

  /* ---------- Hatalarım sayfası ---------- */
  const HF = { kitap: "", tur: "", neden: "", zaman: "" };
  function hataListesi() {
    const g = bugun();
    return soruHavuzu({ turler: ["soru", "senaryo", "gorsel"], sadeceAcik: false }).filter((o) => P.sorular[o.qid]?.hata).map((o) => ({ o, s: P.sorular[o.qid] }))
      .filter(({ o, s }) => (!HF.kitap || o.m.kitap === HF.kitap) && (!HF.tur || o.tip === HF.tur) && (!HF.neden || (HF.neden === "yok" ? !s.sebep : s.sebep === HF.neden))
        && (!HF.zaman || (HF.zaman === "bugun" ? s.son === g : HF.zaman === "hafta" ? s.son >= gunEkle(-7) : s.son < gunEkle(-7))))
      .sort((a, b) => (b.s.son || "").localeCompare(a.s.son || "") || b.s.y - a.s.y);
  }
  window.sayfaHatalarim = function () {
    baslikYaz("Hatalarım");
    const tum = soruHavuzu({ turler: ["soru", "senaryo", "gorsel"], sadeceAcik: false }).filter((o) => P.sorular[o.qid]?.hata);
    const l = hataListesi();
    const kitaplar = [...new Set(tum.map((x) => x.m.kitap))];
    const sec = (ad, ops) => `<select data-hf="${ad}" aria-label="${ad}">${ops.map(([v, a]) => `<option value="${v}" ${HF[ad] === v ? "selected" : ""}>${a}</option>`).join("")}</select>`;
    ana().innerHTML = `<div class="ust"><div><span class="ust-etiket">${t("Pratik")}</span><h1>${t("Hatalarım")}</h1><p class="soluk">${t("Yanlış yaptığın sorular. Bir soru iki kez üst üste doğru yapınca listeden düşer.")}</p></div></div>
      ${tum.length ? `<div class="kart hata-ust">
        <div class="hata-filtre">${sec("kitap", [["", t("Tüm kitaplar")], ...kitaplar.map((k) => [k, esc(kitapAd(k))])])}
          ${sec("tur", [["", t("Tüm türler")], ["soru", t("Bilgi")], ["senaryo", t("Senaryo")], ["gorsel", t("Görsel")]])}
          ${sec("neden", [["", t("Tüm nedenler")], ...HATA_SEBEPLERI.map(([v, a]) => [v, t(a)]), ["yok", t("Neden işaretlenmemiş")]])}
          ${sec("zaman", [["", t("Her zaman")], ["bugun", t("Bugün")], ["hafta", t("Son 7 gün")], ["eski", t("7 günden eski")]])}</div>
        <div class="satir" style="margin-top:12px"><span class="soluk"><b>${l.length}</b> / ${tum.length} ${t("soru")}</span><span class="ara-bosluk"></span>
          <button class="dugme ana" id="hf-uc" ${l.length ? "" : "disabled"}>${t("Üçünü şimdi tekrar et")}</button>
          <button class="dugme" id="hf-hepsi" ${l.length ? "" : "disabled"}>${t("Filtredekilerin hepsini çöz")} (${l.length})</button></div></div>
      <div class="hata-liste">${l.slice(0, 200).map(({ o, s }, j) => `<div class="hata-satir">
          <div class="hata-metin"><span class="soluk kucuk"><span data-icerik>${esc(kitapAd(o.m.kitap))} · ${esc(o.m.baslik)}</span> · ${s.y}× ${t("yanlış")} · ${t("son")}: ${esc(s.son || "—")}${s.sebep ? ` · ${t((HATA_SEBEPLERI.find((x) => x[0] === s.sebep) || [, ""])[1])}` : ""}</span>
            <div data-icerik>${o.tip === "senaryo" ? esc(o.q.durum) + " — " : ""}${esc(o.q.soru)}</div></div>
          <button class="dugme kucuk" data-hd="${j}">📖 ${t("Dersi oku")}</button></div>`).join("")}</div>`
      : `<div class="bos"><h2>${t("Hatan yok")}</h2><p class="soluk">${t("Test çözdükçe yanlışların burada toplanır.")}</p><a class="dugme ana" href="#/test">${t("Test merkezine git")}</a></div>`}`;
    ana().querySelectorAll("[data-hf]").forEach((s) => s.onchange = () => { HF[s.dataset.hf] = s.value; sayfaHatalarim(); });
    ana().querySelectorAll("[data-hd]").forEach((b) => b.onclick = () => { const { o } = l[+b.dataset.hd]; dersCekmecesi(o.m, o.q, { qid: o.qid, donusYazi: t("Kapat") }); });
    const bas = (liste, baslik) => oturumBaslat({ baslik, ogeler: liste, mod: "normal", donus: "#/hatalarim" });
    if ($1("#hf-uc")) $1("#hf-uc").onclick = () => bas(l.slice(0, 3).map((x) => x.o), t("Hatalarım — üç soru"));
    if ($1("#hf-hepsi")) $1("#hf-hepsi").onclick = () => bas(karistir(l.map((x) => x.o)), t("Hatalarım"));
  };
  const _y68 = yonlendir;
  yonlendir = function () {
    const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0];
    if (h !== "hatalarim") return _y68.apply(this, arguments);
    if (aktifTemizle) { aktifTemizle(); aktifTemizle = null; }
    document.body.classList.remove("menu-acik", "genis-icerik");
    navAktif("hatalarim"); KABUK.altAktif(); window.scrollTo(0, 0);
    return sayfaHatalarim();
  };

  /* ---------- J2: alıntıdan orijinal metne → aynı paragraf ---------- */
  const _akh = alintiKartHtml;
  alintiKartHtml = function (a) {
    let h = _akh(a);
    if (a.kaynak?.tip === "oku" && a.metin) {
      const parca = a.metin.replace(/\s+/g, " ").trim().slice(0, 90);
      h = h.replace(`href="#/oku/${a.kaynak.kitap}/${a.kaynak.pid}"`, `href="#/oku/${a.kaynak.kitap}/${a.kaynak.pid}?alinti=${encodeURIComponent(parca)}"`);
    }
    return h;
  };
  function cipaBul(metinKok, parca) {
    const hedef = katla(parca).replace(/\s+/g, " ").slice(0, 60);
    const bloklar = [...metinKok.querySelectorAll("p, li, blockquote, h2, h3, h4, div")].filter((el) => !el.querySelector("p, li, blockquote, div"));
    let bul = bloklar.find((el) => katla(el.textContent).replace(/\s+/g, " ").includes(hedef));
    if (!bul && hedef.length > 30) { const kisa = hedef.slice(0, 30); bul = bloklar.find((el) => katla(el.textContent).replace(/\s+/g, " ").includes(kisa)); }
    return bul;
  }
  const _so = sayfaOku;
  sayfaOku = async function (kod, pid) {
    await _so.apply(this, arguments);
    const parca = new URLSearchParams(location.hash.split("?")[1] || "").get("alinti");
    const metin = document.querySelector(".okuyucu-metin"); if (!parca || !metin) return;
    const el = cipaBul(metin, parca);
    const ust = document.querySelector(".okuyucu .ust");
    ust?.insertAdjacentHTML("afterend", `<div class="alinti-donus">❝ <span>${el ? t("Alıntının geçtiği paragraf işaretlendi.") : t("Alıntı bu bölümde bulunamadı; bölümün başındasın.")}</span><span class="ara-bosluk"></span><a class="dugme kucuk" href="#/alintilar">${t("Alıntılarıma dön")}</a></div>`);
    if (el) { el.classList.add("alinti-cipa"); setTimeout(() => el.scrollIntoView({ block: "center" }), 60); }
  };

  /* ---------- S11: kapsam sayıları katalogdan ---------- */
  const _sa = sayfaArsiv;
  sayfaArsiv = function () {
    _sa.apply(this, arguments);
    const satir = kitapSirali().map(([kid, k]) => {
      const ml = kitapMod(kid); const say = (f) => ml.reduce((a, m) => a + f(m), 0);
      const ders = say((m) => m.dersler.length), soru = say((m) => m.sorular.length + m.senaryolar.length), gorselS = say((m) => m.gorsel_sorular.length), kart = say((m) => m.kartlar.length);
      const gorsel = say((m) => m.dersler.reduce((x, d) => x + (d.gorseller?.length || 0), 0));
      const sayfa = k.sayfalar?.length || 0;
      const durum = k.okuyucu ? ["tam", t("Tam metin")] : sayfa ? ["tarama", t("Yalnız sayfa görüntüsü (metin yok)")] : ["eksik", t("Orijinal yok — yalnız dersler")];
      return { kid, k, ml: ml.length, ders, soru, gorselS, kart, gorsel, sayfa, durum };
    });
    const top = (a) => satir.reduce((x, s) => x + s[a], 0);
    const eksik = satir.filter((s) => s.durum[0] !== "tam").length;
    ana().insertAdjacentHTML("beforeend", `<div class="bolum-blok"><h2>${t("Kapsam")}</h2><span class="soluk kucuk">${t("Sayılar kitap kataloğundan hesaplanır")} · ${satir.length} ${t("kitap")}${eksik ? ` · ${eksik} ${t("kitapta orijinal metin yok")}` : ""}</span></div>
      <div class="tablo-kap"><table class="kapsam-tablo"><thead><tr><th>${t("Kitap")}</th><th>${t("Modül")}</th><th>${t("Ders")}</th><th>${t("Soru")}</th><th>${t("Görsel soru")}</th><th>${t("Kart")}</th><th>${t("Görsel")}</th><th>${t("Sayfa")}</th><th>${t("Orijinal")}</th></tr></thead>
      <tbody>${satir.map((s) => `<tr><td><a href="#/kitap/${s.kid}" data-icerik>${esc(kitapAd(s.kid))}</a></td><td>${s.ml}</td><td>${s.ders}</td><td>${s.soru}</td><td>${s.gorselS}</td><td>${s.kart}</td><td>${s.gorsel}</td><td>${s.sayfa || "—"}</td><td><span class="kapsam-durum ${s.durum[0]}">${s.durum[1]}</span></td></tr>`).join("")}</tbody>
      <tfoot><tr><th>${t("Toplam")}</th><th>${top("ml")}</th><th>${top("ders")}</th><th>${top("soru")}</th><th>${top("gorselS")}</th><th>${top("kart")}</th><th>${top("gorsel")}</th><th>${top("sayfa")}</th><th></th></tr></tfoot></table></div>`);
  };

  /* ---------- kısayol sayfası ---------- */
  const KISAYOL = [["Her yerde", [["Ctrl K", "Ara veya git (komut paleti)"], ["?", "Bu kısayol sayfası"], ["Esc", "Açık pencereyi kapat"]]],
    ["Test", [["1–4 · A–D", "Şık seç"], ["Enter · →", "Sonraki soru"]]],
    ["Kartlar", [["Boşluk", "Kartı çevir"], ["1 · 2 · 3 · 4", "Tekrar · Zor · İyi · Kolay"]]],
    ["Orijinal metin", [["← · →", "Önceki / sonraki bölüm"]]]];
  window.kisayolSayfasi = function () {
    KABUK.altSayfa({ baslik: `⌨ ${t("Klavye kısayolları")}`, govde: KISAYOL.map(([g, l]) => `<h4 class="kisayol-grup">${t(g)}</h4><div class="kisayol-liste">${l.map(([k, a]) => `<div><span>${k.split(" · ").map((x) => `<kbd>${esc(x)}</kbd>`).join(" ")}</span><span>${t(a)}</span></div>`).join("")}</div>`).join("") });
  };
  document.addEventListener("keydown", (e) => {
    if (e.key !== "?" || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
    if (document.querySelector(".alt-sayfa")) return;
    e.preventDefault(); kisayolSayfasi();
  });

  /* ---------- Ayarlar: kısayollar + bildirdiklerim ---------- */
  const _say = sayfaAyarlar;
  sayfaAyarlar = function () {
    _say.apply(this, arguments);
    const l = P.bildirimler || [];
    ana().insertAdjacentHTML("beforeend", `<div class="izgara iki ayar68">
      <div class="kart"><h3>⌨ ${t("Klavye kısayolları")}</h3><p class="soluk kucuk">${t("Klavyede ? tuşu da bu listeyi açar.")}</p><button class="dugme" id="a68-kisayol">${t("Kısayolları göster")}</button></div>
      <div class="kart"><h3>⚑ ${t("Bildirdiklerim")}</h3><p class="soluk kucuk">${l.length ? `${l.length} ${t("kayıt. Kopyalayıp bana iletebilirsin.")}` : t("Henüz bildirdiğin bir öğe yok. Test ekranında ⚑ Bildir ile kaydedilir.")}</p>
        <div class="satir"><button class="dugme" id="a68-kopya" ${l.length ? "" : "disabled"}>${t("Kopyala")}</button><button class="dugme tehlike" id="a68-sil" ${l.length ? "" : "disabled"}>${t("Temizle")}</button></div></div></div>`);
    $1("#a68-kisayol").onclick = kisayolSayfasi;
    $1("#a68-kopya").onclick = () => kopyala(l.map((b) => `[${b.t.slice(0, 10)}] ${b.qid || ""} · ${b.neden}${b.not ? " · " + b.not : ""}\n${b.soru || ""}`).join("\n\n"));
    $1("#a68-sil").onclick = () => KABUK.onayla({ baslik: t("Bildirimler silinsin mi?"), metin: t("Bu liste kalıcı olarak temizlenir."), evet: t("Temizle") }).then((ok) => { if (ok) { P.bildirimler = []; kaydet(true); sayfaAyarlar(); } });
  };
})();
