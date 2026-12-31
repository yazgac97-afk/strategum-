/* Beden Dili Akademi 3 — arayüz */
"use strict";

let D = null;            // içerik: {kitaplar, moduller}
let P = null;            // ilerleme
const MOD = {};          // id -> modül
Object.defineProperty(window, "D", { get: () => D, configurable: true });
Object.defineProperty(window, "P", { get: () => P, set: (v) => { P = v; }, configurable: true });
Object.defineProperty(window, "MOD", { get: () => MOD, configurable: true });
const $ = (s, el = document) => el.querySelector(s);
const ana = () => document.getElementById("ana");
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const bugun = () => new Date().toLocaleDateString("sv-SE");
const gunEkle = (n) => { const d = new Date(); d.setDate(d.getDate() + n); return d.toLocaleDateString("sv-SE"); };
const karistir = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const HARF = ["A", "B", "C", "D", "E"];
const HATA_SEBEPLERI = [["kural", "Kuralı unuttum"], ["karistirdim", "İki kavramı karıştırdım"], ["okuma", "Soruyu yanlış okudum"], ["emin", "Emin değildim"]];

const SEVIYELER = [
  [0, "Acemi"], [300, "Gözlemci"], [1000, "Okuyucu"], [2500, "Çözümleyici"], [5000, "Usta"], [10000, "Büyükusta"], [20000, "Zihin Okuyucu"],
];

/* ---------------- ilerleme ---------------- */
function bosIlerleme() {
  return {
    surum: 3, xp: 0, gunler: {}, seri: { son: null, uzunluk: 0, en_uzun: 0 },
    moduller: {}, kartlar: {}, sorular: {}, gecmis: [], rozetler: [],
    ayarlar: { sirali: false, baraj: 70, tema: "koyu", yazi: 16, gunluk_hedef: 60, yeni_kart: 20 },
  };
}
let kayitZaman = null;
/* Kayıt durumu (masaüstü): sunucu her yazımda dosyanın sürüm izini (rev) döndürür. Başka bir pencere dosyayı
   değiştirdiyse sunucu 409 verir; bu pencere sessizce üzerine yazmaz, kullanıcıya sorar. */
const KAYIT = { rev: null, cakisma: false, hata: false, ucusta: null, bekleyen: false };
function ilerlemeOkuYanit(r) { KAYIT.rev = r.headers.get("X-Strategum-Rev") || null; return r.json(); }
function ilerlemeSunucuyaYaz(zorla) {
  if (KAYIT.cakisma && !zorla) return Promise.resolve(false);
  if (KAYIT.ucusta) { KAYIT.bekleyen = true; return KAYIT.ucusta; }   // sıra: rev bir önceki yanıta bağlı
  const govde = JSON.stringify(P);
  const h = { "Content-Type": "application/json", "X-Strategum": "1" };
  if (KAYIT.rev) h["X-Strategum-Rev"] = KAYIT.rev;
  if (zorla) h["X-Strategum-Zorla"] = "1";
  KAYIT.ucusta = fetch("/api/ilerleme", { method: "POST", headers: h, body: govde, keepalive: govde.length < 60000 })
    .then(async (r) => {
      if (r.status === 409) { KAYIT.cakisma = true; kayitUyari("cakisma"); return false; }
      if (!r.ok) throw new Error("HTTP " + r.status);
      const j = await r.json(); if (j.rev) KAYIT.rev = j.rev;
      KAYIT.cakisma = false; if (KAYIT.hata) { KAYIT.hata = false; kayitUyari(null); }
      return true;
    })
    .catch(() => { KAYIT.hata = true; kayitUyari("hata"); return false; })
    .finally(() => { KAYIT.ucusta = null; if (KAYIT.bekleyen) { KAYIT.bekleyen = false; ilerlemeSunucuyaYaz(); } });
  return KAYIT.ucusta;
}
function kayitUyari(tur) {
  let u = document.getElementById("kayit-uyari");
  if (!tur) { if (u) u.remove(); return; }
  if (!u) { u = document.createElement("div"); u.id = "kayit-uyari"; u.setAttribute("role", "alert"); document.body.appendChild(u); }
  const en = window.DIL && DIL.get && DIL.get().arayuz === "en";
  if (tur === "cakisma") {
    u.innerHTML = en
      ? `<b>Progress changed in another window.</b> This window stopped saving so neither copy is overwritten silently. <span class="satir"><button class="dugme ana kucuk" data-k="yukle">Load the other window's progress</button><button class="dugme kucuk" data-k="zorla">Keep this window's progress</button></span>`
      : `<b>İlerleme başka bir pencerede değişti.</b> İki kopyadan biri sessizce silinmesin diye bu pencere kaydetmeyi durdurdu. <span class="satir"><button class="dugme ana kucuk" data-k="yukle">Öbür penceredeki ilerlemeyi yükle</button><button class="dugme kucuk" data-k="zorla">Bu penceredekini kaydet</button></span>`;
  } else {
    u.innerHTML = en
      ? `<b>Progress could not be saved.</b> Is the console window still open? Your changes stay in this window. <span class="satir"><button class="dugme ana kucuk" data-k="tekrar">Try again</button></span>`
      : `<b>İlerleme kaydedilemedi.</b> Konsol penceresi açık mı? Değişikliklerin bu pencerede duruyor. <span class="satir"><button class="dugme ana kucuk" data-k="tekrar">Yeniden dene</button></span>`;
  }
  u.onclick = (e) => {
    const k = e.target.closest("button")?.dataset.k; if (!k) return;
    if (k === "yukle") location.reload();
    else if (k === "zorla") { if (confirm(en ? "Overwrite the progress saved by the other window with this window's progress?" : "Öbür pencerenin kaydettiği ilerleme, bu penceredekiyle değiştirilsin mi? (Bugünün yedeği klasörde kalır.)")) ilerlemeSunucuyaYaz(true).then((ok) => { if (ok) { kayitUyari(null); bildir(en ? "Saved" : "Kaydedildi"); } }); }
    else if (k === "tekrar") ilerlemeSunucuyaYaz();
  };
}
function kaydet(hemen) {
  clearTimeout(kayitZaman);
  const yap = () => ilerlemeSunucuyaYaz();
  if (hemen) yap(); else kayitZaman = setTimeout(yap, 400);
}
function mp(mid) { return (P.moduller[mid] ||= { okunan: [], test: 0, test_sayi: 0, gorsel: 0, senaryo: 0, puf: false }); }
function xpEkle(n) {
  if (!n) return;
  P.xp += n;
  const g = bugun();
  P.gunler[g] = (P.gunler[g] || 0) + n;
  if (P.seri.son !== g) {
    P.seri.uzunluk = P.seri.son === gunEkle(-1) ? P.seri.uzunluk + 1 : 1;
    P.seri.son = g;
    P.seri.en_uzun = Math.max(P.seri.en_uzun || 0, P.seri.uzunluk);
  }
  kaydet();
  seviyeCiz();
}
function seviye(xp = P.xp) {
  let i = 0;
  while (i + 1 < SEVIYELER.length && xp >= SEVIYELER[i + 1][0]) i++;
  const [alt, ad] = SEVIYELER[i];
  const ust = SEVIYELER[i + 1] ? SEVIYELER[i + 1][0] : alt + 10000;
  return { ad, alt, ust, oran: (xp - alt) / (ust - alt), sonraki: SEVIYELER[i + 1]?.[1] };
}
function rozet(ad) {
  if (!P.rozetler.includes(ad)) { P.rozetler.push(ad); kaydet(); bildir("Rozet kazandın: " + ad); }
}
function soruKaydet(qid, dogruMu) {
  const s = (P.sorular[qid] ||= { d: 0, y: 0, son: null, hata: false });
  if (dogruMu) { s.d++; if (s.hata) s.seri_d = (s.seri_d || 0) + 1; if ((s.seri_d || 0) >= 2) s.hata = false; }
  else { s.y++; s.hata = true; s.seri_d = 0; }
  s.son = bugun();
}

/* ---------------- yardımcılar ---------------- */
/* 6.5 (S07): dokunmatik ekranda klavye kısayolu ipuçları gizlenir; fiziksel klavye kullanılınca görünür olur */
(function () {
  const isaretle = (e) => {
    if (e.isComposing || (e.target && e.target.closest && e.target.closest("input, textarea, select, [contenteditable]"))) return;
    if (/^(Arrow|Enter$| $|Tab$|[1-4a-dA-D]$)/.test(e.key)) document.documentElement.classList.add("fiziksel-klavye");
  };
  document.addEventListener("keydown", isaretle, true);
  document.addEventListener("pointerdown", (e) => { if (e.pointerType === "touch") document.documentElement.classList.remove("fiziksel-klavye"); }, true);
})();
function bildir(m) {
  const b = document.getElementById("bildirim");
  b.textContent = m; b.classList.add("goster");
  clearTimeout(bildir.z); bildir.z = setTimeout(() => b.classList.remove("goster"), 2600);
}
const kitapMod = (kid) => D.moduller.filter((m) => m.kitap === kid);
const kitapSirali = () => Object.entries(D.kitaplar).sort((a, b) => a[1].sira - b[1].sira);
function modulAcik(m) {
  if (!P.ayarlar.sirali || (P.atlanan || {})[m.id]) return true;
  const l = kitapMod(m.kitap);
  const i = l.indexOf(m);
  if (i <= 0) return true;
  return (mp(l[i - 1].id).test || 0) >= P.ayarlar.baraj;
}
function modulYuzde(m) {
  const p = mp(m.id);
  const parca = [];
  if (m.dersler.length) parca.push([p.okunan.length / m.dersler.length, .35]);
  if (m.sorular.length) parca.push([Math.min(1, (p.test || 0) / Math.max(1, P.ayarlar.baraj)), .45]);
  if (m.gorsel_sorular.length) parca.push([Math.min(1, (p.gorsel || 0) / 70), .2]);
  const w = parca.reduce((a, x) => a + x[1], 0) || 1;
  return Math.round(parca.reduce((a, x) => a + x[0] * x[1], 0) / w * 100);
}
function kitapYuzde(kid) {
  const l = kitapMod(kid);
  return l.length ? Math.round(l.reduce((a, m) => a + modulYuzde(m), 0) / l.length) : 0;
}
function kartlarHepsi(filtre) {
  const out = [];
  for (const m of D.moduller) {
    if (filtre && !filtre(m)) continue;
    m.kartlar.forEach((k, i) => out.push({ id: `${m.id}:k${i}`, k, m }));
  }
  return out;
}
function vadeli(filtre) {
  const g = bugun();
  return kartlarHepsi(filtre).filter((x) => P.kartlar[x.id] && P.kartlar[x.id].sonraki <= g);
}
function yeniKartlar(filtre) {
  return kartlarHepsi((m) => (!filtre || filtre(m)) && modulAcik(m) && mp(m.id).okunan.length > 0).filter((x) => !P.kartlar[x.id]);
}
function kartDegerlendir(id, kalite) {   // 0 tekrar, 1 zor, 2 iyi, 3 kolay  (SM-2)
  const d = P.kartlar[id] || { ef: 2.5, aralik: 0, tekrar: 0 };
  const q = [1, 3, 4, 5][kalite];
  if (q < 3) { d.tekrar = 0; d.aralik = 0; }
  else {
    d.aralik = d.tekrar === 0 ? 1 : d.tekrar === 1 ? (q === 5 ? 4 : 3) : Math.round(d.aralik * d.ef * (q === 5 ? 1.3 : 1));
    d.tekrar++;
    d.ef = Math.max(1.3, d.ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)));
  }
  d.sonraki = gunEkle(d.aralik);
  P.kartlar[id] = d;
  xpEkle(kalite ? 3 : 1);
}
function halka(yuzde, boyut = 54) {
  const r = 24, c = 2 * Math.PI * r, y = Math.max(0, Math.min(100, yuzde));
  return `<svg class="halka" viewBox="0 0 60 60" width="${boyut}" height="${boyut}" aria-label="%${y}">
    <circle class="iz" cx="30" cy="30" r="${r}"/><circle class="dolu" cx="30" cy="30" r="${r}" stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - y / 100)}"/>
    <text x="30" y="35" text-anchor="middle">${y}</text></svg>`;
}
function baslikYaz(t) { document.title = t ? `${t} · Strategum` : "Strategum"; }
function gorselHtml(yol, alt = "") { return `<img src="/${esc(yol)}" alt="${esc(alt)}" loading="lazy">`; }

/* ---------------- ışık kutusu ---------------- */
function isikKutusu(liste, i = 0, degisti = null) {   // liste: [{yol, baslik, alt}]
  const ik = document.getElementById("isik-kutusu");
  const ciz = () => {
    const o = liste[i];
    if (degisti) degisti(i);
    ik.innerHTML = `<div class="ik-ust"><b>${esc(o.baslik || "")}</b><span class="ara-bosluk"></span>
      ${liste.length > 20 ? `<label>Sayfaya git <input type="number" id="ik-git" min="1" max="${liste.length}" value="${i + 1}" style="width:72px"></label>` : ""}
      ${liste.length > 1 ? `<span>${i + 1} / ${liste.length}</span>
      <button class="dugme kucuk" data-y="-1" aria-label="Önceki">‹ Önceki</button><button class="dugme kucuk" data-y="1" aria-label="Sonraki">Sonraki ›</button>` : ""}
      <button class="dugme kucuk ${gorselKayitli(o.yol) ? "kayitli" : ""}" data-ik-kaydet title="Bu görseli alıntılarıma kaydet">${gorselKayitli(o.yol) ? "★ Kaydedildi" : "❝ Alıntılara kaydet"}</button>
      <button class="dugme kucuk" data-kapat aria-label="Kapat">Kapat ✕</button></div>
      <div class="ik-govde"><img src="/${esc(o.yol)}" alt="${esc(o.baslik || "")}"></div>
      ${o.alt ? `<div class="ik-alt">${o.alt}</div>` : ""}`;
    const img = $(".ik-govde img", ik);
    img.onclick = () => img.classList.toggle("tam");
    const kb = $("[data-ik-kaydet]", ik);
    if (kb) kb.onclick = (e) => { e.stopPropagation(); gorselKaydetToggle(o.yol, baglamBul({ baslik: o.baslik }), null); ciz(); };
    const git = $("#ik-git", ik);
    if (git) git.onchange = () => { const n = Math.max(1, Math.min(liste.length, +git.value || 1)); i = n - 1; ciz(); };
  };
  ik.onclick = (e) => {
    if (e.target.closest("[data-kapat]") || e.target === ik || e.target.classList.contains("ik-govde")) kapat();
    const y = e.target.closest("[data-y]");
    if (y) { i = (i + +y.dataset.y + liste.length) % liste.length; ciz(); }
  };
  const tus = (e) => {
    if (e.key === "Escape") kapat();
    if (e.key === "ArrowRight" && liste.length > 1) { i = (i + 1) % liste.length; ciz(); }
    if (e.key === "ArrowLeft" && liste.length > 1) { i = (i - 1 + liste.length) % liste.length; ciz(); }
  };
  function kapat() { ik.hidden = true; ik.innerHTML = ""; document.removeEventListener("keydown", tus); }
  document.addEventListener("keydown", tus);
  ik.hidden = false; ciz();
}

/* ---------------- kenar çubuğu ---------------- */
/* 6.7: Trader Math ağacı — kitap satırı (ilerleme halkası + ad + yüzde), açılınca numaralı modüller */
const KITAP_ACIK_LS = "strategum_kitap_acik";
const kitapAcikOku = () => { try { const v = JSON.parse(localStorage.getItem(KITAP_ACIK_LS) || "[]"); return Array.isArray(v) ? v : []; } catch (e) { return []; } };
const kitapAcikYaz = (v) => { try { localStorage.setItem(KITAP_ACIK_LS, JSON.stringify(v.slice(-6))); } catch (e) { /* yok say */ } };
function yanCiz() {
  const acik = kitapAcikOku();
  const nav = $("#kitap-nav");
  nav.innerHTML = kitapSirali().map(([kid, k]) => {
    const ac = acik.includes(kid), y = kitapYuzde(kid);
    const mods = ac ? `<ol class="kitap-mod">${kitapMod(kid).map((m, i) => { const my = modulYuzde(m); return `<li><a href="#/modul/${m.id}" data-r="modul/${m.id}"><span class="no${my >= 100 ? " tam" : ""}">${i + 1}</span><span class="ad" data-icerik>${esc(m.baslik)}</span><span class="yuzde">${my}%</span></a></li>`; }).join("")}</ol>` : "";
    return `<div class="tm-k${ac ? " acik" : ""}" data-kid="${kid}"><a href="#/kitap/${kid}" data-r="kitap/${kid}" style="--kitap:${k.renk}"><span class="halka" style="--p:${y}" aria-hidden="true"></span><span class="ad" data-icerik>${esc(kitapAd(kid))}</span><span class="yuzde">${y}%</span></a><button type="button" class="kitap-ac" aria-expanded="${ac}" aria-label="Modülleri göster" title="Modülleri göster"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>${mods}</div>`;
  }).join("");
  if (!nav.dataset.bagli) {
    nav.dataset.bagli = "1";
    nav.addEventListener("click", (e) => {
      const b = e.target.closest(".kitap-ac"); if (!b) return;
      e.preventDefault();
      const kid = b.parentElement.dataset.kid; let a = kitapAcikOku();
      a = a.includes(kid) ? a.filter((x) => x !== kid) : [...a, kid];
      kitapAcikYaz(a); yanCiz(); navAktif(decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0]);
    });
  }
  const v = vadeli().length;
  $("#vade-rozet").textContent = v ? v : "";
  $("#alinti-rozet").textContent = (P.alintilar || []).length || "";
  seviyeCiz();
}
function seviyeCiz() {
  const s = seviye();
  $("#seviye-kutu").innerHTML = `<div class="satir"><b>${s.ad}</b><span class="ara-bosluk"></span><span class="soluk kucuk">${P.xp} XP</span></div>
    <div class="xp-cubuk"><i style="width:${Math.round(s.oran * 100)}%"></i></div>
    <div class="soluk kucuk">${s.sonraki ? `${s.ust - P.xp} XP sonra ${s.sonraki}` : "En üst seviye"} · Seri: ${P.seri.uzunluk || 0} gün</div>`;
}
function navAktif(r) {
  const [ra, rb] = String(r || "").split("/");
  const kid = ra === "kitap" ? rb : ra === "modul" && MOD[rb] ? MOD[rb].kitap : null;
  if (kid && D.kitaplar[kid] && !kitapAcikOku().includes(kid)) { kitapAcikYaz([...kitapAcikOku(), kid]); yanCiz(); }
  document.querySelectorAll("#yan a[data-r]").forEach((a) => {
    const d = a.dataset.r;
    a.classList.toggle("aktif", d === r || (d && r.startsWith(d + "/")) || (d.startsWith("kitap/") && r.startsWith("modul/") && MOD[r.split("/")[1]]?.kitap === d.split("/")[1]));
  });
  // 6.7: açık kitap/modül kenar çubuğunda görünür kalsın (yalnız kenar çubuğu kayar, sayfa değil)
  const yan = document.getElementById("yan"), hedef = yan && (yan.querySelector(".kitap-mod a.aktif") || (kid && yan.querySelector(".tm-k > a.aktif")));
  if (hedef && getComputedStyle(yan).overflowY !== "visible") {
    const yr = yan.getBoundingClientRect(), hr = hedef.getBoundingClientRect();
    if (hr.top < yr.top + 60 || hr.bottom > yr.bottom - 70) yan.scrollTop += hr.top - yr.top - yr.height / 3;
  } else if (yan && !kid) {
    // 7.0: kitap dışı bir sayfaya geçince etkin menü öğesi görünür olsun (kenar çubuğu kitap ağacında takılı kalmasın)
    const ak = yan.querySelector("a.aktif[data-r]:not([data-r^='kitap/']):not([data-r^='modul/'])");
    if (ak) { const yr = yan.getBoundingClientRect(), hr = ak.getBoundingClientRect(); if (hr.top < yr.top || hr.bottom > yr.bottom) yan.scrollTop += hr.top - yr.top - 80; }
    else if (!r || !ra) yan.scrollTop = 0;
  }
}

/* ---------------- yönlendirme ---------------- */
let aktifTemizle = null;
function yonlendir() {
  if (aktifTemizle) { aktifTemizle(); aktifTemizle = null; }
  document.body.classList.remove("menu-acik");
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0];
  const [a, b, c] = h.split("/");
  navAktif(h);
  window.scrollTo(0, 0);
  if (!a) return sayfaBugun();
  if (a === "kitap" && D.kitaplar[b]) return sayfaKitap(b);
  if (a === "modul" && MOD[b]) return sayfaModul(MOD[b], c || "ogren");
  if (a === "oku" && D.kitaplar[b]?.okuyucu) return sayfaOku(b, c);
  if (a === "test") return sayfaTestMerkezi();
  if (a === "kartlar") return sayfaKartlar(b);
  if (a === "atlas") return sayfaAtlas();
  if (a === "okuma" && typeof sayfaOkuma === "function") return sayfaOkuma(b);
  if (a === "ara") return sayfaAra();
  if (a === "alintilar") return sayfaAlintilar(b);
  if (a === "istatistik") return sayfaIstatistik();
  if (a === "ayarlar") return sayfaAyarlar();
  sayfaBugun();
}

/* ---------------- BUGÜN ---------------- */
function gununGorevi() {
  const v = vadeli().length;
  if (v >= 10) return { baslik: `${v} kartın tekrar zamanı geldi`, metin: "Aralıklı tekrar unutmayı durdurur. Önce bunları bitir, sonra yeni konuya geç.", link: "#/kartlar", dugme: "Kartları tekrarla" };
  // en zayıf açık modül
  let enZayif = null;
  for (const m of D.moduller) {
    const p = mp(m.id);
    if (!modulAcik(m)) continue;
    if (p.test_sayi && p.test < P.ayarlar.baraj && (!enZayif || p.test < mp(enZayif.id).test)) enZayif = m;
  }
  if (enZayif) return { baslik: `“${enZayif.baslik}” testini geç`, metin: `Son en iyi skorun %${mp(enZayif.id).test}. Baraj %${P.ayarlar.baraj}. Dersleri hızlıca gözden geçirip testi yeniden çöz.`, link: `#/modul/${enZayif.id}/test`, dugme: "Teste git" };
  const hata = Object.values(P.sorular).filter((s) => s.hata).length;
  if (hata >= 8) return { baslik: `${hata} soruyu yanlış yaptın, onları temizle`, metin: "Hatalarım modunda yalnızca yanlış yaptığın sorular gelir; iki kez üst üste doğru yapınca listeden düşer.", link: "#/test?mod=hata", dugme: "Hatalarımı çöz" };
  for (const [kid] of kitapSirali()) {
    for (const m of kitapMod(kid)) {
      if (modulAcik(m) && modulYuzde(m) < 100) return { baslik: `Sıradaki: ${m.baslik}`, metin: `${D.kitaplar[kid].ad} · ${m.alt || m.bolum}`, link: `#/modul/${m.id}/ogren`, dugme: "Modülü aç" };
    }
  }
  return { baslik: "Her şeyi bitirdin", metin: "Ustalık sınavlarına gir ya da karma testlerle formunu koru.", link: "#/test", dugme: "Test merkezi" };
}
function sayfaBugun() {
  const g = gununGorevi();
  const hedef = P.ayarlar.gunluk_hedef;
  const bugunXp = P.gunler[bugun()] || 0;
  const toplamSoru = Object.values(P.sorular).reduce((a, s) => a + s.d + s.y, 0);
  const dogru = Object.values(P.sorular).reduce((a, s) => a + s.d, 0);
  baslikYaz("");
  const son = P.son && MOD[P.son.mid] && modulAcik(MOD[P.son.mid]) ? MOD[P.son.mid] : null;
  const sonKitap = son ? D.kitaplar[son.kitap] : null;
  ana().innerHTML = `
  <div class="ust"><div><h1>Bugün ne çalışıyoruz?</h1>
    <p class="soluk">${Object.keys(D.kitaplar).length} kitap, ${D.moduller.length} modül. Önce oku, sonra test et, sonra kartlarla kalıcı hale getir.</p></div></div>
  ${son ? `<a class="kart tik devam" href="#/modul/${son.id}/${P.son.sekme || "ogren"}" style="--kitap:${sonKitap.renk}">
      ${halka(modulYuzde(son))}
      <span><span class="soluk kucuk">Kaldığın yerden devam et · ${esc(sonKitap.ad)}</span><br><b style="font-size:1.08rem">${esc(son.baslik)}</b></span>
      <span class="dugme ana">Devam et</span></a>` : ""}
  <div class="selam">
    <div class="kart gorev"><span class="soluk kucuk">Günün görevi</span><h2>${esc(g.baslik)}</h2><p style="margin:0 0 16px">${esc(g.metin)}</p>
      <a class="dugme ana" href="${g.link}">${g.dugme}</a></div>
    <div class="kart"><div class="satir"><b>Günlük hedef</b><span class="ara-bosluk"></span><span class="soluk">${bugunXp} / ${hedef} XP</span></div>
      <div class="ilerleme" style="margin:10px 0 18px;--kitap:var(--sinyal)"><i style="width:${Math.min(100, bugunXp / hedef * 100)}%"></i></div>
      <div class="istat-satir" style="grid-template-columns:repeat(2,1fr)">
        <div class="istat"><b>${P.seri.uzunluk || 0}</b><span>günlük seri</span></div>
        <div class="istat"><b>${vadeli().length}</b><span>vadesi gelen kart</span></div>
        <div class="istat"><b>${toplamSoru ? Math.round(dogru / toplamSoru * 100) : 0}%</b><span>genel isabet</span></div>
        <div class="istat"><b>${toplamSoru}</b><span>çözülen soru</span></div>
      </div></div>
  </div>
  ${(() => { const l = alintilar().filter((a) => a.metin); if (!l.length) return ""; const a = l[Math.floor(Math.random() * l.length)]; const k = kaynakEtiket(a.kaynak);
    return `<a class="kart gunun-alintisi" href="#/alintilar"><span class="soluk kucuk">Alıntılarından · ${l.length} kayıt</span><blockquote>${esc(a.metin.length > 320 ? a.metin.slice(0, 320) + "…" : a.metin)}</blockquote><span class="soluk kucuk">— ${esc(k.yazi)}</span></a>`; })()}
  <div class="bolum-blok"><h2>Kitaplar</h2></div>
  <div class="izgara otomatik">${kitapSirali().map(([kid, k]) => {
    const l = kitapMod(kid);
    const gs = l.reduce((a, m) => a + m.gorsel_sorular.length, 0);
    const sq = l.reduce((a, m) => a + m.sorular.length + m.senaryolar.length, 0);
    return `<a class="kart tik kitap-kart" href="#/kitap/${kid}" style="--kitap:${k.renk}">
      <div class="ust-satir"><span class="simge">${k.simge || "📘"}</span>${halka(kitapYuzde(kid), 48)}</div>
      <h3>${esc(k.ad)}</h3><p>${esc(k.yazar)}</p>
      <span class="ara-bosluk"></span>
      <p class="kucuk">${l.length} modül · ${sq} soru${gs ? ` · ${gs} görsel soru` : ""}</p></a>`;
  }).join("")}</div>
  <div class="bolum-blok"><h2>Hızlı başla</h2></div>
  <div class="izgara uc">
    <a class="kart tik mod-kart" href="#/test?mod=hizli"><h3>10 soruluk hızlı test</h3><p>Açık modüllerden karışık on soru.</p></a>
    <a class="kart tik mod-kart" href="#/test?mod=gorsel"><h3>Görsel test</h3><p>Fotoğrafı gör, hareketin anlamını seç.</p></a>
    <a class="kart tik mod-kart" href="#/test?mod=dy"><h3>Doğru mu, yanlış mı?</h3><p>Kartlardan hızlı doğru/yanlış turu.</p></a>
  </div>`;
}

/* ---------------- KİTAP ---------------- */
function sayfaKitap(kid) {
  const k = D.kitaplar[kid];
  baslikYaz(k.ad);
  const l = kitapMod(kid);
  const bolumler = [];
  for (const m of l) { let b = bolumler.find((x) => x.ad === m.bolum); if (!b) bolumler.push(b = { ad: m.bolum, m: [] }); b.m.push(m); }
  let no = 0;
  ana().innerHTML = `<div style="--kitap:${k.renk}">
  <div class="ust"><div><span class="soluk">${esc(k.yazar)}</span><h1>${k.simge || ""} ${esc(k.ad)}</h1><p class="soluk">${esc(k.aciklama)}</p></div>
    <div class="satir">${k.okuyucu ? `<a class="dugme" href="#/oku/${kid}">📖 Kitabı oku</a>` : ""}${k.sayfalar?.length ? `<button class="dugme" id="kitap-oku">📄 Kitabın sayfaları</button>` : ""}<a class="dugme" href="#/kartlar/${kid}">Bu kitabın kartları</a><button class="dugme ana" id="ustalik">Ustalık sınavı</button></div></div>
  <div class="ilerleme" style="margin-bottom:8px"><i style="width:${kitapYuzde(kid)}%"></i></div>
  <p class="soluk kucuk">${P.ayarlar.sirali ? `Sıralı mod açık: bir modülün testinde %${P.ayarlar.baraj} yapınca sonraki açılır. Kilitli bir modüle dokunup testi atlayabilirsin.` : "Tüm modüller açık; testler isteğe bağlı. İstediğin modüle geç, testi istediğin zaman çöz."}</p>
  ${bolumler.map((b) => `<div class="bolum-blok"><h2>${esc(b.ad)}</h2><span class="soluk kucuk">${b.m.length} modül</span></div>
    <div class="modul-liste">${b.m.map((m) => {
      no++;
      const p = mp(m.id); const acik = modulAcik(m); const y = modulYuzde(m);
      return `<a class="modul-satir ${acik ? "" : "kilitli"} ${p.test >= P.ayarlar.baraj ? "bitti" : ""}" href="${acik ? `#/modul/${m.id}/ogren` : "javascript:void 0"}" ${acik ? "" : `data-kilit="1" data-mid="${m.id}"`}>
        <span class="modul-no">${acik ? no : "🔒"}</span>
        <span><b>${esc(m.baslik)}</b><br><span class="alt">${esc(m.alt || "")}</span></span>
        <span class="etiketler">
          <span class="etiket">${m.dersler.length} ders</span>
          ${m.gorsel_sorular.length ? `<span class="etiket">${m.gorsel_sorular.length} görsel</span>` : ""}
          ${p.test_sayi ? `<span class="etiket ${p.test >= P.ayarlar.baraj ? "iyi" : "kotu"}">test %${p.test}</span>` : ""}
          <span class="etiket">%${y}</span>
        </span></a>`;
    }).join("")}</div>`).join("")}
  </div>`;
  if ($("#kitap-oku")) $("#kitap-oku").onclick = () => {
    const yer = +(localStorage.getItem("sayfa_" + kid) || 0);
    isikKutusu(k.sayfalar.map((y, i) => ({ yol: y, baslik: `${k.ad} — sayfa ${i + 1}`, i })), Math.min(yer, k.sayfalar.length - 1),
      (i) => { try { localStorage.setItem("sayfa_" + kid, i); } catch (e) { /* yok say */ } });
  };
  ana().querySelectorAll("[data-kilit]").forEach((a) => a.onclick = (e) => { e.preventDefault(); kilitPaneli(a); });
  $("#ustalik").onclick = () => {
    const havuz = soruHavuzu({ kitaplar: [kid], turler: ["soru", "senaryo", "gorsel"], sadeceAcik: false });
    oturumBaslat({ baslik: `${k.ad} — Ustalık sınavı`, ogeler: karistir(havuz).slice(0, 30), mod: "sinav", toplamSure: 25 * 60, gecme: 80, ustalik: kid });
  };
}



/* ---------------- ALINTILAR ---------------- */
function alintilar() { return (P.alintilar ||= []); }
function gorselKayitli(yol) { return alintilar().some((a) => a.gorseller?.includes(yol) && !a.metin); }
function kitapYoldan(yol) { const m = /^(?:gorseller|sayfalar)\/([^/]+)\//.exec(yol || ""); return m ? m[1] : null; }
function baglamBul(ek = {}) {
  // bulunulan sayfaya göre kaynak bilgisi
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0];
  const [a, b, c] = h.split("/");
  if (a === "modul" && MOD[b]) return { kitap: MOD[b].kitap, tip: "ders", mid: b, sekme: c || "ogren", ...ek };
  if (a === "oku") { const art = $(".okuyucu-metin"); return { kitap: b, tip: "oku", pid: art?.dataset.pid || c, baslik: art?.dataset.baslik, ...ek }; }
  if (a === "kitap") return { kitap: b, tip: "kitap", ...ek };
  return { tip: a || "genel", ...ek };
}
function alintiEkle(o) {
  const l = alintilar();
  if (o.metin && l.some((x) => x.metin === o.metin && x.kaynak?.mid === o.kaynak?.mid && x.kaynak?.pid === o.kaynak?.pid)) { bildir("Bu alıntı zaten kayıtlı"); return false; }
  l.unshift({ id: "a" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), t: Date.now(), not: "", ...o });
  kaydet(true); yanCiz(); return true;
}
function gorselKaydetToggle(yol, kaynak, btn) {
  const l = alintilar();
  const i = l.findIndex((a) => !a.metin && a.gorseller?.includes(yol));
  if (i >= 0) { l.splice(i, 1); kaydet(true); yanCiz(); bildir("Görsel alıntılardan çıkarıldı"); btn?.classList.remove("kayitli"); return; }
  alintiEkle({ metin: "", gorseller: [yol], kaynak: { ...kaynak, kitap: kaynak.kitap || kitapYoldan(yol) } });
  btn?.classList.add("kayitli");
  bildir("Görsel alıntılarına kaydedildi ❝");
}
function kaynakEtiket(k) {
  const kb = D.kitaplar[k?.kitap];
  const kitapAd = kb ? kb.ad : "";
  if (k?.tip === "ders" && MOD[k.mid]) {
    const m = MOD[k.mid]; const d = Number.isInteger(k.i) ? m.dersler[k.i] : null;
    return { yazi: [kitapAd, m.baslik, d?.baslik].filter(Boolean).join(" · "), link: `#/modul/${k.mid}/${k.sekme || "ogren"}`, i: k.i };
  }
  if (k?.tip === "oku") return { yazi: [kitapAd, "Orijinal metin", k.baslik].filter(Boolean).join(" · "), link: `#/oku/${k.kitap}/${k.pid}` };
  if (kb) return { yazi: kitapAd + (k.baslik ? " · " + k.baslik : ""), link: `#/kitap/${k.kitap}` };
  return { yazi: k?.baslik || "", link: null };
}
// metin seçince çıkan balon
function seciliBaglam() {
  const sel = window.getSelection();
  if (!sel || sel.isCollapsed || !sel.rangeCount) return null;
  const metin = sel.toString().replace(/\s+\n/g, "\n").replace(/[ \t]+/g, " ").trim();
  if (metin.length < 3) return null;
  const r = sel.getRangeAt(0);
  const kok = r.commonAncestorContainer.nodeType === 1 ? r.commonAncestorContainer : r.commonAncestorContainer.parentElement;
  if (kok && kok.closest("#ai-akis") && !kok.closest("input, textarea, button")) return { metin: metin.slice(0, 4000), kaynak: null, gorseller: [], rect: r.getBoundingClientRect(), ai: true };   // 6.9: AI'ın kendi yanıtı da sorulabilir
  if (!kok || !kok.closest("#ana") || kok.closest("input, textarea, button, .secenekler, .alinti-kart")) return null;
  const ek = {};
  const ders = kok.closest(".ders[data-i]");
  if (ders) ek.i = +ders.dataset.i;
  const kaynak = baglamBul(ek);
  // eşlik edebilecek görseller
  let gorseller = [];
  if (ders && MOD[kaynak.mid]) gorseller = MOD[kaynak.mid].dersler[ek.i]?.gorseller || [];
  else if (kok.closest(".okuyucu-metin")) {
    const art = kok.closest(".okuyucu-metin"); const imgs = [...art.querySelectorAll("img.og")];
    // seçime en yakın önceki görsel, yoksa sonraki
    let once = null, sonra = null;
    for (const im of imgs) { const pos = r.startContainer.compareDocumentPosition ? im.compareDocumentPosition(r.startContainer) : 0; if (pos & Node.DOCUMENT_POSITION_FOLLOWING) once = im; else if (!sonra) sonra = im; }
    const sec = once || sonra; if (sec) gorseller = [`gorseller/${art.dataset.kod}/${sec.dataset.g}.jpg`];
  } else {
    const fig = kok.closest(".kart, section, .ders")?.querySelector("img[src^='/gorseller/'], img[src^='/sayfalar/']");
    if (fig) gorseller = [fig.getAttribute("src").replace(/^\//, "")];
  }
  return { metin: metin.slice(0, 4000), kaynak, gorseller, rect: r.getBoundingClientRect() };
}
function balonKur() {
  const balon = document.getElementById("alinti-balon");
  let son = null;
  const dokunmatik = window.matchMedia && matchMedia("(pointer: coarse)").matches;
  let kilit = 0;   // balona dokunulurken seçimin kaybolması balonu kapatmasın
  const gizle = () => { if (Date.now() < kilit) return; balon.hidden = true; son = null; balon.dataset.mod = ""; };
  const goster = () => {
    const b = seciliBaglam();
    if (!b) { if (balon.dataset.mod !== "menu") gizle(); return; }
    son = b; balon.dataset.mod = "";
    balon.innerHTML = `<button data-ab="metin">❝ Alıntı kaydet</button>${b.gorseller.length ? `<button data-ab="ikisi" title="Metni ve yanındaki görseli birlikte kaydet">❝ + görselle kaydet</button>` : ""}${window.asistanAc ? `<button data-ab="sor" title="Seçtiğin metni yapay zekâ asistanına sor">✦ Sor</button><button data-ab="ai:acikla" title="Bunu açıkla">Açıkla</button><button data-ab="ai:ornek" title="Bir örnek ver">Örnek</button><button data-ab="ai:nasil" title="Bunu nasıl kullanırım?">Nasıl kullanırım?</button><button data-ab="ai:cevir" title="Türkçe ↔ İngilizce çevir">Çevir</button>` : ""}`;
    if (b.ai) balon.innerHTML = `<button data-ab="sor">✦ Bunu sor</button><button data-ab="ai:acikla">Açıkla</button><button data-ab="ai:ornek">Örnek</button><button data-ab="ai:ozet">Kısalt</button><button data-ab="ai:cevir">Çevir</button>`;
    balon.hidden = false;
    const w = balon.offsetWidth, hh = balon.offsetHeight;
    let x = b.rect.left + b.rect.width / 2 - w / 2, y = dokunmatik ? b.rect.bottom + 26 : b.rect.top - hh - 10;
    if (y < 8) y = b.rect.bottom + 10;
    if (y + hh > window.innerHeight - 8) y = Math.max(8, b.rect.top - hh - 56);
    y = Math.min(Math.max(8, y), window.innerHeight - hh - 8);
    balon.style.left = Math.max(8, Math.min(window.innerWidth - w - 8, x)) + "px";
    balon.style.top = y + "px";
  };
  const icinde = (e) => e.target instanceof Element && e.target.closest("#alinti-balon");
  document.addEventListener("mouseup", (e) => { if (icinde(e)) return; setTimeout(goster, 10); });
  document.addEventListener("keyup", (e) => { if (e.key.startsWith("Shift") || e.key.startsWith("Arrow")) setTimeout(goster, 10); });
  document.addEventListener("mousedown", (e) => { if (!icinde(e)) gizle(); });
  // dokunmatik ekranlar: uzun basarak yapılan seçim mouseup üretmez → selectionchange ile yakala
  let secZaman;
  document.addEventListener("selectionchange", () => { clearTimeout(secZaman); secZaman = setTimeout(goster, dokunmatik ? 450 : 250); });
  balon.addEventListener("pointerdown", () => { kilit = Date.now() + 900; });
  balon.addEventListener("touchstart", () => { kilit = Date.now() + 900; }, { passive: true });
  let rafId = 0;
  window.addEventListener("scroll", () => { if (balon.hidden) return; cancelAnimationFrame(rafId); rafId = requestAnimationFrame(goster); }, { passive: true });
  window.addEventListener("hashchange", gizle);
  balon.addEventListener("mousedown", (e) => e.preventDefault()); // seçim kaybolmasın
  // vurguya tıklayınca küçük menü
  document.addEventListener("click", (e) => {
    const mk = e.target instanceof Element && e.target.closest("mark.vurgu");
    if (!mk || !window.getSelection().isCollapsed) return;
    const a = alintilar().find((x) => x.id === mk.dataset.aid); if (!a) return;
    balon.dataset.mod = "menu"; balon.dataset.aid = a.id; son = null;
    balon.innerHTML = `${a.not ? `<span class="balon-not">✎ ${esc(a.not.slice(0, 120))}</span>` : ""}<button data-ab="git">❝ Alıntılarımda gör</button><button data-ab="kaldir">Vurguyu kaldır</button>`;
    balon.hidden = false;
    const r = mk.getBoundingClientRect(), w = balon.offsetWidth, hh = balon.offsetHeight;
    let y = r.top - hh - 8; if (y < 8) y = r.bottom + 8;
    balon.style.left = Math.max(8, Math.min(window.innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + "px";
    balon.style.top = y + "px";
  });
  balon.onclick = (e) => {
    const t = e.target.closest("[data-ab]"); if (!t) return;
    kilit = 0;
    if (t.dataset.ab === "git") { gizle(); location.hash = "#/alintilar"; return; }
    if (t.dataset.ab === "kaldir") {
      const l = alintilar(); const j = l.findIndex((x) => x.id === balon.dataset.aid);
      if (j >= 0 && confirm("Bu vurgu ve alıntı silinsin mi?")) { const id = l[j].id; l.splice(j, 1); kaydet(true); yanCiz(); vurguSok(id); bildir("Vurgu kaldırıldı"); }
      gizle(); return;
    }
    if (!son) return;
    if (t.dataset.ab === "sor") { const m = son.metin.length > 1500 ? son.metin.slice(0, 1500) + "…" : son.metin; window.getSelection()?.removeAllRanges(); gizle(); asistanAc(`„${m}"\n\n${son.ai ? "Bu yanıtın şu kısmını sormak istiyorum: " : "Bu kısmı açıklar mısın? "}`); return; }
    if (t.dataset.ab.startsWith("ai:")) {   // 6.9: seçim menüsünden tek dokunuşla AI eylemleri (Shredder)
      const m = son.metin.length > 2500 ? son.metin.slice(0, 2500) + "…" : son.metin; window.getSelection()?.removeAllRanges(); gizle();
      const dilEn = window.DIL && DIL.get().ai === "en";
      const istem = { acikla: dilEn ? "Explain this clearly and simply; say which book or lesson it relates to." : "Bunu sade ve net açıkla; hangi kitap ya da dersle ilgili olduğunu söyle.",
        ornek: dilEn ? "Give one concrete, everyday example of this." : "Bunun için günlük hayattan tek bir somut örnek ver.",
        nasil: dilEn ? "How do I use this in real life? 3–5 practical steps." : "Bunu gerçek hayatta nasıl kullanırım? 3–5 pratik adım.",
        ozet: dilEn ? "Shorten this to 2–3 sentences without losing the point." : "Bunu anlamını kaybetmeden 2–3 cümleye indir.",
        cevir: "Bunu Türkçeye çevir; zaten Türkçeyse İngilizceye çevir. Yalnızca çeviriyi yaz. / Translate into Turkish; if already Turkish, into English. Only the translation." }[t.dataset.ab.slice(3)];
      window.asistanGonder?.(`„${m}"\n\n${istem}`); return;
    }
    const ok = alintiEkle({ metin: son.metin, gorseller: t.dataset.ab === "ikisi" ? son.gorseller.slice(0, 2) : [], kaynak: son.kaynak });
    if (ok) bildir(t.dataset.ab === "ikisi" ? "Alıntı görseliyle kaydedildi ❝" : "Alıntı kaydedildi ❝");
    window.getSelection()?.removeAllRanges(); gizle();
    if (ok) vurgulariUygula();
  };
}
function alintiKartHtml(a) {
  const k = kaynakEtiket(a.kaynak);
  const kb = D.kitaplar[a.kaynak?.kitap];
  const tarih = new Date(a.t).toLocaleDateString("tr-TR", { day: "numeric", month: "long", year: "numeric" });
  return `<article class="alinti-kart ${a.metin ? "" : "sadece-gorsel"}" data-id="${a.id}" style="--kitap:${kb?.renk || "var(--sinyal)"}">
    ${a.gorseller?.length ? `<div class="alinti-gorseller">${a.gorseller.map((y, j) => `<img src="/${esc(y)}" alt="" loading="lazy" data-ag="${j}">`).join("")}</div>` : ""}
    ${a.metin ? `<blockquote>${esc(a.metin).replace(/\n/g, "<br>")}</blockquote>` : ""}
    <div class="alinti-kaynak">${k.link ? `<a href="${k.link}" ${Number.isInteger(k.i) ? `data-ders-git="${k.i}"` : ""}>${esc(k.yazi)}</a>` : esc(k.yazi)}<span class="soluk"> · ${tarih}</span></div>
    <textarea class="alinti-not" placeholder="Not ekle… (neden önemli, nerede kullanacaksın)" rows="1">${esc(a.not || "")}</textarea>
    <div class="alinti-araclar">
      ${a.metin ? `<button class="dugme kucuk" data-kopya>Kopyala</button>` : ""}
      <button class="dugme kucuk" data-yildiz title="Favori">${a.fav ? "★" : "☆"}</button>
      <span class="ara-bosluk"></span>
      <button class="dugme kucuk tehlike" data-sil>Sil</button>
    </div>
  </article>`;
}
function sayfaAlintilar(filtreKitap) {
  baslikYaz("Alıntılarım");
  const l = alintilar();
  const durum = sayfaAlintilar.d ||= { kitap: "", tur: "", ara: "", fav: false };
  if (filtreKitap && D.kitaplar[filtreKitap]) durum.kitap = filtreKitap;
  const kitaplar = [...new Set(l.map((a) => a.kaynak?.kitap).filter((k) => D.kitaplar[k]))];
  ana().innerHTML = `<div class="ust"><div><h1>Alıntılarım</h1><p class="soluk">Beğendiğin bölümleri seç: metni fareyle işaretleyince çıkan <b>❝ Alıntı kaydet</b> düğmesine bas. Görselleri üzerindeki ❝ işaretiyle ya da büyütünce <b>Alıntılara kaydet</b> ile saklarsın.</p></div>
    <div class="satir"><button class="dugme kucuk" id="alinti-kopya-hepsi" ${l.length ? "" : "disabled"}>Tümünü kopyala</button><button class="dugme kucuk" id="alinti-yazdir" ${l.length ? "" : "disabled"}>Yazdır / PDF</button></div></div>
    ${l.length ? `<div class="alinti-filtre">
      <input type="search" id="alinti-ara" placeholder="Alıntılarda ara…" value="${esc(durum.ara)}">
      <div class="secim-grup" id="alinti-tur">${[["", "Hepsi"], ["metin", "Metin"], ["gorsel", "Görsel"], ["fav", "★ Favoriler"]].map(([v, ad]) => `<button data-v="${v}" class="${(v === "fav" ? durum.fav : durum.tur === v && !durum.fav) ? "aktif" : ""}">${ad}</button>`).join("")}</div>
      <div class="secim-grup" id="alinti-kitap"><button data-v="" class="${durum.kitap ? "" : "aktif"}">Tüm kitaplar</button>${kitaplar.map((k) => `<button data-v="${k}" class="${durum.kitap === k ? "aktif" : ""}"><span class="nokta" style="background:${D.kitaplar[k].renk}"></span>${esc(D.kitaplar[k].ad)}</button>`).join("")}</div>
    </div>
    <div id="alinti-liste" class="alinti-izgara"></div>` : `<div class="bos alinti-bos"><div class="alinti-ornek">❝</div><h2>Henüz alıntın yok</h2><p class="soluk">Bir dersi ya da kitabın orijinal metnini açıp beğendiğin cümleleri fareyle seç. Seçimin üstünde çıkan düğmeyle kaydet; istersen yanındaki görselle birlikte.</p></div>`}`;
  if (!l.length) return;
  const ciz = () => {
    const q = durum.ara.toLowerCase();
    const liste = l.filter((a) => (!durum.kitap || a.kaynak?.kitap === durum.kitap)
      && (!durum.fav || a.fav)
      && (!durum.tur || (durum.tur === "metin" ? a.metin : !a.metin))
      && (!q || (a.metin + " " + (a.not || "") + " " + kaynakEtiket(a.kaynak).yazi).toLowerCase().includes(q)));
    $("#alinti-liste").innerHTML = liste.length ? liste.map(alintiKartHtml).join("") : `<p class="soluk">Bu filtreye uyan alıntı yok.</p>`;
    $("#alinti-liste").querySelectorAll(".alinti-not").forEach(boyutla);
  };
  const boyutla = (t) => { t.style.height = "auto"; t.style.height = t.scrollHeight + "px"; };
  ciz();
  $("#alinti-ara").oninput = (e) => { durum.ara = e.target.value; ciz(); };
  $("#alinti-tur").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.v === "fav") { durum.fav = !durum.fav; durum.tur = ""; } else { durum.tur = b.dataset.v; durum.fav = false; } sayfaAlintilar(); };
  $("#alinti-kitap").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; durum.kitap = b.dataset.v; sayfaAlintilar(); };
  const liste = $("#alinti-liste");
  const bul = (el) => l.find((a) => a.id === el.closest(".alinti-kart")?.dataset.id);
  liste.addEventListener("input", (e) => { if (e.target.classList.contains("alinti-not")) { boyutla(e.target); const a = bul(e.target); if (a) { a.not = e.target.value; kaydet(); } } });
  liste.addEventListener("click", async (e) => {
    const a = bul(e.target); if (!a) return;
    if (e.target.closest("[data-sil]")) {
      if (!confirm("Bu alıntı silinsin mi?")) return;
      l.splice(l.indexOf(a), 1); kaydet(true); yanCiz(); sayfaAlintilar(); bildir("Alıntı silindi"); return;
    }
    if (e.target.closest("[data-yildiz]")) { a.fav = !a.fav; kaydet(); ciz(); return; }
    if (e.target.closest("[data-kopya]")) { await kopyala(alintiDuz(a)); return; }
    const im = e.target.closest("[data-ag]");
    if (im) isikKutusu(a.gorseller.map((y) => ({ yol: y, baslik: kaynakEtiket(a.kaynak).yazi, alt: a.metin ? esc(a.metin) : "" })), +im.dataset.ag);
    const dg = e.target.closest("[data-ders-git]"); if (dg) bekleyenDers = +dg.dataset.dersGit;
    if (e.target.closest(".alinti-kaynak a") && a.metin) bekleyenVurgu = a.id;
  });
  $("#alinti-kopya-hepsi").onclick = () => kopyala(l.filter((a) => a.metin).map(alintiDuz).join("\n\n———\n\n"));
  $("#alinti-yazdir").onclick = () => { document.body.classList.add("alinti-baski"); window.print(); setTimeout(() => document.body.classList.remove("alinti-baski"), 500); };
}
function alintiDuz(a) { const k = kaynakEtiket(a.kaynak); return `“${a.metin}”\n— ${k.yazi}${a.not ? `\nNot: ${a.not}` : ""}`; }
async function kopyala(t) {
  try { await navigator.clipboard.writeText(t); bildir("Panoya kopyalandı"); }
  catch (e) { const ta = document.createElement("textarea"); ta.value = t; document.body.append(ta); ta.select(); document.execCommand("copy"); ta.remove(); bildir("Panoya kopyalandı"); }
}


/* ---------------- VURGULAR (kayıtlı alıntılar metnin üstünde) ---------------- */
let bekleyenVurgu = null;
function vurgula(kap, metin, aid, notlu) {
  const hedef = (metin || "").replace(/\s+/g, "");
  if (!kap || hedef.length < 3) return false;
  const yurut = document.createTreeWalker(kap, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => n.parentElement && n.parentElement.closest("nav, button, .kaynak-sayfa, small, script, style, textarea") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
  });
  const harita = []; let duz = "";
  while (yurut.nextNode()) {
    const n = yurut.currentNode, v = n.nodeValue;
    for (let o = 0; o < v.length; o++) if (!/\s/.test(v[o])) { harita.push([n, o]); duz += v[o]; }
  }
  const yer = duz.indexOf(hedef);
  if (yer < 0) return false;
  // düğüm düğüm aralıklar
  const parcalar = [];
  for (let k = yer; k < yer + hedef.length; k++) {
    const [n, o] = harita[k]; const son = parcalar[parcalar.length - 1];
    if (son && son.n === n) son.e = o; else parcalar.push({ n, s: o, e: o });
  }
  parcalar.forEach((pc, j) => {
    const r = document.createRange(); r.setStart(pc.n, pc.s); r.setEnd(pc.n, pc.e + 1);
    const mk = document.createElement("mark"); mk.className = "vurgu" + (notlu && j === parcalar.length - 1 ? " notlu" : ""); mk.dataset.aid = aid;
    mk.title = "Alıntılarında kayıtlı — seçenekler için tıkla";
    try { r.surroundContents(mk); } catch (e) { /* atla */ }
  });
  return true;
}
function vurguSok(aid) {
  document.querySelectorAll(`mark.vurgu[data-aid="${aid}"]`).forEach((mk) => { const p = mk.parentNode; while (mk.firstChild) p.insertBefore(mk.firstChild, mk); mk.remove(); p.normalize(); });
}
function vurgulariUygula() {
  if (!P || !D) return;
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0];
  const [a, b, c] = h.split("/");
  const l = alintilar().filter((x) => x.metin);
  let isler = [];
  if (a === "modul" && MOD[b]) {
    const sekme = c || "ogren", kap = $("#sekme-govde");
    isler = l.filter((x) => x.kaynak?.mid === b && (x.kaynak.sekme || "ogren") === sekme)
      .map((x) => ({ x, kaplar: [Number.isInteger(x.kaynak.i) ? document.getElementById("ders-" + x.kaynak.i) : null, kap] }));
  } else if (a === "oku") {
    const art = $(".okuyucu-metin");
    if (art) isler = l.filter((x) => x.kaynak?.tip === "oku" && x.kaynak.kitap === art.dataset.kod && x.kaynak.pid === art.dataset.pid).map((x) => ({ x, kaplar: [art] }));
  }
  for (const { x, kaplar } of isler) {
    if (document.querySelector(`mark.vurgu[data-aid="${x.id}"]`)) continue;
    for (const k of kaplar) if (k && vurgula(k, x.metin, x.id, !!x.not)) break;
  }
  if (bekleyenVurgu) {
    const id = bekleyenVurgu; bekleyenVurgu = null;
    setTimeout(() => { const mk = document.querySelector(`mark.vurgu[data-aid="${id}"]`); if (mk) { mk.scrollIntoView({ block: "center" }); mk.classList.add("parla"); setTimeout(() => mk.classList.remove("parla"), 2200); } }, 150);
  }
}

/* ---------------- KİTAP OKUYUCU ---------------- */
const KITAP_ONBELLEK = {};
let bekleyenDers = null;
function kitapYukle(kod) { return (KITAP_ONBELLEK[kod] ||= fetch(`/kitap/${kod}.json`).then((r) => r.json())); }
function duzMetin(h) { return h.replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/\s+/g, " "); }
async function sayfaOku(kod, pid) {
  const k = D.kitaplar[kod];
  baslikYaz(`${k.ad} — Kitabı oku`);
  ana().innerHTML = `<div class="yukleniyor"><img src="/web/simge.png" alt=""><span>Kitap açılıyor…</span></div>`;
  let B;
  try { B = await kitapYukle(kod); } catch (e) { ana().innerHTML = `<div class="bos"><h2>Kitap açılamadı</h2></div>`; return; }
  if (location.hash.split("/")[2] !== kod) return; // bu arada başka sayfaya geçildi
  P.okuma ||= {};
  const toc = B.toc;
  let i = toc.findIndex((t) => t.id === pid);
  if (i < 0) i = Math.max(0, toc.findIndex((t) => t.id === P.okuma[kod]));
  const cur = toc[i];
  P.okuma[kod] = cur.id; kaydet();
  const q = new URLSearchParams(location.hash.split("?")[1] || "").get("q") || "";
  const boyut = P.ayarlar.okuma_boyut || 1.08;
  const html = (B.parcalar[cur.id] || "").replace(/<img data-g="(\w+)">/g, (_, g) => `<img class="og" src="/gorseller/${kod}/${g}.jpg" data-g="${g}" loading="lazy" alt="">`);
  // bu bölümü kaynak gösteren dersler
  const ilgili = [];
  for (const m of kitapMod(kod)) m.dersler.forEach((d, j) => { if (d.kaynak?.includes(cur.id)) ilgili.push({ m, d, j }); });
  const yuzde = Math.round(100 * (i + 1) / toc.length);
  ana().innerHTML = `<div class="okuyucu" style="--kitap:${k.renk}">
    <div class="ust"><div><a class="soluk kucuk" href="#/kitap/${kod}">${esc(k.ad)} · ${esc(k.yazar)}</a>
      <h1>${esc(cur.baslik)}</h1><p class="soluk kucuk">Orijinal metin · bölüm ${i + 1} / ${toc.length} · %${yuzde}</p></div>
      <div class="satir"><button class="dugme kucuk" id="yazi-k" aria-label="Yazıyı küçült">A−</button><button class="dugme kucuk" id="yazi-b" aria-label="Yazıyı büyüt">A+</button>
        <button class="dugme kucuk" id="toc-ac">İçindekiler</button></div></div>
    <div class="ilerleme" style="margin-bottom:18px"><i style="width:${yuzde}%"></i></div>
    <div class="okuyucu-yerlesim">
      <aside class="okuyucu-toc" id="okuyucu-toc">
        <input type="search" id="kitap-ara" placeholder="Kitapta ara (İngilizce)…" value="${esc(q)}">
        <div id="ara-sonuc"></div>
        <nav id="toc-liste">${toc.map((t, j) => `<a href="#/oku/${kod}/${t.id}" class="${j === i ? "aktif" : ""}" ${j === i ? 'id="toc-aktif"' : ""}><span class="toc-no">${j + 1}</span>${esc(t.baslik)}</a>`).join("")}</nav>
      </aside>
      <div>
        ${ilgili.length ? `<div class="okuyucu-ilgili"><span class="soluk kucuk">Bu bölümden yazılmış dersler:</span> ${ilgili.slice(0, 8).map(({ m, d, j }) => `<a class="etiket" href="#/modul/${m.id}/ogren" data-ders-git="${j}">${esc(d.baslik)}</a>`).join("")}</div>` : ""}
        <article class="okuyucu-metin" lang="en" data-kod="${kod}" data-pid="${cur.id}" data-baslik="${esc(cur.baslik)}" style="font-size:${boyut}rem">${html}</article>
        <div class="satir okuyucu-alt">
          ${i > 0 ? `<a class="dugme" href="#/oku/${kod}/${toc[i - 1].id}">‹ ${esc(toc[i - 1].baslik.slice(0, 40))}</a>` : ""}
          <span class="ara-bosluk"></span>
          ${i < toc.length - 1 ? `<a class="dugme ana" href="#/oku/${kod}/${toc[i + 1].id}">${esc(toc[i + 1].baslik.slice(0, 40))} ›</a>` : `<a class="dugme ana" href="#/kitap/${kod}">Kitap bitti — modüllere dön</a>`}
        </div>
      </div>
    </div></div>`;
  $("#toc-aktif")?.scrollIntoView({ block: "center" });
  window.scrollTo(0, 0);
  ana().querySelectorAll("[data-ders-git]").forEach((a) => a.addEventListener("click", () => { bekleyenDers = +a.dataset.dersGit; }));
  const metin = $(".okuyucu-metin");
  const gorseller = [...metin.querySelectorAll("img.og")];
  gorseller.forEach((im, j) => im.onclick = () => isikKutusu(gorseller.map((x) => ({ yol: `gorseller/${kod}/${x.dataset.g}.jpg`, baslik: `${k.ad} — ${cur.baslik}` })), j));
  vurgulariUygula();
  const yazi = (d) => { P.ayarlar.okuma_boyut = Math.max(0.85, Math.min(1.6, +(boyut + d).toFixed(2))); kaydet(); sayfaOku(kod, cur.id); };
  $("#yazi-k").onclick = () => yazi(-0.08); $("#yazi-b").onclick = () => yazi(0.08);
  $("#toc-ac").onclick = () => $("#okuyucu-toc").classList.toggle("acik");
  // arama
  const ara = $("#kitap-ara"), sonuc = $("#ara-sonuc");
  const aramaYap = () => {
    const t = ara.value.trim().toLowerCase();
    if (t.length < 3) { sonuc.innerHTML = ""; $("#toc-liste").hidden = false; return; }
    const bul = [];
    for (const [j, x] of toc.entries()) {
      const d = duzMetin(B.parcalar[x.id] || ""); const yer = d.toLowerCase().indexOf(t);
      if (yer >= 0) bul.push({ j, x, parca: d.slice(Math.max(0, yer - 50), yer + t.length + 70) });
    }
    $("#toc-liste").hidden = true;
    sonuc.innerHTML = bul.length ? `<div class="soluk kucuk">${bul.length} bölümde bulundu</div>` + bul.slice(0, 60).map(({ j, x, parca }) =>
      `<a class="ara-satir" href="#/oku/${kod}/${x.id}?q=${encodeURIComponent(ara.value.trim())}"><b>${j + 1}. ${esc(x.baslik)}</b><span>…${esc(parca)}…</span></a>`).join("") : `<div class="soluk kucuk">Bulunamadı.</div>`;
  };
  let zam; ara.oninput = () => { clearTimeout(zam); zam = setTimeout(aramaYap, 250); };
  if (q) {
    aramaYap();
    const yurut = document.createTreeWalker(metin, NodeFilter.SHOW_TEXT); const ql = q.toLowerCase(); const dugumler = [];
    while (yurut.nextNode()) if (yurut.currentNode.nodeValue.toLowerCase().includes(ql)) dugumler.push(yurut.currentNode);
    for (const n of dugumler) {
      const v = n.nodeValue; const parca = document.createDocumentFragment(); let son = 0, x;
      const lv = v.toLowerCase();
      while ((x = lv.indexOf(ql, son)) >= 0) { parca.append(v.slice(son, x)); const mk = document.createElement("mark"); mk.textContent = v.slice(x, x + q.length); parca.append(mk); son = x + q.length; }
      parca.append(v.slice(son)); n.replaceWith(parca);
    }
    metin.querySelector("mark")?.scrollIntoView({ block: "center" });
  }
  const tus = (e) => {
    if (e.target.closest("input, textarea") || !document.getElementById("isik-kutusu").hidden) return;
    if (e.key === "ArrowRight" && i < toc.length - 1) location.hash = `#/oku/${kod}/${toc[i + 1].id}`;
    if (e.key === "ArrowLeft" && i > 0) location.hash = `#/oku/${kod}/${toc[i - 1].id}`;
  };
  document.addEventListener("keydown", tus);
  aktifTemizle = () => document.removeEventListener("keydown", tus);
}

/* ---------------- MODÜL ---------------- */
const SEKMELER = [["ogren", "Öğren"], ["puf", "Püf noktaları"], ["uygula", "Uygula"], ["test", "Test"], ["gorsel", "Görsel test"], ["kartlar", "Kartlar"]];
function sayfaModul(m, sekme) {
  const k = D.kitaplar[m.kitap];
  if (!modulAcik(m)) { bildir("Bu modül henüz kilitli."); location.hash = `#/kitap/${m.kitap}`; return; }
  P.son = { mid: m.id, sekme, t: Date.now() }; kaydet();
  baslikYaz(m.baslik);
  const l = kitapMod(m.kitap); const i = l.indexOf(m);
  const say = { ogren: m.dersler.length, puf: m.puf.length, uygula: m.senaryolar.length, test: m.sorular.length, gorsel: m.gorsel_sorular.length, kartlar: m.kartlar.length };
  ana().innerHTML = `<div style="--kitap:${k.renk}">
    <div class="ust"><div><a class="soluk kucuk" href="#/kitap/${m.kitap}"><span>${esc(kitapAd(m.kitap))}</span> · <span data-icerik>${esc(m.bolum)}</span></a>
      <h1 data-icerik>${esc(m.baslik)}</h1><p class="soluk" data-icerik>${esc(m.ozet || m.alt || "")}</p></div>
      <div class="satir"><button class="dugme kucuk hayalet" onclick="KABUK.odak()" title="Odak modu">⛶ Odak</button>${i > 0 ? `<a class="dugme kucuk" href="#/modul/${l[i - 1].id}/ogren">‹ Önceki modül</a>` : ""}
        ${i < l.length - 1 ? `<a class="dugme kucuk" href="#/modul/${l[i + 1].id}/ogren">Sonraki modül ›</a>` : ""}</div></div>
    <nav class="sekmeler">${SEKMELER.filter(([s]) => say[s] || s === "ogren").map(([s, ad]) =>
      `<a href="#/modul/${m.id}/${s}" class="${s === sekme ? "aktif" : ""}">${ad} <small>${say[s]}</small></a>`).join("")}</nav>
    ${icerikDilEtiketi(m, "ders")}<div id="sekme-govde"></div></div>`;
  const g = $("#sekme-govde");
  ({ ogren: sekmeOgren, puf: sekmePuf, uygula: sekmeUygula, test: sekmeTest, gorsel: sekmeGorsel, kartlar: sekmeKartlar }[sekme] || sekmeOgren)(m, g);
}
function sekmeOgren(m, g) {
  const p = mp(m.id);
  g.innerHTML = `<div class="ders-yerlesim">
    <nav class="ders-icindekiler" data-icerik>${m.dersler.map((d, i) => `<a href="javascript:void 0" data-git="${i}" class="${p.okunan.includes(i) ? "okundu" : ""}">${esc(d.baslik)}</a>`).join("")}</nav>
    <div>${m.dersler.map((d, i) => `<section class="ders" id="ders-${i}" data-i="${i}">
      <h2 data-icerik>${esc(d.baslik)}</h2>
      ${d.gorseller.length ? `<div class="gorseller ${d.gorseller.length === 1 ? "tekli" : ""}">${d.gorseller.map((y, j) => `<figure data-ders="${i}" data-j="${j}">${gorselHtml(y, d.baslik)}<button class="kaydet-rozet ${gorselKayitli(y) ? "kayitli" : ""}" data-kg="${esc(y)}" title="Görseli alıntılarıma kaydet" aria-label="Görseli kaydet">❝</button></figure>`).join("")}</div>` : ""}
      ${dersGovdeHtml(d)}
      ${d.sayfa_yollari?.length || d.kaynak?.length ? `<div class="kaynak-sayfa"><span class="soluk kucuk">Kitapta:</span>${(d.sayfa_yollari || []).map(([n, y], j) => `<button class="sayfa-kucuk" data-sayfa="${i}" data-j="${j}" title="Kitabın ${n}. sayfasını aç"><img src="/${esc(y)}" alt="" loading="lazy"><span>s. ${n}</span></button>`).join("")}${(d.kaynak || []).map((pid, j) => `<a class="dugme kucuk" href="#/oku/${m.kitap}/${pid}">📖 ${j ? "Ek kaynak " + (j + 1) : "Orijinal metni oku"}</a>`).join("")}</div>` : ""}
    </section>`).join("")}
    <div class="satir" style="padding-top:22px"><span class="soluk">Okuduğun dersler otomatik işaretlenir.</span><span class="ara-bosluk"></span>
      ${m.puf.length ? `<a class="dugme" href="#/modul/${m.id}/puf">Püf noktaları</a>` : ""}<a class="dugme ana" href="#/modul/${m.id}/test">Teste geç</a></div>
    </div></div>`;
  g.querySelectorAll("[data-git]").forEach((a) => a.onclick = () => document.getElementById("ders-" + a.dataset.git).scrollIntoView({ behavior: "smooth" }));
  g.querySelectorAll("figure[data-ders] .kaydet-rozet").forEach((b) => b.onclick = (e) => {
    e.stopPropagation();
    const d = m.dersler[+b.closest("figure").dataset.ders];
    gorselKaydetToggle(b.dataset.kg, { kitap: m.kitap, tip: "ders", mid: m.id, i: +b.closest("figure").dataset.ders, baslik: d.baslik }, b);
  });
  g.querySelectorAll("figure[data-ders]").forEach((f) => f.onclick = () => {
    const d = m.dersler[+f.dataset.ders];
    isikKutusu(d.gorseller.map((y) => ({ yol: y, baslik: d.baslik, alt: esc(d.metin) })), +f.dataset.j);
  });
  g.querySelectorAll("[data-sayfa]").forEach((b) => b.onclick = () => {
    const d = m.dersler[+b.dataset.sayfa];
    isikKutusu(d.sayfa_yollari.map(([n, y]) => ({ yol: y, baslik: `${D.kitaplar[m.kitap].ad} — sayfa ${n}` })), +b.dataset.j);
  });
  // okundu takibi
  const gozlem = new IntersectionObserver((girdiler) => {
    for (const e of girdiler) {
      if (!e.isIntersecting) continue;
      const i = +e.target.dataset.i;
      if (!p.okunan.includes(i)) {
        p.okunan.push(i); xpEkle(2);
        g.querySelector(`[data-git="${i}"]`)?.classList.add("okundu");
        if (p.okunan.length === m.dersler.length) { xpEkle(10); bildir("Modülün tüm derslerini okudun (+10 XP)"); }
      }
    }
  }, { rootMargin: "0px 0px -55% 0px" });
  g.querySelectorAll(".ders").forEach((s) => gozlem.observe(s));
  aktifTemizle = () => gozlem.disconnect();
  if (bekleyenDers !== null) { const hedef = document.getElementById("ders-" + bekleyenDers); bekleyenDers = null; if (hedef) setTimeout(() => hedef.scrollIntoView({ block: "start" }), 50); }
  vurgulariUygula();
}
function sekmePuf(m, g) {
  g.innerHTML = `<div class="puf-liste">${m.puf.map((t, i) => `<div class="kart puf"><span class="isaret">${i + 1}</span><p data-icerik>${esc(t)}</p></div>`).join("")}</div>
    <div class="satir" style="margin-top:22px"><span class="ara-bosluk"></span><a class="dugme ana" href="#/modul/${m.id}/uygula">Senaryolarla uygula</a></div>`;
  if (!mp(m.id).puf) { mp(m.id).puf = true; xpEkle(5); }
  vurgulariUygula();
}
function baslatKart(baslik, aciklama, dugmeler) {
  return `<div class="kart" style="max-width:720px"><h2>${baslik}</h2><p class="soluk">${aciklama}</p><div class="satir">${dugmeler}</div></div>`;
}
function sekmeUygula(m, g) {
  const p = mp(m.id);
  g.innerHTML = baslatKart("Gerçek hayat senaryoları", `${m.senaryolar.length} sahne. Her birinde durumu oku, en doğru yorumu ya da hamleyi seç. ${p.senaryo ? `En iyi skorun: %${p.senaryo}.` : ""}`,
    `<button class="dugme ana" id="bas">Başla</button>`);
  $("#bas").onclick = () => oturumBaslat({ baslik: `${m.baslik} — Senaryolar`, ogeler: karistir(m.senaryolar.map((q, i) => ({ tip: "senaryo", q, m, qid: `${m.id}:c${i}` }))), mod: "normal", modulKayit: [m.id, "senaryo"] });
}
function sekmeTest(m, g) {
  const p = mp(m.id);
  const z = [1, 2, 3].map((n) => m.sorular.filter((q) => q.zorluk === n).length);
  g.innerHTML = baslatKart("Modül testi", `${m.sorular.length} soru (kolay ${z[0]} · orta ${z[1]} · zor ${z[2]}). Geçme barajı %${P.ayarlar.baraj}. ${p.test_sayi ? `En iyi skorun: %${p.test} (${p.test_sayi} deneme).` : ""}`,
    `<button class="dugme ana" data-z="0">Tüm sorular</button><button class="dugme" data-z="1">Sadece kolay</button><button class="dugme" data-z="2">Orta</button><button class="dugme" data-z="3">Zor</button>
     <button class="dugme" data-s="1">Süreli sınav (soru başı 30 sn)</button>${(() => { const l = kitapMod(m.kitap); const i = l.indexOf(m); return i < l.length - 1 ? `<a class="dugme" id="test-atla" href="#/modul/${l[i + 1].id}/ogren">Testi atla — sonraki modül ›</a>` : ""; })()}`);
  if ($("#test-atla")) $("#test-atla").onclick = () => { const l = kitapMod(m.kitap); const s = l[l.indexOf(m) + 1]; (P.atlanan ||= {})[s.id] = 1; kaydet(); };
  g.querySelectorAll("[data-z]").forEach((b) => b.onclick = () => {
    const z = +b.dataset.z;
    const og = m.sorular.map((q, i) => ({ tip: "soru", q, m, qid: `${m.id}:s${i}` })).filter((o) => !z || o.q.zorluk === z);
    if (!og.length) return bildir("Bu zorlukta soru yok.");
    oturumBaslat({ baslik: `${m.baslik} — Test`, ogeler: karistir(og), mod: "normal", modulKayit: z ? null : [m.id, "test"] });
  });
  $("[data-s]", g).onclick = () => oturumBaslat({ baslik: `${m.baslik} — Süreli sınav`, ogeler: karistir(m.sorular.map((q, i) => ({ tip: "soru", q, m, qid: `${m.id}:s${i}` }))), mod: "sinav", soruSure: 30, modulKayit: [m.id, "test"] });
}
function sekmeGorsel(m, g) {
  const p = mp(m.id);
  g.innerHTML = baslatKart("Görsel test", `${m.gorsel_sorular.length} görsel. Kitaptaki resmi görürsün (açıklama yazısı gizli), hareketin anlamını seçersin. ${p.gorsel ? `En iyi skorun: %${p.gorsel}.` : ""}`,
    `<button class="dugme ana" id="bas">Başla</button>`);
  $("#bas").onclick = () => oturumBaslat({ baslik: `${m.baslik} — Görsel test`, ogeler: karistir(m.gorsel_sorular.map((q, i) => ({ tip: "gorsel", q, m, qid: `${m.id}:g${i}` }))), mod: "normal", modulKayit: [m.id, "gorsel"] });
}
function sekmeKartlar(m, g) {
  const ks = m.kartlar.map((k, i) => ({ id: `${m.id}:k${i}`, k, m }));
  g.innerHTML = baslatKart("Kartlar", `${ks.length} kart. Önce hepsini bir tur çevir; değerlendirmen aralıklı tekrar takvimini belirler.`,
    `<button class="dugme ana" id="bas">Kart turu</button><button class="dugme" id="esle">Eşleştirme oyunu</button><button class="dugme" id="dy">Doğru mu yanlış mı?</button>`);
  $("#bas").onclick = () => kartOturumu(ks, `${m.baslik} — Kartlar`);
  $("#esle").onclick = () => eslesmeOyunu(ks);
  $("#dy").onclick = () => dogruYanlis(ks);
}

/* ---------------- SORU HAVUZU ---------------- */
function soruHavuzu({ kitaplar = null, moduller = null, turler = ["soru"], zorluk = 0, sadeceAcik = true } = {}) {
  const out = [];
  for (const m of D.moduller) {
    if (kitaplar && !kitaplar.includes(m.kitap)) continue;
    if (moduller && !moduller.includes(m.id)) continue;
    if (sadeceAcik && !modulAcik(m)) continue;
    if (turler.includes("soru")) m.sorular.forEach((q, i) => { if (!zorluk || q.zorluk === zorluk) out.push({ tip: "soru", q, m, qid: `${m.id}:s${i}` }); });
    if (turler.includes("senaryo") && !zorluk) m.senaryolar.forEach((q, i) => out.push({ tip: "senaryo", q, m, qid: `${m.id}:c${i}` }));
    if (turler.includes("gorsel") && !zorluk) m.gorsel_sorular.forEach((q, i) => out.push({ tip: "gorsel", q, m, qid: `${m.id}:g${i}` }));
  }
  return out;
}

/* ---------------- OTURUM (test motoru) ---------------- */
// mod: normal (anında geri bildirim) | sinav (sonda) | aniolum (3 can) | hiz (süre dolana kadar)
function oturumBaslat(ayar) {
  if (!ayar.ogeler.length) return bildir("Bu seçimde soru yok.");
  const o = { ...ayar, i: 0, cevaplar: [], baslangic: Date.now(), can: ayar.mod === "aniolum" ? 3 : null, bitti: false };
  let zaman = null, soruZaman = null;
  const g = ana();
  const temizle = () => { clearInterval(zaman); clearInterval(soruZaman); document.removeEventListener("keydown", tus); document.body.classList.remove("sinav-modu"); };
  document.body.classList.toggle("sinav-modu", o.mod === "sinav");   // sınavda asistan ve ipuçları kapalı
  aktifTemizle = () => { temizle(); window.KABUK && KABUK.oturumKorumasi(false); };
  if (window.KABUK) KABUK.oturumKorumasi(true, () => bitir("Erken bitirildi"));
  const kalanToplam = () => o.toplamSure ? Math.max(0, o.toplamSure - Math.floor((Date.now() - o.baslangic) / 1000)) : null;
  const sureYaz = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  if (o.toplamSure) zaman = setInterval(() => {
    const k = kalanToplam(); const el = $("#sayac");
    if (el) { el.textContent = sureYaz(k); el.classList.toggle("az", k < 30); }
    if (k <= 0) bitir("Süre doldu");
  }, 500);

  let secenekSira = [], cevaplandi = false, ipucuSayi = 0;
  window.OTURUM68 = { og: (i) => (i >= 0 ? o.ogeler[i] : null) || null, bitti: () => o.bitti, sonaEkle: (og) => { if (!o.ogeler.slice(o.i + 1).includes(og)) o.ogeler.push(og); } };   // 6.8: ders çekmecesi ve bildir
  function ciz() {
    clearInterval(soruZaman);
    const og = o.ogeler[o.i];
    if (!og) return bitir();
    cevaplandi = false;
    secenekSira = karistir(og.q.secenekler.map((_, j) => j));
    const k = D.kitaplar[og.m.kitap];
    const ilerl = o.mod === "hiz" ? 100 : Math.round(o.i / o.ogeler.length * 100);
    g.innerHTML = `<div class="sinav ${og.tip === "gorsel" ? "yan-yana" : ""}" style="--kitap:${k.renk}">
      <div class="satir" style="margin-bottom:10px"><b>${esc(o.baslik)}</b><span class="ara-bosluk"></span>${o.mod === "hiz" || o.mod === "aniolum" ? "" : `<button class="dugme kucuk" id="soru-atla" title="Bu soruyu atla (puana sayılmaz)">Soruyu atla ›</button>`}<span class="atla-bitir-ara" aria-hidden="true"></span><button class="dugme kucuk hayalet tehlike-metin" id="cik" title="Testi bitir (onay ister)">✕ Bitir</button></div>
      <div class="sinav-ust"><span class="soluk kucuk">${o.mod === "hiz" ? `${o.cevaplar.filter((c) => c.dogru).length} doğru` : `${o.i + 1} / ${o.ogeler.length}`}</span>
        <div class="ilerleme"><i style="width:${ilerl}%"></i></div>
        ${o.can !== null ? `<span class="can" title="Kalan can">${"♥".repeat(o.can)}${"♡".repeat(3 - o.can)}</span>` : ""}
        ${o.toplamSure ? `<span class="sayac" id="sayac">${sureYaz(kalanToplam())}</span>` : ""}
        ${o.soruSure ? `<span class="sayac" id="ssayac">${o.soruSure}</span>` : ""}</div>
      <div class="soluk kucuk" style="margin-bottom:6px"><span data-icerik>${esc(kitapAd(og.m.kitap))} · ${esc(og.m.baslik)}</span>${og.q.zorluk ? ` · <span class="zorluk z${og.q.zorluk}">${["", "kolay", "orta", "zor", "çok zor"][og.q.zorluk]}</span>` : ""}</div>
      <div class="soru-govde">${og.tip === "gorsel" ? `<div class="kirpik" id="kirpik"></div>` : ""}<div>
      ${og.tip === "senaryo" ? `<div class="durum" data-icerik>${esc(og.q.durum)}</div>` : ""}
      <div class="soru-metni" data-icerik>${esc(og.q.soru)}</div>${icerikDilEtiketi(og.m, "soru")}
      ${og.q.ipuclari?.length && o.mod !== "sinav" ? `<div class="ipucu-kutu"><button class="dugme kucuk" id="ipucu-ac">💡 İpucu (${og.q.ipuclari.length})</button><div id="ipuclari"></div></div>` : ""}
      <div class="secenekler">${secenekSira.map((j, n) => `<button class="secenek" data-n="${n}"><span class="harf">${HARF[n]}</span><span data-icerik>${esc(og.q.secenekler[j])}</span></button>`).join("")}</div>
      <div id="geri"></div></div></div>
      <div class="ipucu-satir"><span><kbd>1</kbd>–<kbd>4</kbd> şık seç</span><span><kbd>Enter</kbd> devam</span></div></div>`;
    if (og.tip === "gorsel") kirpikCiz($("#kirpik"), og.q.yol, og.q.kirp);
    g.querySelectorAll(".secenek").forEach((b) => b.onclick = () => cevapla(+b.dataset.n));
    ipucuSayi = 0;
    if ($("#ipucu-ac")) $("#ipucu-ac").onclick = () => {
      const l = og.q.ipuclari; if (ipucuSayi >= l.length || cevaplandi) return;
      $("#ipuclari").insertAdjacentHTML("beforeend", `<div class="ipucu" data-icerik>💡 ${esc(l[ipucuSayi])}</div>`); ipucuSayi++;
      $("#ipucu-ac").textContent = ipucuSayi < l.length ? `💡 Bir ipucu daha (${l.length - ipucuSayi})` : "İpuçları bitti"; $("#ipucu-ac").disabled = ipucuSayi >= l.length;
    };
    $("#cik").onclick = () => {   // 6.8 (S07): "Atla" ile karışmasın — kalan soru varken Bitir onay ister
      const kalan = o.mod === "hiz" ? 0 : o.ogeler.length - o.i - (cevaplandi ? 1 : 0);
      if (kalan <= 0) return bitir("Erken bitirildi");
      KABUK.onayla({ baslik: "Test bitirilsin mi?", metin: `${o.cevaplar.length} soru cevaplandı, ${kalan} soru kaldı. Bitirirsen sonuç yalnız cevapladıklarından hesaplanır.`, evet: "Testi bitir", hayir: "Devam et" }).then((ok) => { if (ok) bitir("Erken bitirildi"); });
    };
    if ($("#soru-atla")) $("#soru-atla").onclick = () => { if (cevaplandi || o.bitti) return; o.atlanan = (o.atlanan || 0) + 1; ileri(); };
    if (o.soruSure) {
      let s = o.soruSure;
      soruZaman = setInterval(() => {
        s--; const el = $("#ssayac"); if (el) { el.textContent = s; el.classList.toggle("az", s <= 5); }
        if (s <= 0) { clearInterval(soruZaman); cevapla(-1); }
      }, 1000);
    }
  }
  function cevapla(n) {
    if (cevaplandi || o.bitti) return;
    cevaplandi = true; clearInterval(soruZaman);
    const og = o.ogeler[o.i];
    const secilen = n >= 0 ? secenekSira[n] : -1;
    const dogruMu = secilen === og.q.dogru;
    o.cevaplar.push({ og, secilen, dogru: dogruMu });
    soruKaydet(og.qid, dogruMu);
    if (dogruMu && ipucuSayi) P.sorular[og.qid].ipuclu = (P.sorular[og.qid].ipuclu || 0) + 1;   // "İpucuyla çözüldü" kanıtı
    xpEkle(dogruMu ? Math.max(1, Math.round(((og.q.zorluk || 2) * 2 + (og.tip === "gorsel" ? 2 : 0)) / (1 + ipucuSayi))) : 0);
    if (o.can !== null && !dogruMu) o.can--;
    const butonlar = g.querySelectorAll(".secenek");
    if (o.mod === "sinav") {
      if (n >= 0) butonlar[n].classList.add("secili");
      butonlar.forEach((b) => b.disabled = true);
      setTimeout(ileri, 350);
      return;
    }
    butonlar.forEach((b, k) => {
      b.disabled = true;
      if (secenekSira[k] === og.q.dogru) b.classList.add("dogru");
      else if (k === n) b.classList.add("yanlis");
    });
    if (o.mod === "hiz") { setTimeout(ileri, dogruMu ? 350 : 1100); return; }
    $("#geri").innerHTML = `<div class="aciklama">${dogruMu ? '<b class="ok">Doğru.</b>' : n < 0 ? '<b class="no">Süre doldu.</b>' : '<b class="no">Yanlış.</b>'} <span data-icerik>${esc(og.q.aciklama || "")}</span>${og.q.gozlem ? `<div class="gozlem-not">👁 <b>Gözlem alışkanlığı:</b> <span data-icerik>${esc(og.q.gozlem)}</span></div>` : ""}</div>
      ${!dogruMu ? `<div class="kv-sebep" id="hata-sebep"><span class="soluk kucuk">İstersen nedenini işaretle:</span>${HATA_SEBEPLERI.map(([v, a]) => `<button type="button" data-sebep="${v}">${a}</button>`).join("")}</div>` : ""}
      <div class="satir" style="margin-top:14px">${!og.qid.startsWith("ok:") && MOD[og.m.id] ? `<button class="dugme kucuk${dogruMu ? "" : " vurgulu"}" data-ders-ac="${o.i}" title="Testten çıkmadan bu sorunun dersini oku">📖 Dersi oku</button>` : ""}<button class="dugme kucuk hayalet" data-bildir="${o.i}" title="Soruda bir sorun mu var?">⚑ Bildir</button><span class="soluk kucuk klavye-ipucu">Enter / → ile devam</span><span class="ara-bosluk"></span><button class="dugme ana" id="ileri">${o.can === 0 ? "Sonucu gör" : "Devam"}</button></div>`;
    $("#ileri").onclick = ileri; $("#ileri").focus();
    g.querySelectorAll("[data-sebep]").forEach((b) => b.onclick = () => {
      const s = P.sorular[og.qid]; const ayni = s.sebep === b.dataset.sebep;
      if (ayni) delete s.sebep; else s.sebep = b.dataset.sebep;
      g.querySelectorAll("[data-sebep]").forEach((x) => x.classList.toggle("aktif", !ayni && x === b)); kaydet();
    });
  }
  function ileri() {
    if (o.can === 0) return bitir("Canların bitti");
    o.i++;
    if (o.mod === "hiz" && o.i >= o.ogeler.length) { o.ogeler = o.ogeler.concat(karistir(o.ogeler)); }
    if (o.i >= o.ogeler.length) return bitir();
    ciz();
  }
  function tus(e) {
    if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const n = "1234ABCDabcd".indexOf(e.key);
    if (n >= 0 && !cevaplandi) { const k = n % 4; if (k < (o.ogeler[o.i]?.q.secenekler.length || 0)) cevapla(k); }
    else if ((e.key === "Enter" || e.key === "ArrowRight") && cevaplandi && $("#ileri")) ileri();
  }
  document.addEventListener("keydown", tus);

  function bitir(neden) {
    if (o.bitti) return; o.bitti = true; temizle(); if (window.KABUK) KABUK.oturumKorumasi(false);
    const n = o.cevaplar.length, d = o.cevaplar.filter((c) => c.dogru).length;
    const toplam = o.mod === "hiz" || o.mod === "aniolum" || neden === "Erken bitirildi" ? n : o.ogeler.length - (o.atlanan || 0);
    const yuzde = toplam ? Math.round(d / toplam * 100) : 0;
    let mesaj = "";
    if (o.modulKayit && neden !== "Erken bitirildi") {
      const [mid, alan] = o.modulKayit; const p = mp(mid);
      const once = p[alan] || 0;
      p[alan] = Math.max(once, yuzde);
      if (alan === "test") {
        p.test_sayi = (p.test_sayi || 0) + 1;
        if (yuzde >= P.ayarlar.baraj && once < P.ayarlar.baraj) { xpEkle(30); mesaj = `Barajı geçtin (+30 XP). ${P.ayarlar.sirali ? "Sonraki modül açıldı." : ""}`; }
      }
      if (yuzde === 100) rozet("Kusursuz: " + MOD[mid].baslik);
    }
    if (o.ustalik && neden !== "Erken bitirildi") {
      if (yuzde >= (o.gecme || 80)) { rozet(`${D.kitaplar[o.ustalik].ad} ustası`); xpEkle(100); mesaj = "Ustalık sınavını geçtin (+100 XP)."; }
      else mesaj = `Geçmek için %${o.gecme} gerekiyor.`;
    }
    if (o.mod === "aniolum" && d >= 20) rozet("Ani ölüm: 20+");
    if (o.mod === "hiz" && d >= 25) rozet("Şimşek: hız turunda 25+");
    if (Object.values(P.sorular).reduce((a, s) => a + s.d, 0) >= 500) rozet("500 doğru cevap");
    P.gecmis.push({ t: new Date().toISOString(), baslik: o.baslik, mod: o.mod, d, n: toplam });
    if (P.gecmis.length > 400) P.gecmis = P.gecmis.slice(-400);
    kaydet(true); yanCiz();
    const yanlislar = o.cevaplar.filter((c) => !c.dogru);
    g.innerHTML = `<div class="sinav">
      <div class="kart" style="text-align:center;padding:34px">
        <div class="soluk">${esc(o.baslik)}${neden ? ` · ${esc(neden)}` : ""}</div>
        <div class="sonuc-buyuk" style="color:${yuzde >= (o.gecme || P.ayarlar.baraj) ? "var(--dogru)" : "var(--sinyal)"}">%${yuzde}</div>
        <p>${d} doğru / ${toplam} soru${o.mod === "hiz" ? " (hız turu)" : ""}${o.mod === "aniolum" ? " (ani ölüm)" : ""}</p>
        ${mesaj ? `<p><b>${esc(mesaj)}</b></p>` : ""}
        <div class="satir" style="justify-content:center"><button class="dugme ana" id="tekrar">Yeniden çöz</button>
          ${yanlislar.length ? `<button class="dugme" id="yanlislari">Yanlışları yeniden çöz (${yanlislar.length})</button>` : ""}
          <a class="dugme" href="#/">Bugün sayfası</a></div></div>
      ${o.cevaplar.length ? `<div class="bolum-blok"><h2>Gözden geçir</h2></div><div class="gozden-gecir">${o.cevaplar.map((c, i) => `
        <div class="kart"><div class="satir"><b style="color:${c.dogru ? "var(--dogru)" : "var(--yanlis)"}">${c.dogru ? "✓" : "✗"} ${i + 1}.</b>
          <span data-icerik>${c.og.tip === "senaryo" ? esc(c.og.q.durum) + " — " : ""}${esc(c.og.q.soru)}</span></div>
          ${c.og.tip === "gorsel" ? `<div style="max-width:260px;margin-top:8px"><div class="kirpik" data-kirp="${i}"></div></div>` : ""}
          <p class="kucuk" style="margin:8px 0 0">${!c.dogru ? `Senin cevabın: <span style="color:var(--yanlis)" data-icerik>${c.secilen >= 0 ? esc(c.og.q.secenekler[c.secilen]) : "—"}</span><br>` : ""}
          Doğru: <b data-icerik>${esc(c.og.q.secenekler[c.og.q.dogru])}</b><br><span class="soluk" data-icerik>${esc(c.og.q.aciklama || "")}</span></p>
          <div class="satir" style="margin-top:8px">${MOD[c.og.m.id] && !c.og.qid.startsWith("ok:") ? `<button class="dugme kucuk${c.dogru ? " hayalet" : ""}" data-ders-ac="${o.ogeler.indexOf(c.og)}">📖 Dersi oku</button>` : ""}<button class="dugme kucuk hayalet" data-bildir="${o.ogeler.indexOf(c.og)}">⚑ Bildir</button></div></div>`).join("")}</div>` : ""}
    </div>`;
    g.querySelectorAll("[data-kirp]").forEach((el) => { const c = o.cevaplar[+el.dataset.kirp]; kirpikCiz(el, c.og.q.yol, c.og.q.kirp, 260); });
    $("#tekrar").onclick = () => oturumBaslat({ ...ayar, ogeler: karistir(ayar.ogeler) });
    if (yanlislar.length) $("#yanlislari").onclick = () => oturumBaslat({ ...ayar, baslik: ayar.baslik + " (yanlışlar)", ogeler: yanlislar.map((c) => c.og), modulKayit: null, ustalik: null, mod: "normal", toplamSure: null });
    window.scrollTo(0, 0);
  }
  ciz();
}
function kirpikCiz(kap, yol, kirp = [0, 0, 1, 1], maxG = 640) {
  const [x0, y0, x1, y1] = kirp;
  const img = new Image();
  img.onload = () => {
    const kw = img.naturalWidth * (x1 - x0), kh = img.naturalHeight * (y1 - y0);
    let maxH = Math.min(440, window.innerHeight * .5);
    let alan = kap.parentElement.clientWidth || maxG;
    const govde = kap.closest(".soru-govde");
    if (govde && getComputedStyle(govde).display === "grid") { alan = (govde.clientWidth - 28) * 0.51; maxH = Math.min(680, window.innerHeight * .74); maxG = Math.max(maxG, 900); }
    else if (govde) { maxH = Math.min(520, window.innerHeight * .55); }
    let w = Math.min(maxG, alan);
    let h = w * kh / kw;
    if (h > maxH) { h = maxH; w = h * kw / kh; }
    const olcek = w / kw;
    kap.style.width = w + "px"; kap.style.height = h + "px";
    img.style.width = img.naturalWidth * olcek + "px";
    img.style.left = -img.naturalWidth * x0 * olcek + "px";
    img.style.top = -img.naturalHeight * y0 * olcek + "px";
    kap.innerHTML = ""; kap.appendChild(img);
    kap.onclick = () => isikKutusu([{ yol, baslik: "" }], 0);
    kap.style.cursor = "zoom-in"; kap.title = "Büyütmek için dokun";
  };
  img.alt = "Soru görseli";
  img.src = "/" + yol;
}

/* ---------------- TEST MERKEZİ ---------------- */
const TM = { kitaplar: null, turler: ["soru", "senaryo", "gorsel"], zorluk: 0, sayi: 20, mod: "normal" };
function sayfaTestMerkezi() {
  baslikYaz("Test merkezi");
  const q = new URLSearchParams(location.hash.split("?")[1] || "");
  const hazir = q.get("mod");
  if (hazir) { history.replaceState(null, "", "#/test"); return hazirMod(hazir); }
  if (!TM.kitaplar) TM.kitaplar = Object.keys(D.kitaplar);
  const sec = (ad, secenekler, coklu) => `<div class="secim-grup" data-ad="${ad}">${secenekler.map(([v, t]) => {
    const aktif = coklu ? TM[ad].includes(v) : TM[ad] === v;
    return `<button data-v="${v}" class="${aktif ? "aktif" : ""}">${t}</button>`;
  }).join("")}</div>`;
  const havuz = soruHavuzu({ kitaplar: TM.kitaplar, turler: TM.turler, zorluk: TM.zorluk });
  const hata = Object.values(P.sorular).filter((s) => s.hata).length;
  ana().innerHTML = `<div class="ust"><div><h1>Test merkezi</h1><p class="soluk">Kendi testini kur ya da hazır modlardan birini seç. Kilitli modüllerin soruları gelmez.</p></div></div>
  <div class="izgara iki test-ust">
    <div class="kart"><h2 style="margin-bottom:8px">Kendi testini kur</h2>
      <div class="form-satir"><b>Kitaplar</b>${sec("kitaplar", kitapSirali().map(([k, b]) => [k, b.ad]), true)}</div>
      <div class="form-satir"><b>Soru türü</b>${sec("turler", [["soru", "Bilgi"], ["senaryo", "Senaryo"], ["gorsel", "Görsel"]], true)}</div>
      <div class="form-satir"><b>Zorluk</b>${sec("zorluk", [[0, "Hepsi"], [1, "Kolay"], [2, "Orta"], [3, "Zor"]])}</div>
      <div class="form-satir"><b>Soru sayısı</b>${sec("sayi", [[10, "10"], [20, "20"], [30, "30"], [50, "50"], [9999, "Hepsi"]])}</div>
      <div class="form-satir"><b>Mod</b>${sec("mod", [["normal", "Öğretici"], ["sinav", "Sınav (süreli)"], ["aniolum", "Ani ölüm"]])}</div>
      <div class="satir" style="margin-top:14px"><span class="soluk">${havuz.length} soru uygun</span><span class="ara-bosluk"></span><button class="dugme ana" id="kur">Testi başlat</button></div>
      <p class="soluk kucuk" style="margin:10px 0 0">Öğretici: her sorudan sonra açıklama. Sınav: soru başı 40 sn, sonuç sonda. Ani ölüm: 3 yanlışta biter.${TM.zorluk ? " Zorluk seçiliyken yalnızca bilgi soruları gelir." : ""}</p>
    </div>
    <div class="izgara">
      <div class="kart mod-kart"><h3>Hatalarım</h3><p>Yanlış yaptığın ${hata} soru. İki kez üst üste doğru yapınca listeden düşer.</p><button class="dugme" data-hm="hata" ${hata ? "" : "disabled"}>Hatalarımı çöz</button></div>
      <div class="kart mod-kart"><h3>Zayıf noktalar</h3><p>İsabet oranın en düşük olan 20 soru.</p><button class="dugme" data-hm="zayif">Zayıf noktaları çalış</button></div>
      <div class="kart mod-kart"><h3>Hız turu</h3><p>90 saniye, olabildiğince çok doğru. Yanlış cevap zaman kaybettirir.</p><button class="dugme" data-hm="hiz">Hız turunu başlat</button></div>
    </div>
  </div>
  <div class="bolum-blok"><h2>Diğer modlar</h2></div>
  <div class="izgara uc">
    <div class="kart mod-kart"><h3>Görsel test (karışık)</h3><p>Tüm açık modüllerden 15 görsel soru.</p><button class="dugme" data-hm="gorsel">Başla</button></div>
    <div class="kart mod-kart"><h3>Senaryo maratonu</h3><p>20 gerçek hayat sahnesi, karışık kitaplardan.</p><button class="dugme" data-hm="senaryo">Başla</button></div>
    <div class="kart mod-kart"><h3>Doğru mu, yanlış mı?</h3><p>Kart arkaları karıştırılır, eşleşmenin doğru olup olmadığını söylersin.</p><button class="dugme" data-hm="dy">Başla</button></div>
    <div class="kart mod-kart"><h3>Eşleştirme oyunu</h3><p>Hareketleri anlamlarıyla eşleştir, 6'lı tur.</p><button class="dugme" data-hm="esle">Başla</button></div>
    <div class="kart mod-kart"><h3>Zor sorular</h3><p>Yalnızca zorluk 3: küme okuma, ayırt etme, istisnalar.</p><button class="dugme" data-hm="zor">Başla</button></div>
    <div class="kart mod-kart"><h3>Ustalık sınavları</h3><p>Her kitap için 30 soru, 25 dakika, geçme notu %80.</p><div class="satir">${kitapSirali().map(([k, b]) => `<button class="dugme kucuk" data-ust="${k}">${esc(b.ad)}</button>`).join("")}</div></div>
  </div>`;
  ana().querySelectorAll(".secim-grup").forEach((gr) => gr.onclick = (e) => {
    const b = e.target.closest("button"); if (!b) return;
    const ad = gr.dataset.ad; let v = b.dataset.v; if (!isNaN(+v) && ad !== "kitaplar" && ad !== "turler") v = +v;
    if (Array.isArray(TM[ad])) { TM[ad] = TM[ad].includes(v) ? TM[ad].filter((x) => x !== v) : TM[ad].concat(v); if (!TM[ad].length) TM[ad] = [v]; }
    else TM[ad] = v;
    sayfaTestMerkezi();
  });
  $("#kur").onclick = () => {
    const h = karistir(soruHavuzu({ kitaplar: TM.kitaplar, turler: TM.turler, zorluk: TM.zorluk })).slice(0, TM.sayi);
    oturumBaslat({ baslik: "Özel test", ogeler: h, mod: TM.mod, soruSure: TM.mod === "sinav" ? 40 : null });
  };
  ana().querySelectorAll("[data-hm]").forEach((b) => b.onclick = () => hazirMod(b.dataset.hm));
  ana().querySelectorAll("[data-ust]").forEach((b) => b.onclick = () => {
    const kid = b.dataset.ust;
    oturumBaslat({ baslik: `${D.kitaplar[kid].ad} — Ustalık sınavı`, ogeler: karistir(soruHavuzu({ kitaplar: [kid], turler: ["soru", "senaryo", "gorsel"], sadeceAcik: false })).slice(0, 30), mod: "sinav", toplamSure: 25 * 60, gecme: 80, ustalik: kid });
  });
}
function hazirMod(ad, adet) {
  const kes = (l, n) => l.slice(0, adet > 0 ? Math.min(adet, n || adet) : n);   // Bugün planı turdaki öğe sayısını bildirir
  const hepsi = soruHavuzu({ turler: ["soru", "senaryo", "gorsel"] });
  const ks = kartlarHepsi((m) => modulAcik(m));
  if (ad === "hizli") return oturumBaslat({ baslik: "Hızlı test", ogeler: karistir(soruHavuzu({ turler: ["soru", "senaryo"] })).slice(0, 10), mod: "normal" });
  if (ad === "gorsel") return oturumBaslat({ baslik: "Görsel test", ogeler: karistir(soruHavuzu({ turler: ["gorsel"] })).slice(0, 15), mod: "normal" });
  if (ad === "senaryo") return oturumBaslat({ baslik: "Senaryo maratonu", ogeler: kes(karistir(soruHavuzu({ turler: ["senaryo"] })), 20), mod: "normal" });
  if (ad === "zor") return oturumBaslat({ baslik: "Zor sorular", ogeler: kes(karistir(soruHavuzu({ turler: ["soru"], zorluk: 3 })), 20), mod: "normal" });
  if (ad === "hata") return oturumBaslat({ baslik: "Hatalarım", ogeler: karistir(soruHavuzu({ turler: ["soru", "senaryo", "gorsel"], sadeceAcik: false }).filter((o) => P.sorular[o.qid]?.hata)).slice(0, adet > 0 ? adet : undefined), mod: "normal" });
  if (ad === "zayif") {
    const puan = (o) => { const s = P.sorular[o.qid]; return s ? s.d / (s.d + s.y) : 0.5; };
    const denenmis = hepsi.filter((o) => P.sorular[o.qid]);
    if (denenmis.length < 5) return bildir("Önce biraz test çöz; zayıf noktaları buna göre çıkarıyorum.");
    return oturumBaslat({ baslik: "Zayıf noktalar", ogeler: denenmis.sort((a, b) => puan(a) - puan(b)).slice(0, 20), mod: "normal" });
  }
  if (ad === "hiz") return oturumBaslat({ baslik: "Hız turu", ogeler: karistir(soruHavuzu({ turler: ["soru"] })), mod: "hiz", toplamSure: 90 });
  if (ad === "dy") return dogruYanlis(ks);
  if (ad === "esle") return eslesmeOyunu(ks);
}

/* ---------------- KARTLAR ---------------- */
function sayfaKartlar(kid) {
  const filtre = kid ? (m) => m.kitap === kid : null;
  const v = vadeli(filtre), y = yeniKartlar(filtre);
  const yeniLimit = P.ayarlar.yeni_kart;
  const bugunYeni = Object.values(P.kartlar).filter((d) => d.ilk === bugun()).length;
  const yeniAlinabilir = Math.max(0, yeniLimit - bugunYeni);
  ana().innerHTML = `<div class="ust"><div><h1>Kart tekrarı${kid ? ` — ${esc(D.kitaplar[kid].ad)}` : ""}</h1>
    <p class="soluk">Aralıklı tekrar (SM-2): bildiğin kart seyrekleşir, zorlandığın kart sık gelir. Yeni kartlar yalnızca dersini okuduğun modüllerden gelir.</p></div>
    <div class="satir"><select id="kitap-sec"><option value="">Tüm kitaplar</option>${kitapSirali().map(([k, b]) => `<option value="${k}" ${k === kid ? "selected" : ""}>${esc(b.ad)}</option>`).join("")}</select></div></div>
  <div class="izgara uc">
    <div class="kart"><div class="istat"><b>${v.length}</b><span>vadesi gelen</span></div><p class="soluk kucuk">Bugün tekrar etmen gerekenler.</p>
      <button class="dugme ana" id="vade" ${v.length ? "" : "disabled"}>Tekrara başla</button></div>
    <div class="kart"><div class="istat"><b>${Math.min(y.length, yeniAlinabilir)}</b><span>yeni kart (bugün)</span></div><p class="soluk kucuk">Günlük yeni kart sınırı ${yeniLimit}; bugün ${bugunYeni} tane aldın.</p>
      <button class="dugme" id="yeni" ${y.length && yeniAlinabilir ? "" : "disabled"}>Yeni kartları öğren</button></div>
    <div class="kart"><div class="istat"><b>${Object.keys(P.kartlar).length}</b><span>takvimdeki kart</span></div><p class="soluk kucuk">Toplam ${kartlarHepsi(filtre).length} kart var.</p>
      <button class="dugme" id="karisik">Karışık 20 kart (takvime yazmaz)</button></div>
  </div>`;
  $("#kitap-sec").onchange = (e) => location.hash = e.target.value ? `#/kartlar/${e.target.value}` : "#/kartlar";
  $("#vade").onclick = () => kartOturumu(karistir(v), "Vadesi gelen kartlar");
  $("#yeni").onclick = () => kartOturumu(y.slice(0, yeniAlinabilir), "Yeni kartlar", true);
  $("#karisik").onclick = () => kartOturumu(karistir(kartlarHepsi(filtre)).slice(0, 20), "Karışık kartlar", false, true);
}
function kartOturumu(liste, baslik, yeni = false, serbest = false, secenek = {}) {
  if (!liste.length) return bildir("Kart yok.");
  let i = 0; const g = ana();
  const say = [0, 0, 0, 0];
  let takvimli = 0;   // takvime gerçekten yazılan değerlendirme sayısı (aynı gün ikinci kez sayılmaz)
  // 6.5: açık kart yüzü uygulama değişince / döndürmede geri gelsin (yalnızca bu tarayıcıda, ilerlemeye yazılmaz)
  const YUZ = "strategum_kart_yuz";
  const yuzKaydet = (cevrik) => { try { localStorage.setItem(YUZ, JSON.stringify({ id: liste[i]?.id, cevrik, t: Date.now() })); } catch (e) { /* yok */ } };
  const yuzOku = () => { try { const y = JSON.parse(localStorage.getItem(YUZ) || "null"); return y && Date.now() - y.t < 6 * 3600e3 ? y : null; } catch (e) { return null; } };
  const tus = (e) => {
    if (e.target.closest && e.target.closest("input, textarea, select")) return;
    if (e.repeat) return;   // basılı tutulan tuş ikinci kez çevirmesin / puanlamasın
    if (e.key === " " || e.key === "Enter") { e.preventDefault(); if ($(".flash")) { $(".flash").classList.add("cevrik"); yuzKaydet(true); dugmeler(); } }
    if (e.key === "ArrowRight") { e.preventDefault(); gec(1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); gec(-1); }
    const n = "1234".indexOf(e.key); if (n >= 0 && $(".flash.cevrik")) degerlendir(n);
  };
  document.addEventListener("keydown", tus);
  aktifTemizle = () => document.removeEventListener("keydown", tus);
  function ciz() {
    if (i >= liste.length) {
      aktifTemizle(); aktifTemizle = null;
      try { localStorage.removeItem(YUZ); } catch (e) { /* yok */ }
      const kalanVade = serbest ? 0 : vadeli().length;
      const deneme = say.reduce((a, b) => a + b, 0);
      g.innerHTML = `<div class="sinav"><div class="kart" style="text-align:center;padding:34px"><h2>Tur bitti</h2>
        <p>${deneme} değerlendirme · tekrar ${say[0]} · zor ${say[1]} · iyi ${say[2]} · kolay ${say[3]}</p>
        ${serbest ? `<p class="soluk kucuk">Serbest tur: takvime yazılmadı.</p>` : `<p class="soluk kucuk">Takvime yazılan: <b>${takvimli}</b> · genel listede hâlâ vadesi gelen: <b>${kalanVade}</b> kart</p>`}
        <div class="satir" style="justify-content:center">${secenek.tur ? `<a class="dugme ana" href="#/">Bugün’e dön</a><a class="dugme" href="#/kartlar">Kart sayfası</a>` : `<a class="dugme ana" href="#/kartlar">Kart sayfası</a><a class="dugme" href="#/">Bugün</a>`}</div></div></div>`;
      yanCiz(); return;
    }
    const x = liste[i]; const k = D.kitaplar[x.m.kitap];
    g.innerHTML = `<div class="sinav" style="--kitap:${k.renk}">
      <div class="satir" style="margin-bottom:12px"><b>${esc(baslik)}</b><span class="ara-bosluk"></span><span class="soluk">${i + 1} / ${liste.length}</span><a class="dugme kucuk" href="#/kartlar">Bitir</a></div>
      <div class="flash"><div class="flash-ic">
        <div class="flash-yuz"><small data-icerik>${esc(kitapAd(x.m.kitap))} · ${esc(x.m.baslik)}</small><span data-icerik>${esc(x.k.on)}</span></div>
        <div class="flash-yuz arka"><small>Cevap</small><span data-icerik>${esc(x.k.arka)}</span></div></div></div>
      <div class="degerlendir" id="deg"><button class="dugme ana" id="cevir">Cevabı göster<span class="klavye-ipucu"> (boşluk)</span></button></div>
      <div class="kart-gezinti">
        <button class="dugme kucuk" id="k-onceki" ${i > 0 ? "" : "disabled"}>‹ Önceki</button>
        <span class="soluk kucuk">${serbest ? "Kartı çevir, sonra Sonraki ya da bir değerlendirme ile geç." : "Cevabı görünce nasıl bildiğini seç; seçim seni sonraki karta geçirir. Önceki / Sonraki değerlendirmeden gezer."}</span>
        <button class="dugme kucuk" id="k-sonraki">${i < liste.length - 1 ? "Sonraki ›" : "Bitir ›"}</button>
      </div></div>`;
    $(".flash").onclick = () => { const f = $(".flash"); f.classList.toggle("cevrik"); yuzKaydet(f.classList.contains("cevrik")); if (f.classList.contains("cevrik")) dugmeler(); };
    $("#cevir").onclick = (e) => { e.stopPropagation(); $(".flash").classList.add("cevrik"); yuzKaydet(true); dugmeler(); };
    const y = yuzOku(); if (y && y.id === x.id && y.cevrik) { $(".flash").classList.add("cevrik"); dugmeler(); }
    if (secenek.tur) { const k = $(".sinav .satir .soluk"); if (k) k.textContent = `${i + 1} / ${liste.length} · turda kalan ${liste.length - i}`; }
    $("#k-onceki").onclick = () => gec(-1);
    $("#k-sonraki").onclick = () => gec(1);
  }
  function gec(d) {   // değerlendirmeden önceki/sonraki karta geç
    const j = i + d;
    if (j < 0) return;
    i = Math.min(j, liste.length); ciz();
  }
  function dugmeler() {
    if ($("#deg [data-q]")) return;
    $("#deg").innerHTML = ["Tekrar", "Zor", "İyi", "Kolay"].map((t, n) => `<button class="dugme ${n === 2 ? "ana" : ""}" data-q="${n}"><span class="klavye-ipucu">${n + 1} · </span>${t} ›</button>`).join("");
    $("#deg").querySelectorAll("[data-q]").forEach((b) => b.onclick = (e) => { e.stopPropagation(); degerlendir(+b.dataset.q); });
  }
  function degerlendir(n) {
    const x = liste[i]; say[n]++;
    if (!serbest) { const yeniMi = !P.kartlar[x.id]; const yazildi = kartDegerlendir(x.id, n); if (yazildi === true || yazildi === undefined) takvimli++; if (yeniMi && P.kartlar[x.id]) P.kartlar[x.id].ilk = bugun(); }
    else xpEkle(1);
    try { localStorage.removeItem(YUZ); } catch (e) { /* yok */ }
    if (n === 0 && !serbest) liste.push(x);  // "tekrar" kartı tur sonunda yeniden gelir
    i++; ciz();
  }
  ciz();
}
function eslesmeOyunu(ks) {
  ks = ks.filter((x) => x.k.on.length < 120 && x.k.arka.length < 160);
  if (ks.length < 6) return bildir("Eşleştirme için yeterli kart yok.");
  const tur = karistir(ks).slice(0, 6);
  const sol = karistir(tur.map((x, i) => ({ i, t: x.k.on }))), sag = karistir(tur.map((x, i) => ({ i, t: x.k.arka })));
  let secili = null, tamam = 0, hata = 0; const bas = Date.now();
  const g = ana();
  g.innerHTML = `<div class="sinav"><div class="satir" style="margin-bottom:14px"><h2>Eşleştirme</h2><span class="ara-bosluk"></span><span class="soluk" id="esd">0 / 6</span><a class="dugme kucuk" href="#/test">Bitir</a></div>
    <p class="soluk">Soldan bir kart, sağdan anlamını seç.</p>
    <div class="eslesme">${[0, 1, 2, 3, 4, 5].map((r) => `<button data-y="l" data-i="${sol[r].i}">${esc(sol[r].t)}</button><button data-y="r" data-i="${sag[r].i}">${esc(sag[r].t)}</button>`).join("")}</div></div>`;
  g.querySelectorAll(".eslesme button").forEach((b) => b.onclick = () => {
    if (b.classList.contains("tamam")) return;
    if (!secili || secili.dataset.y === b.dataset.y) { secili?.classList.remove("secili"); secili = b; b.classList.add("secili"); return; }
    if (secili.dataset.i === b.dataset.i) {
      secili.classList.remove("secili"); secili.classList.add("tamam"); b.classList.add("tamam"); tamam++; xpEkle(2);
      $("#esd").textContent = `${tamam} / 6`;
      if (tamam === 6) {
        const sn = Math.round((Date.now() - bas) / 1000);
        setTimeout(() => { bildir(`Bitti: ${sn} sn, ${hata} hata`); eslesmeOyunu(ks); }, 600);
        if (hata === 0) rozet("Hatasız eşleştirme");
      }
    } else {
      hata++; const a = secili; a.classList.add("hata"); b.classList.add("hata");
      setTimeout(() => { a.classList.remove("hata", "secili"); b.classList.remove("hata"); }, 500);
    }
    secili = null;
  });
}
function dogruYanlis(ks) {
  if (ks.length < 4) return bildir("Yeterli kart yok.");
  // kart arkalarını aynı modülden karıştırarak sahte ifadeler üret
  const ogeler = karistir(ks).slice(0, 20).map((x) => {
    const ayni = ks.filter((y) => y.m.id === x.m.id && y.id !== x.id);
    const sahte = Math.random() < .5 && ayni.length;
    const arka = sahte ? karistir(ayni)[0].k.arka : x.k.arka;
    return { tip: "dy", m: x.m, qid: x.id + ":dy", q: { soru: `“${x.k.on}” → ${arka}`, secenekler: ["Doğru eşleşme", "Yanlış eşleşme"], dogru: sahte ? 1 : 0, aciklama: sahte ? `Doğrusu: ${x.k.arka}` : "Evet, bu kartın cevabı bu." } };
  });
  oturumBaslat({ baslik: "Doğru mu, yanlış mı?", ogeler, mod: "normal" });
}

/* ---------------- ATLAS ---------------- */
function sayfaAtlas() {
  const sec = sayfaAtlas.kitap ?? "";
  const ogeler = [];
  for (const m of D.moduller) {
    if (sec && m.kitap !== sec) continue;
    m.dersler.forEach((d) => d.gorseller.forEach((y) => ogeler.push({ y, d, m })));
  }
  ana().innerHTML = `<div class="ust"><div><h1>Görsel atlas</h1><p class="soluk">Kitaplardaki tüm resimler, ait oldukları dersle birlikte. Resme tıkla, büyüt; dersin özeti altında görünür.</p></div>
    <div class="satir"><input type="search" id="atlas-ara" placeholder="Ders adıyla süz…"><select id="atlas-kitap"><option value="">Tüm kitaplar</option>${kitapSirali().map(([k, b]) => `<option value="${k}" ${k === sec ? "selected" : ""}>${esc(b.ad)}</option>`).join("")}</select></div></div>
  ${ogeler.length ? `<div class="atlas" id="atlas">${ogeler.map((o, i) => `<figure data-i="${i}" data-ara="${esc((o.d.baslik + " " + o.m.baslik).toLocaleLowerCase("tr"))}">${gorselHtml(o.y, o.d.baslik)}<figcaption>${esc(o.d.baslik)}<span>${esc(o.m.baslik)}</span></figcaption></figure>`).join("")}</div>`
    : `<div class="bos">Bu kitapta görsel yok.</div>`}`;
  $("#atlas-kitap").onchange = (e) => { sayfaAtlas.kitap = e.target.value; sayfaAtlas(); };
  { const q0 = new URLSearchParams(location.hash.split("?")[1] || "").get("q"); if (q0) { $("#atlas-ara").value = q0; setTimeout(() => $("#atlas-ara").dispatchEvent(new Event("input")), 0); } }
  $("#atlas-ara").oninput = (e) => {
    const t = e.target.value.toLocaleLowerCase("tr");
    ana().querySelectorAll("#atlas figure").forEach((f) => f.hidden = t && !f.dataset.ara.includes(t));
  };
  ana().querySelectorAll("#atlas figure").forEach((f) => f.onclick = () => {
    const gorunen = [...ana().querySelectorAll("#atlas figure:not([hidden])")].map((x) => +x.dataset.i);
    const liste = gorunen.map((i) => { const o = ogeler[i]; return { yol: o.y, baslik: `${o.d.baslik} — ${o.m.baslik}`, alt: `${esc(o.d.metin)} <a href="#/modul/${o.m.id}/ogren" style="color:var(--sinyal)" onclick="document.getElementById('isik-kutusu').hidden=true">Derse git</a>` }; });
    isikKutusu(liste, gorunen.indexOf(+f.dataset.i));
  });
}

/* ---------------- ARA ---------------- */
/* 6.5 (J2): arama Türkçe harf ve aksan katlamalı ("temel cizgi" = "temel çizgi", İ/i, I/ı), başlık eşleşmeleri öne çıkar,
   vurgu özgün metindeki doğru harflere düşer; dönüşte sorgu, seçili satır ve kaydırma geri gelir. */
let ARA_DIZIN = null;
function araKatla(s) { return window.KABUK ? KABUK.katla(s) : String(s || "").toLocaleLowerCase("tr"); }
function araKarakterKatla(c) { if (/\s/.test(c)) return " "; return araKatla(c); }
function araDizin() {
  if (ARA_DIZIN) return ARA_DIZIN;
  ARA_DIZIN = [];
  for (const m of D.moduller) {
    m.dersler.forEach((d, i) => ARA_DIZIN.push({ m, tur: "Ders", b: d.baslik, x: d.metin, ders: i, kb: araKatla(d.baslik), kx: araKatla(d.metin + " " + (d.noktalar || []).join(" ")) }));
    m.puf.forEach((p) => ARA_DIZIN.push({ m, tur: "Püf", b: "", x: p, kb: "", kx: araKatla(p) }));
    m.kartlar.forEach((k) => ARA_DIZIN.push({ m, tur: "Kart", b: k.on, x: k.arka, kb: araKatla(k.on), kx: araKatla(k.arka) }));
  }
  return ARA_DIZIN;
}
function araIsaretle(metin, q) {   // katlanmış eşleşmeyi özgün metindeki karakter aralığına taşır
  if (!q) return esc(metin);
  let f = ""; const harita = [];
  for (let i = 0; i < metin.length; i++) { const k = araKarakterKatla(metin[i]); for (let n = 0; n < k.length; n++) harita.push(i); f += k; }
  const parcalar = []; let son = 0, bas = f.indexOf(q);
  while (bas >= 0 && q.length) {
    const a = harita[bas], z = (harita[bas + q.length - 1] ?? metin.length - 1) + 1;
    if (a >= son) { parcalar.push(esc(metin.slice(son, a)), `<mark>${esc(metin.slice(a, z))}</mark>`); son = z; }
    bas = f.indexOf(q, bas + q.length);
  }
  parcalar.push(esc(metin.slice(son)));
  return parcalar.join("");
}
function sayfaAra() {
  ana().innerHTML = `<div class="ust"><div><h1>Ara</h1><p class="soluk">Derslerde, püf noktalarında ve kartlarda ara. Örnek: “burun”, “tokalaşma”, “yalan”.</p></div></div>
    <input type="search" id="ara" placeholder="Bir hareket ya da kavram yaz…" style="width:100%;font-size:1.1rem;padding:12px 14px" autofocus>
    <div id="sonuclar"></div>`;
  const kutu = $("#ara");
  kutu.value = sayfaAra.son || "";
  const calis = () => {
    const q = araKatla(kutu.value); if (sayfaAra.son !== kutu.value) sayfaAra.secili = null; sayfaAra.son = kutu.value;
    if (q.length < 2) { $("#sonuclar").innerHTML = ""; return; }
    const s = [];
    for (const r of araDizin()) {
      const puan = r.kb === q ? 100 : r.kb.includes(q) ? 50 : r.kx.includes(q) ? 10 : 0;
      if (puan) s.push({ r, puan });
    }
    s.sort((a, b) => b.puan - a.puan);   // kararlı sıralama: aynı puanda kitap sırası korunur
    $("#sonuclar").innerHTML = `<p class="soluk">${s.length} sonuç</p>` + s.slice(0, 150).map(({ r }, i) => `<div class="ara-sonuc">
      <div class="soluk kucuk">${r.tur} · ${esc(D.kitaplar[r.m.kitap].ad)} · <a data-i="${i}" href="#/modul/${r.m.id}/${r.tur === "Püf" ? "puf" : r.tur === "Kart" ? "kartlar" : "ogren"}${r.tur === "Ders" ? `?ders=${r.ders}` : ""}">${esc(r.m.baslik)}</a></div>
      ${r.b ? `<b>${araIsaretle(r.b, q)}</b><br>` : ""}<span>${araIsaretle(r.x, q)}</span></div>`).join("");
    $("#sonuclar").querySelectorAll("a[data-i]").forEach((a) => a.addEventListener("click", () => { sayfaAra.secili = +a.dataset.i; sayfaAra.kaydirma = window.scrollY; }));
  };
  kutu.oninput = calis; calis();
  if (sayfaAra.secili != null) {   // dönüş: aynı sorgu, aynı satır, aynı kaydırma
    const a = $(`#sonuclar a[data-i="${sayfaAra.secili}"]`);
    requestAnimationFrame(() => { window.scrollTo(0, sayfaAra.kaydirma || 0); if (a) a.focus({ preventScroll: true }); });
  } else kutu.focus();
}

/* ---------------- İSTATİSTİK ---------------- */
function sayfaIstatistik() {
  const gunler = [...Array(21)].map((_, i) => gunEkle(i - 20));
  const max = Math.max(10, ...gunler.map((g) => P.gunler[g] || 0));
  const satirlar = D.moduller.map((m) => {
    let d = 0, y = 0;
    for (const [qid, s] of Object.entries(P.sorular)) if (qid.startsWith(m.id + ":")) { d += s.d; y += s.y; }
    return { m, d, y, isabet: d + y ? Math.round(d / (d + y) * 100) : null };
  });
  // 6.5 (S10): örnek büyüklüğü olmadan yüzde sıralanmaz. "Zayıf" sıralaması Wilson üst sınırına göre: az veriyle düşük görünen
  // modül (ör. 0/1) kalıcı zayıflık sayılmaz, çok veriyle düşük kalan öne çıkar;
  // 5 cevaptan azı "az veri" olarak ayrı sayılır; her satır arkasındaki soru kayıtlarına açılır.
  const ESIK = 5;
  const wilson = (d, n) => { if (!n) return 0; const z = 1.96, p = d / n; return (p + z * z / (2 * n) + z * Math.sqrt((p * (1 - p) + z * z / (4 * n)) / n)) / (1 + z * z / n); };
  const yeterli = satirlar.filter((r) => r.isabet !== null && r.d + r.y >= ESIK);
  const azVeri = satirlar.filter((r) => r.isabet !== null && r.d + r.y < ESIK).length;
  const zayif = yeterli.map((r) => ({ ...r, w: wilson(r.d, r.d + r.y) })).sort((a, b) => a.w - b.w).slice(0, 6);
  const kayitlar = (m) => Object.entries(P.sorular).filter(([qid]) => qid.startsWith(m.id + ":")).sort((a, b) => (a[1].d / (a[1].d + a[1].y || 1)) - (b[1].d / (b[1].d + b[1].y || 1))).slice(0, 10)
    .map(([qid, k]) => { const [, ek] = qid.split(":"); const i = +ek.slice(1); const q = ek[0] === "s" ? m.sorular[i] : ek[0] === "c" ? m.senaryolar[i] : ek[0] === "g" ? m.gorsel_sorular[i] : null;
      return `<li><span class="mono">${k.d}/${k.d + k.y}</span> <span data-icerik>${esc(((q && (q.soru || q.durum || q.metin)) || qid).slice(0, 110))}</span>${k.hata ? ' <span class="etiket kotu" style="font-size:.7rem">Hatalarım’da</span>' : ""}</li>`; }).join("");
  ana().innerHTML = `<div class="ust"><div><h1>İlerleme</h1><p class="soluk">Seviye: ${seviye().ad} · ${P.xp} XP · en uzun seri ${P.seri.en_uzun || 0} gün</p></div></div>
  <div class="izgara iki">
    <div class="kart"><h3>Son 21 gün (XP)</h3><div class="cubuk-grafik" style="margin-bottom:26px" role="list" aria-label="Son 21 günün XP değerleri">${gunler.map((g, i) => `<div role="listitem" tabindex="0" style="height:${(P.gunler[g] || 0) / max * 100}%" title="${g}: ${P.gunler[g] || 0} XP" aria-label="${g}: ${P.gunler[g] == null ? "kayıt yok" : P.gunler[g] + " XP"}" data-deger="${g.slice(5)} · ${P.gunler[g] || 0} XP">${i % 5 === 0 || i === 20 ? `<span>${g.slice(5)}</span>` : ""}</div>`).join("")}</div>
      <p class="soluk kucuk" style="margin:0">Günlük hedef ${P.ayarlar.gunluk_hedef} XP · hedefe ulaşılan gün: ${gunler.filter((g) => (P.gunler[g] || 0) >= P.ayarlar.gunluk_hedef).length}/21. Bir çubuğa dokun ya da odaklan: tarih ve değer görünür.</p>
      <details style="margin-top:6px"><summary class="kucuk" style="cursor:pointer">Değer tablosu</summary><table class="tablo"><thead><tr><th>Tarih</th><th>XP</th></tr></thead><tbody>${gunler.slice().reverse().map((g) => `<tr><td class="mono">${g}</td><td class="mono">${P.gunler[g] == null ? "kayıt yok" : P.gunler[g]}</td></tr>`).join("")}</tbody></table></details></div>
    <div class="kart"><h3>Desteğe ihtiyacı olan modüller</h3>
      <p class="soluk kucuk" style="margin:0 0 8px">İsabet = doğru cevap ÷ tüm cevaplar (ilk deneme ve tekrarlar dahil, tüm zamanlar). Yalnız en az ${ESIK} cevabı olan modüller sıralanır; sıralama örnek büyüklüğünü hesaba katar.${azVeri ? ` ${azVeri} modülde ${ESIK}'ten az cevap var: henüz yorum için az veri.` : ""}</p>
      ${zayif.length ? zayif.map((r) => `<details class="zayif-satir"><summary><a href="#/modul/${r.m.id}/test">${esc(r.m.baslik)}</a> <span class="soluk kucuk" data-icerik>· ${esc(kitapAd(r.m.kitap))}</span><span class="ara-bosluk"></span><b class="mono">%${r.isabet}</b> <span class="soluk kucuk mono">${r.d}/${r.d + r.y} cevap</span></summary><ul class="kucuk">${kayitlar(r.m)}</ul></details>`).join("") : `<p class="soluk">Sıralama için yeterli veri yok (en az ${ESIK} cevaplı modül gerekir).</p>`}</div></div>
  </div>
  <div class="bolum-blok"><h2>Rozetler</h2></div>
  <div class="kart">${P.rozetler.length ? `<div class="etiketler" style="justify-content:flex-start">${P.rozetler.map((r) => `<span class="etiket iyi">🏅 ${esc(r)}</span>`).join("")}</div>` : '<span class="soluk">Henüz rozet yok. Bir modül testinde %100, ustalık sınavı, hatasız eşleştirme…</span>'}</div>
  ${kitapSirali().map(([kid, k]) => `<div class="bolum-blok"><h2 data-icerik>${esc(kitapAd(kid))}</h2><span class="soluk">%${kitapYuzde(kid)}</span></div>
    <div class="kart" style="padding:6px 14px;overflow-x:auto"><table class="tablo"><thead><tr><th>Modül</th><th>Ders</th><th>Test</th><th>Görsel</th><th>Senaryo</th><th>İsabet</th></tr></thead><tbody>
    ${satirlar.filter((r) => r.m.kitap === kid).map((r) => { const p = mp(r.m.id); return `<tr><td><a href="#/modul/${r.m.id}/ogren">${esc(r.m.baslik)}</a></td>
      <td>${p.okunan.length}/${r.m.dersler.length}</td><td>${p.test_sayi ? `%${p.test}` : "—"}</td><td>${r.m.gorsel_sorular.length ? (p.gorsel ? `%${p.gorsel}` : "—") : ""}</td>
      <td>${p.senaryo ? `%${p.senaryo}` : "—"}</td><td>${r.isabet !== null ? `%${r.isabet}` : "—"}</td></tr>`; }).join("")}</tbody></table></div>`).join("")}
  <div class="bolum-blok"><h2>Son testler</h2></div>
  <div class="kart" style="padding:6px 14px">${P.gecmis.length ? `<table class="tablo"><tbody>${P.gecmis.slice(-15).reverse().map((h) => `<tr><td data-icerik>${esc(h.baslik)}</td><td>${h.d}/${h.n}</td><td class="soluk">${new Date(h.t).toLocaleString("tr-TR")}</td></tr>`).join("")}</tbody></table>` : '<p class="soluk">Henüz test yok.</p>'}</div>`;
}

/* ---------------- AYARLAR ---------------- */
function temaUygula() {
  document.documentElement.dataset.tema = P.ayarlar.tema;
  document.documentElement.style.setProperty("--yazi", P.ayarlar.yazi + "px");
}
function sayfaAyarlar() {
  const a = P.ayarlar;
  ana().innerHTML = `<div class="ust"><div><h1>Ayarlar</h1></div></div>
  <div class="kart" style="max-width:760px">
    <div class="form-satir"><b>Sıralı mod (isteğe bağlı)</b><label class="satir"><input type="checkbox" id="sirali" ${a.sirali ? "checked" : ""}> Bir modülün testini geçmeden sonrakini kilitle. Kapalıyken testler tamamen isteğe bağlıdır; açıkken de kilitli modüle iki kez dokunup testi atlayabilirsin.</label></div>
    <div class="form-satir"><b>Geçme barajı</b><label class="satir"><input type="range" id="baraj" min="50" max="95" step="5" value="${a.baraj}"> <span id="baraj-d">%${a.baraj}</span></label></div>
    <div class="form-satir"><b>Günlük hedef</b><label class="satir"><input type="number" id="hedef" min="10" max="1000" step="10" value="${a.gunluk_hedef}" style="width:100px"> XP</label></div>
    <div class="form-satir"><b>Yeni kart / gün</b><label class="satir"><input type="number" id="yenik" min="5" max="200" step="5" value="${a.yeni_kart}" style="width:100px"></label></div>
    <div class="form-satir"><b>Tema</b><div class="secim-grup" id="tema"><button data-v="koyu" class="${a.tema === "koyu" ? "aktif" : ""}">Koyu</button><button data-v="acik" class="${a.tema === "acik" ? "aktif" : ""}">Açık</button></div></div>
    <div class="form-satir"><b>Yazı boyutu</b><label class="satir"><input type="range" id="yazi" min="14" max="21" value="${a.yazi}"> <span id="yazi-d">${a.yazi}px</span></label></div>
  </div>
  <div class="kart" style="max-width:760px;margin-top:16px"><h3>✦ Yapay zekâ asistanı</h3>
    <p class="soluk kucuk">Okurken sağ alttaki <b>✦ Sor</b> düğmesiyle ya da bir metni seçip <b>✦ Sor</b> diyerek soru sorabilirsin. Asistan bütün kitapların tam metninde arar, gerekirse webe bakar ve kaynak gösterir. Kendi Anthropic API anahtarınla çalışır.</p>
    <button class="dugme" id="ai-ayar-ac">Asistan ayarlarını aç</button></div>
  <div class="kart" style="max-width:760px;margin-top:16px"><h3>Veri</h3>
    <p class="soluk kucuk">İlerlemen uygulama klasöründe <b>veri/ilerleme.json</b> dosyasında; her gün otomatik yedek alınır (veri/yedek_GGAAYY.json).</p>
    <div class="satir"><button class="dugme" id="disa">İlerlemeyi indir</button><label class="dugme">İlerleme yükle<input type="file" id="ice" accept=".json" hidden></label><span class="ara-bosluk"></span><button class="dugme" id="sifirla" style="color:var(--yanlis)">Tüm ilerlemeyi sıfırla</button></div></div>
  <div class="kart" style="max-width:760px;margin-top:16px"><h3>Uygulamayı kapat</h3>
    <p class="soluk kucuk">Uygulama arka planda küçük bir yerel sunucu olarak çalışır. Pencereyi kapatmak yeterli; sunucuyu da tamamen durdurmak istersen bu düğmeyi kullan. Masaüstündeki simgeyle yeniden açılır.</p>
    <button class="dugme" id="kapat">Uygulamayı tamamen kapat</button></div>`;
  const kay = () => { kaydet(); temaUygula(); yanCiz(); };
  $("#sirali").onchange = (e) => { a.sirali = e.target.checked; kay(); };
  $("#baraj").oninput = (e) => { a.baraj = +e.target.value; $("#baraj-d").textContent = "%" + a.baraj; kay(); };
  $("#hedef").onchange = (e) => { a.gunluk_hedef = Math.max(10, +e.target.value || 60); kay(); };
  $("#yenik").onchange = (e) => { a.yeni_kart = Math.max(5, +e.target.value || 20); kay(); };
  $("#yazi").oninput = (e) => { a.yazi = +e.target.value; $("#yazi-d").textContent = a.yazi + "px"; kay(); };
  if ($("#ai-ayar-ac")) $("#ai-ayar-ac").onclick = () => window.asistanAyar && asistanAyar();
  $("#tema").onclick = (e) => { const b = e.target.closest("button"); if (b) { a.tema = b.dataset.v; kay(); sayfaAyarlar(); } };
  $("#disa").onclick = () => { const u = URL.createObjectURL(new Blob([JSON.stringify(P, null, 1)], { type: "application/json" })); const l = document.createElement("a"); l.href = u; l.download = "akademi_ilerleme.json"; l.click(); };
  $("#ice").onchange = async (e) => {
    try { const v = JSON.parse(await e.target.files[0].text()); if (!v.ayarlar) throw 0; P = Object.assign(bosIlerleme(), v); kaydet(true); temaUygula(); yanCiz(); bildir("İlerleme yüklendi"); }
    catch { bildir("Bu dosya bir ilerleme dosyası değil."); }
  };
  $("#kapat").onclick = async () => { kaydet(true); await new Promise((r) => setTimeout(r, 300)); try { await fetch("/api/kapat", { method: "POST", headers: { "X-Strategum": "1" } }); } catch (e) { /* kapandı */ } ana().innerHTML = '<div class="bos"><h2>Uygulama kapatıldı</h2><p>Bu pencereyi kapatabilirsin. Yeniden açmak için masaüstündeki Strategum simgesine tıkla.</p></div>'; };
  $("#sifirla").onclick = () => { if (confirm("Tüm ilerleme silinsin mi? (Günlük yedekler klasörde kalır.)")) { P = bosIlerleme(); kaydet(true); temaUygula(); yanCiz(); sayfaAyarlar(); bildir("Sıfırlandı"); } };
}

/* ---------------- başlat ---------------- */
async function baslat() {
  try {
    const [ic, il] = await Promise.all([fetch("/api/icerik").then((r) => r.json()), fetch("/api/ilerleme").then(ilerlemeOkuYanit)]);
    D = ic;
    const bos = bosIlerleme();
    P = il && il.surum === 3 ? { ...bos, ...il, ayarlar: { ...bos.ayarlar, ...(il.ayarlar || {}) } } : bos;
  } catch (e) {
    ana().innerHTML = `<div class="bos"><h2>Sunucuya ulaşılamadı</h2><p>Uygulamayı baslat.bat ile (ya da <b>python main.py</b>) başlat; siyah konsol penceresi açık kalmalı.</p></div>`;
    return;
  }
  if (!P.ayarlar.sirali_v2) { P.ayarlar.sirali = false; P.ayarlar.sirali_v2 = 1; }
  D.moduller.forEach((m) => MOD[m.id] = m);
  temaUygula(); yanCiz();
  window.addEventListener("hashchange", yonlendir);
  $("#menu-dugme").onclick = () => document.body.classList.toggle("menu-acik");
  balonKur();
  yonlendir();
  surumIzle();
}

/* Uygulama güncellenince açık pencere kendini yeniler */
function surumIzle() {
  const yuklu = window.AKADEMI_SURUM;
  if (!yuklu || yuklu.includes("{")) return;
  setInterval(async () => {
    try {
      const r = await fetch("/api/saglik", { cache: "no-store" });
      const b = await r.json();
      if (b.surum && b.surum !== yuklu) {
        kaydet(true);
        setTimeout(() => location.replace("/?v=" + b.surum + location.hash), 400);
      }
    } catch (e) { /* sunucu yeniden başlıyor */ }
  }, 15000);
}
/* baslat() → sayfalar.js sonunda çağrılır */
window.addEventListener("dil-degisti", () => { ARA_DIZIN = null; });   // içerik dili değişince arama dizini yeniden kurulur
