/* Strategum v6 — yeni ve yenilenmiş sayfalar: Bugün, Kütüphane, Öğrenme yolları, Kitap, Arşiv, Test merkezi (kitap seçici),
   Ayarlar; içerik dili (TR/EN/iki dilli) uygulaması. app.js'teki aynı adlı işlevlerin yerine geçer. */

/* ---------------- kitap bilgileri ---------------- */
const KONULAR = [
  ["gozlem", "Gözlem ve beden dili", ["beden", "etkili", "xray", "ekmanyuz", "ekmanduygu", "nlp"]],
  ["iletisim", "İletişim ve karizma", ["cues", "konus", "karizma", "ses", "casanova", "mesaj"]],
  ["muzakere", "Müzakere ve ikna", ["voss", "cialdini", "yes"]],
  ["psikoloji", "Psikoloji ve karar", ["kahneman", "karanlik"]],
  ["ozguven", "Sosyal özgüven", ["kaygi", "antiaa", "jeffers", "models", "simdi"]],
  ["strateji", "Strateji ve kur literatürü", ["greene", "pandora", "usx", "noble", "natural", "daygame"]],
];
const KAYNAK_DIL = { etkili: "TR", nlp: "TR/EN" };
function kitapKonu(kid) { const k = KONULAR.find((x) => x[2].includes(kid)); return k ? [k[0], k[1]] : ["diger", "Diğer"]; }
function kitapAd(kid) { const k = D?.kitaplar[kid]; if (!k) return kid; return window.DIL?.arayuz() === "en" && k.en?.ad ? k.en.ad : k.ad; }
function kitapAciklama(kid) { const k = D.kitaplar[kid]; return window.DIL?.arayuz() === "en" && k.en?.aciklama ? k.en.aciklama : k.aciklama; }
function kitapSayilar(kid) {
  const l = kitapMod(kid); const t = (a) => l.reduce((s, m) => s + m[a].length, 0);
  return { modul: l.length, ders: t("dersler"), soru: t("sorular"), senaryo: t("senaryolar"), kart: t("kartlar"), gorsel: t("gorsel_sorular"), puf: t("puf") };
}
const favoriler = () => (P.favori_kitaplar ||= []);
function kitapDurum(kid) {
  const y = kitapYuzde(kid);
  const basladi = kitapMod(kid).some((m) => mp(m.id).okunan.length || mp(m.id).test_sayi);
  return y >= 95 ? "bitti" : basladi ? "suruyor" : "yeni";
}

/* ---------------- içerik dili ---------------- */
const EN = {};
let enDurum = "yok"; // yok | yukleniyor | hazir
function enYukle() {
  if (enDurum === "hazir") return Promise.resolve();
  if (window.ICERIK_EN) { Object.assign(EN, window.ICERIK_EN); enDurum = "hazir"; return Promise.resolve(); }
  if (window.ANDROID) return new Promise((ok) => { const sc = document.createElement("script"); sc.src = "icerik_en.js"; sc.onload = sc.onerror = () => { Object.assign(EN, window.ICERIK_EN || {}); enDurum = "hazir"; ok(); }; document.head.appendChild(sc); });
  enDurum = "yukleniyor";
  return fetch("/api/icerik_en").then((r) => r.json()).then((v) => { Object.assign(EN, v || {}); }).catch(() => {}).finally(() => { enDurum = "hazir"; });
}
function trYakala(m) {
  return {
    baslik: m.baslik, alt: m.alt, ozet: m.ozet, bolum: m.bolum,
    dersler: m.dersler.map((d) => ({ baslik: d.baslik, metin: d.metin, noktalar: (d.noktalar || []).slice() })),
    puf: m.puf.slice(),
    senaryolar: m.senaryolar.map((s) => ({ durum: s.durum, soru: s.soru, secenekler: s.secenekler.slice(), aciklama: s.aciklama })),
    sorular: m.sorular.map((s) => ({ soru: s.soru, secenekler: s.secenekler.slice(), aciklama: s.aciklama })),
    kartlar: m.kartlar.map((k) => ({ on: k.on, arka: k.arka })),
    gorsel_sorular: m.gorsel_sorular.map((g) => ({ soru: g.soru, secenekler: g.secenekler.slice(), aciklama: g.aciklama, _i: g._i })),
  };
}
function icerikDiliUygula() {
  const d = window.DIL ? DIL.get() : { ders: "tr", soru: "tr", aciklama: "tr" };
  for (const m of D.moduller) {
    if (!m._tr) m._tr = trYakala(m);
    const tr = m._tr, en = EN[m.id];
    m._en = !!en;
    const dersEn = en && d.ders !== "tr", soruEn = en && d.soru === "en", acEn = en && d.aciklama === "en";
    const L = (dil, a, b) => (dil ? b : a);
    m.baslik = L(dersEn, tr.baslik, en?.baslik); m.alt = L(dersEn, tr.alt, en?.alt); m.ozet = L(dersEn, tr.ozet, en?.ozet); m.bolum = L(dersEn, tr.bolum, en?.bolum);
    m.dersler.forEach((x, i) => {
      const e = en?.dersler?.[i]; const t0 = tr.dersler[i];
      if (dersEn && e) { x.baslik = e.baslik; x.metin = e.metin; x.noktalar = e.noktalar; x._ikinci = d.ders === "iki" ? t0 : null; }
      else { x.baslik = t0.baslik; x.metin = t0.metin; x.noktalar = t0.noktalar; x._ikinci = null; }
    });
    m.puf.forEach((_, i) => { m.puf[i] = dersEn && en.puf?.[i] ? en.puf[i] : tr.puf[i]; });
    m.kartlar.forEach((k, i) => { const e = en?.kartlar?.[i]; k.on = dersEn && e ? e.on : tr.kartlar[i].on; k.arka = dersEn && e ? e.arka : tr.kartlar[i].arka; });
    const soruUygula = (liste, trl, enl, durumVar) => liste.forEach((q, i) => {
      const e = enl ? enl[q._i ?? i] : null; const t0 = trl[i];
      q.soru = soruEn && e ? e.soru : t0.soru; q.secenekler = soruEn && e ? e.secenekler : t0.secenekler;
      if (durumVar) q.durum = soruEn && e ? e.durum : t0.durum;
      q.aciklama = acEn && e ? e.aciklama : t0.aciklama;
    });
    soruUygula(m.sorular, tr.sorular, en?.sorular, false);
    soruUygula(m.senaryolar, tr.senaryolar, en?.senaryolar, true);
    soruUygula(m.gorsel_sorular, tr.gorsel_sorular, en?.gorsel_sorular, false);
  }
}
function icerikDilEtiketi(m, tur) {
  const d = window.DIL ? DIL.get() : {};
  const istenen = tur === "soru" ? d.soru : d.ders;
  if (!istenen || istenen === "tr") return "";
  if (!m._en) return `<div class="dil-notu"><span class="etiket dil">TR</span><span>Bu modülün İngilizce sürümü henüz hazır değil; Türkçe gösteriliyor.</span></div>`;
  if (tur === "ders") return `<div class="dil-notu"><span class="etiket dil">EN</span><span>Türkçe derslerden üretilmiş çeviri (yayımlanmış bir çeviri değildir); alıntılar kitabın İngilizce aslından alınmıştır.</span></div>`;
  return "";
}
function dersGovdeHtml(d) {
  const tek = (metin, noktalar) => `<p class="metin" data-icerik>${esc(metin)}</p>${noktalar?.length ? `<ul class="noktalar" data-icerik>${noktalar.map((n) => `<li>${esc(n)}</li>`).join("")}</ul>` : ""}`;
  if (!d._ikinci) return tek(d.metin, d.noktalar);
  return `<div class="iki-dil"><div class="dil-sekme"><button class="aktif" data-dil-s="en">English</button><button data-dil-s="tr">Türkçe</button></div>
    <div class="dil-sutun aktif" lang="en" data-dil="en"><span class="etiket dil">EN</span>${tek(d.metin, d.noktalar)}</div>
    <div class="dil-sutun" lang="tr" data-dil="tr"><span class="etiket dil">TR</span><h3 data-icerik style="margin:6px 0 10px">${esc(d._ikinci.baslik)}</h3>${tek(d._ikinci.metin, d._ikinci.noktalar)}</div></div>`;
}
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-dil-s]"); if (!b) return;
  const kap = b.closest(".iki-dil");
  kap.querySelectorAll("[data-dil-s]").forEach((x) => x.classList.toggle("aktif", x === b));
  kap.querySelectorAll(".dil-sutun").forEach((s) => s.classList.toggle("aktif", s.dataset.dil === b.dataset.dilS));
});
window.addEventListener("dil-degisti", async (e) => {
  if (!D) return;
  const d = e.detail;
  if (d.ders !== "tr" || d.soru !== "tr" || d.aciklama !== "tr") await enYukle();
  icerikDiliUygula();
  if (!document.body.classList.contains("sinavda")) yonlendir();
});

/* ---------------- kilitli modül paneli ---------------- */
function kilitPaneli(a) {
  const mid = a.dataset.mid; const m = MOD[mid];
  const sonraki = a.nextElementSibling;
  if (sonraki?.classList.contains("kilit-panel")) { sonraki.remove(); return; }
  document.querySelectorAll(".kilit-panel").forEach((x) => x.remove());
  const l = kitapMod(m.kitap); const onceki = l[l.indexOf(m) - 1];
  const skor = onceki ? (mp(onceki.id).test || 0) : 0;
  const p = document.createElement("div"); p.className = "kilit-panel";
  p.innerHTML = `<b>Bu modül kilitli.</b> Sıralı mod açık: önceki modülün (<span data-icerik>${esc(onceki?.baslik || "")}</span>) testinde %${P.ayarlar.baraj} gerekiyor; en iyi skorun %${skor}.
    <div class="satir">${onceki ? `<a class="dugme kucuk ana" href="#/modul/${onceki.id}/test">Önceki modülün testine git</a>` : ""}
      <button class="dugme kucuk" data-ac>Testi atla ve bu modülü aç</button><button class="dugme kucuk hayalet" data-sirali>Sıralı modu kapat</button></div>`;
  a.after(p);
  p.querySelector("[data-ac]").onclick = () => { (P.atlanan ||= {})[mid] = 1; kaydet(); location.hash = `#/modul/${mid}/ogren`; };
  p.querySelector("[data-sirali]").onclick = () => { P.ayarlar.sirali = false; kaydet(); yonlendir(); bildir("Sıralı mod kapatıldı; tüm modüller açık."); };
}

/* ---------------- BUGÜN ---------------- */
const PLAN_PROFILLERI = [
  ["dengeli", "Dengeli Akademi", null],
  ["gozlem", "Gözlem Uzmanı", ["beden", "etkili", "xray", "ekmanyuz", "ekmanduygu", "nlp", "cues"]],
  ["strateji", "Stratejik Düşünür", ["greene", "kahneman", "voss"]],
  ["muzakere", "Müzakere Uzmanı", ["voss", "cialdini", "yes", "kahneman"]],
  ["iletisim", "İletişim Ustalığı", ["konus", "karizma", "cues", "ses", "casanova"]],
  ["ozguven", "Sosyal Özgüven", ["jeffers", "kaygi", "antiaa", "models", "simdi"]],
  ["psikoloji", "Bilişsel Psikoloji", ["kahneman"]],
  ["savunma", "Savunmacı İkna", ["cialdini", "yes", "karanlik"]],
  ["profesyonel", "Profesyonel İletişim", ["voss", "konus", "karizma", "cues", "ses"]],
  ["greene", "Robert Greene Çalışması", ["greene"]],
  ["ozel", "Özel", "ozel"],
];
function planKitaplari() {
  const pr = PLAN_PROFILLERI.find((x) => x[0] === (P.ayarlar.plan_profil || "dengeli")) || PLAN_PROFILLERI[0];
  if (pr[2] === "ozel") return (P.ayarlar.plan_kitaplar?.length ? P.ayarlar.plan_kitaplar : Object.keys(D.kitaplar));
  return pr[2] || Object.keys(D.kitaplar);
}
function siradakiModul(kitaplar) {
  // önce en son çalışılan kitapta devam, sonra profil sırası
  const sira = kitaplar.slice();
  if (P.son && MOD[P.son.mid] && sira.includes(MOD[P.son.mid].kitap)) { sira.splice(sira.indexOf(MOD[P.son.mid].kitap), 1); sira.unshift(MOD[P.son.mid].kitap); }
  for (const kid of sira) for (const m of kitapMod(kid)) if (modulAcik(m) && mp(m.id).okunan.length < m.dersler.length) return m;
  return null;
}
/* ---- 6.5 · Bugün: tek öneri, tur ile toplamın ayrımı ----
   Süreler kullanıcının hızıyla ölçeklenir: henüz yeterli gözlem yokken temkinli varsayılanlar kullanılır
   (Ayarlar → hiz). Kart turu kararlı bir kuyruktur: aynı gün yenileme, döndürme ya da dil değişimi sırayı bozmaz. */
const HIZ_VARSAYILAN = { kart: 20, gozlem: 60, uygulama: 90, zor: 60, hata: 40 };   // saniye / öğe
function hizSn(tur) { const h = P.ayarlar.hiz || {}; return +h[tur] > 0 ? +h[tur] : HIZ_VARSAYILAN[tur]; }
function vadeSirali() { return vadeli().sort((a, b) => (P.kartlar[a.id].sonraki < P.kartlar[b.id].sonraki ? -1 : P.kartlar[a.id].sonraki > P.kartlar[b.id].sonraki ? 1 : a.id < b.id ? -1 : 1)); }
/* Kartın bugünkü takvim değerlendirmesi yapıldı mı (kavram.js'teki son_deg koruması ile aynı ölçüt) */
function kartBugunDegerlendi(id) { const d = P.kartlar[id]; return !!d && d.son_deg === bugun(); }
function kartTuru(hedef) {
  const g = bugun(); const vade = vadeSirali(); const vadeIds = new Set(vade.map((x) => x.id));
  let t = P.gunluk_tur; let degisti = false;
  if (!t || t.tarih !== g) { t = P.gunluk_tur = { tarih: g, ids: [], ek: 0 }; degisti = true; }
  const n = Math.max(0, hedef + (t.ek || 0));
  const yapilan = t.ids.filter((id) => kartBugunDegerlendi(id));
  let bekleyen = t.ids.filter((id) => !kartBugunDegerlendi(id) && vadeIds.has(id));
  const eksik = n - yapilan.length - bekleyen.length;
  if (eksik > 0) { const ek = vade.filter((x) => !t.ids.includes(x.id)).slice(0, eksik).map((x) => x.id); bekleyen = bekleyen.concat(ek); }
  else if (eksik < 0) bekleyen = bekleyen.slice(0, Math.max(0, bekleyen.length + eksik));
  const yeni = yapilan.concat(bekleyen);
  if (yeni.join() !== t.ids.join()) { t.ids = yeni; degisti = true; }
  if (degisti) kaydet();
  return { tur: t.ids.length, yapilan: yapilan.length, kalan: bekleyen.length, bekleyen, toplam: vade.length, vadeDisi: vade.length - bekleyen.length };
}
function gunlukPlan() {
  const dk = P.ayarlar.plan_sure || 20;
  const kitaplar = planKitaplari();
  const adimlar = [];
  const vade = vadeli().length;
  const hataSay = Object.values(P.sorular).filter((s) => s.hata).length;
  const pay = (oran) => Math.max(2, Math.round(dk * oran));
  if (vade || (P.gunluk_tur && P.gunluk_tur.tarih === bugun() && P.gunluk_tur.ids.length)) adimlar.push({ tur: "kart", ad: "Tekrar: vadesi gelen kartlar", link: "#/kartlar/tur", dk: pay(.2) });
  const m = siradakiModul(kitaplar);
  if (m) adimlar.push({ tur: "ders", ad: "Yeni ilke: " + m.baslik, neden: `${kitapAd(m.kitap)} · ${mp(m.id).okunan.length}/${m.dersler.length} ders okundu. Seçili profildeki sıradaki modül.`, link: `#/modul/${m.id}/ogren`, dk: pay(.3), icerik: true, m });
  const okumaCozulen = Object.keys(P.sorular).filter((k) => k.startsWith("ok:")).length;
  adimlar.push({ tur: "gozlem", ad: "Gözlem: fotoğraf okuma soruları", neden: okumaCozulen ? `Şimdiye kadar ${okumaCozulen} gözlem sorusu çözdün; görsel dikkat düzenli pratikle gelişir.` : "Henüz gözlem testi çözmedin; kolay seviyeden başla.", link: "#/okuma", dk: pay(.15) });
  if (m && m.senaryolar.length) adimlar.push({ tur: "uygulama", ad: "Uygula: modülün senaryoları", neden: "Yeni öğrendiğin ilkeyi gerçek bir sahnede dene.", link: `#/modul/${m.id}/uygula`, dk: pay(.15) });
  else adimlar.push({ tur: "uygulama", ad: "Uygula: senaryo maratonu", neden: "Karışık kitaplardan gerçek hayat sahneleri.", link: "#/test?mod=senaryo", dk: pay(.15) });
  adimlar.push({ tur: "zor", ad: "Zor bir akıl yürütme turu", neden: "Yalnızca zorluk 3 sorular: küme okuma, ayırt etme, istisnalar.", link: "#/test?mod=zor", dk: pay(.1) });
  if (hataSay) adimlar.push({ tur: "hata", ad: "Hataları gözden geçir", link: "#/test?mod=hata", dk: pay(.1), toplam: hataSay });
  // dakikaları seçilen süreye ölçekle
  const top = adimlar.reduce((x, y) => x + y.dk, 0) || 1;
  adimlar.forEach((x) => { x.dk = Math.max(1, Math.round(x.dk * dk / top)); });
  // her adımın bu turdaki iş miktarı: süre ÷ öğe başına süre, uygun havuzla sınırlı
  for (const a of adimlar) {
    const adet = (tur) => Math.max(1, Math.floor(a.dk * 60 / hizSn(tur)));
    if (a.tur === "kart") {
      const k = kartTuru(adet("kart")); a.kart = k; a.adet = k.tur;
      a.neden = k.kalan ? `Bugün ${k.toplam} kartın tekrarı var. Bu turda ${k.tur} tanesini çalışacaksın${k.yapilan ? ` · ${k.yapilan} tamam, ${k.kalan} kaldı` : ""}.`
        : k.toplam ? `Bu turu bitirdin (${k.yapilan} kart). Genel listede ${k.toplam} kart daha bekliyor.` : `Bugünkü ${k.yapilan} kartın tamam; vadesi gelen kart kalmadı.`;
      a.bitti = !k.kalan;
      a.ad = k.kalan ? `Tekrar: ${k.tur} kart` : "Tekrar: bu tur tamam";
      a.adetYazi = `${k.toplam} karttan ${k.tur}’si · kart başına ${hizSn("kart")} sn`;
    } else if (a.tur === "gozlem") { a.adet = adet("gozlem"); a.adetYazi = `${a.adet} fotoğraf sorusu`; }
    else if (a.tur === "uygulama") { a.adet = adet("uygulama"); a.adetYazi = `${a.adet} senaryo`; }
    else if (a.tur === "zor") { a.adet = adet("zor"); a.adetYazi = `${a.adet} zor soru`; a.link = `#/test?mod=zor&adet=${a.adet}`; }
    else if (a.tur === "hata") { a.adet = Math.min(a.toplam, adet("hata")); a.neden = `${a.toplam} soru hata listende; bu turda ${a.adet} tanesi. İki kez üst üste doğru yapınca listeden düşer.`; a.adetYazi = `${a.toplam} hatadan ${a.adet}’i`; a.link = `#/test?mod=hata&adet=${a.adet}`; }
    else if (a.tur === "ders") { a.adetYazi = "Kaldığın ders"; }
  }
  return adimlar;
}
/* Tek öneri seçicisi: Bugün, Sade görünüm ve plan satırları aynı kararı kullanır.
   Öneri = planın bitmemiş ilk adımı (plan satırı ile ana düğme aynı kuyruğu açar). */
function bugunOnerisi(plan) {
  const a = plan.find((x) => !x.bitti);
  if (!a) return { baslik: "Bugünkü planı bitirdin", metin: "İyi bir durma noktası. İstersen bir tur daha çalışabilirsin.", dugme: "Bir tur kart daha", link: "#/kartlar/tur?ek=1", adim: null };
  const fiil = ({
    kart: () => [`${a.kart.kalan} kartla ${a.kart.yapilan ? "devam et" : "başla"} · yaklaşık ${Math.max(1, Math.round(a.kart.kalan * hizSn("kart") / 60))} dk`, `${a.kart.kalan} kartı çalış`],
    ders: () => [`${a.m ? a.m.baslik : ""} · ${a.dk} dk`, "Derse devam et"],
    gozlem: () => [`${a.adet} gözlem sorusu · ${a.dk} dk`, "Gözlem testine geç"],
    uygulama: () => [`${a.adet} senaryo · ${a.dk} dk`, "Senaryoları aç"],
    zor: () => [`${a.adet} zor soru · ${a.dk} dk`, `${a.adet} zor soruyu çöz`],
    hata: () => [`${a.adet} hata · ${a.dk} dk`, `${a.adet} hatayı tekrar et`],
  })[a.tur]();
  return { baslik: fiil[0], metin: a.neden, dugme: fiil[1], link: a.link, adim: a, icerik: a.tur === "ders" };
}
function modulDurumYazi(m) {
  const p = mp(m.id);
  if (p.okunan.length < m.dersler.length) return { yazi: `${p.okunan.length}/${m.dersler.length} ders okundu`, fiil: "dersine devam", sekme: "ogren" };
  if (m.sorular.length && !(p.test >= P.ayarlar.baraj)) return { yazi: `${m.dersler.length}/${m.dersler.length} ders okundu · test bekliyor`, fiil: "testini çöz", sekme: "test" };
  return { yazi: `${m.dersler.length}/${m.dersler.length} ders okundu · test geçildi`, fiil: "derslerini yeniden oku", sekme: "ogren" };
}
function sayfaBugun() {
  baslikYaz("");
  const hedef = P.ayarlar.gunluk_hedef, bugunXp = P.gunler[bugun()] || 0;
  const toplamSoru = Object.values(P.sorular).reduce((a, s) => a + s.d + s.y, 0);
  const dogru = Object.values(P.sorular).reduce((a, s) => a + s.d, 0);
  const son = P.son && MOD[P.son.mid] && modulAcik(MOD[P.son.mid]) ? MOD[P.son.mid] : null;
  const kompakt = !!P.ayarlar.bugun_kompakt;
  const plan = gunlukPlan();
  const oneri = bugunOnerisi(plan);
  const toplamDk = plan.reduce((a, x) => a + x.dk, 0);
  const pr = PLAN_PROFILLERI.find((x) => x[0] === (P.ayarlar.plan_profil || "dengeli")) || PLAN_PROFILLERI[0];
  const suren = kitapSirali().filter(([kid]) => kitapDurum(kid) === "suruyor").sort((a, b) => kitapYuzde(b[0]) - kitapYuzde(a[0])).slice(0, 4);
  const tarih = new Date().toLocaleDateString(DIL.arayuz() === "en" ? "en-GB" : "tr-TR", { weekday: "long", day: "numeric", month: "long" });
  // ikincil bağlantılar: öneriden farklıysa son modül (eylemi adıyla) — kavram.js buraya duraklatılmış kavramı ekler
  const sonD = son ? modulDurumYazi(son) : null;
  const sonLink = son ? `#/modul/${son.id}/${sonD.sekme === "test" ? "test" : (P.son.sekme || "ogren")}` : null;
  const ikincil = son && sonLink !== oneri.link && !(oneri.adim?.tur === "ders" && oneri.adim.m === son)
    ? `<a class="sirada" href="${sonLink}"><span class="soluk">Sırada</span> · <b data-icerik>${esc(son.baslik)}</b> <span>${esc(sonD.fiil)}</span> <span class="soluk kucuk">· ${esc(sonD.yazi)}</span></a>` : "";
  ana().innerHTML = `
  <div class="ust"><div><span class="ust-etiket">${esc(tarih)}</span><h1>Bugün ne öğrenip ne çalışacağız?</h1>
    <p class="soluk">Gözlemle, düşün, uygula, tekrar et. Plan gerçek ilerlemene göre hazırlanır.</p></div>
    <div class="segment" id="bugun-gorunum"><button data-v="0" class="${kompakt ? "" : "aktif"}">Geniş</button><button data-v="1" class="${kompakt ? "aktif" : ""}">Sade</button></div></div>
  <section class="kart bugun-oneri" aria-labelledby="oneri-baslik">
    <span class="ust-etiket">Bugün · ${toplamDk} dk</span>
    <h2 id="oneri-baslik" ${oneri.icerik ? "data-icerik" : ""}>${esc(oneri.baslik)}</h2>
    <p class="soluk">${esc(oneri.metin || "")}</p>
    <div class="satir"><a class="dugme ana" id="oneri-dugme" href="${oneri.link}">${esc(oneri.dugme)}</a><button class="dugme" id="plan-degistir">Planı değiştir</button></div>
    <div id="bugun-ikincil">${ikincil}</div>
  </section>
  <div class="selam">
    <div class="kart" id="plan-kart">
      <div class="satir"><div><span class="ust-etiket">Günlük antrenman</span><h2 style="margin-top:4px">${toplamDk} dakikalık plan</h2></div><span class="ara-bosluk"></span>
        <select id="plan-sure" aria-label="Süre">${[5, 10, 15, 20, 30, 45, 60, 90].map((n) => `<option value="${n}" ${n === (P.ayarlar.plan_sure || 20) ? "selected" : ""}>${n} dk</option>`).join("")}</select>
        <select id="plan-profil" aria-label="Profil">${PLAN_PROFILLERI.map(([v, a]) => `<option value="${v}" ${v === pr[0] ? "selected" : ""}>${a}</option>`).join("")}</select></div>
      <div class="plan-liste">${plan.map((a, i) => `<a class="plan-adim ${a.bitti ? "bitti" : ""} ${a === oneri.adim ? "oneri" : ""}" href="${a.link}" data-tur="${a.tur}"><span class="no">${a.bitti ? "✓" : i + 1}</span><span><b ${a.icerik ? "data-icerik" : ""}>${esc(a.ad)}</b><span>${esc(a.neden || "")}</span>${a.adetYazi ? `<span class="adet soluk kucuk">Bu turda: ${esc(a.adetYazi)}</span>` : ""}</span><span class="soluk kucuk mono">~${a.dk} dk</span></a>`).join("")}</div>
      <p class="soluk kucuk" style="margin:8px 0 0">Süreler örnek hızlara göre: kart ${hizSn("kart")} sn, gözlem ${hizSn("gozlem")} sn, senaryo ${hizSn("uygulama")} sn, zor soru ${hizSn("zor")} sn, hata ${hizSn("hata")} sn.</p>
    </div>
    <div class="izgara">
      <div class="kart"><div class="satir"><b>Günlük hedef</b><span class="ara-bosluk"></span><span class="soluk mono">${bugunXp} / ${hedef} XP${bugunXp >= hedef ? " · hedefe ulaştın" : ""}</span></div>
        <div class="ilerleme" style="margin:10px 0 16px;--kitap:var(--brand-accent)" role="img" aria-label="${bugunXp} / ${hedef} XP"><i style="width:${Math.min(100, bugunXp / hedef * 100)}%"></i></div>
        <div class="istat-satir" style="grid-template-columns:repeat(2,1fr)">
          <div class="istat"><b>${P.seri.uzunluk || 0}</b><span>günlük seri</span></div>
          <div class="istat"><b>${vadeli().length}</b><span>vadesi gelen kart (toplam)</span></div>
          <div class="istat"><b>${toplamSoru ? Math.round(dogru / toplamSoru * 100) : 0}%</b><span>genel isabet · ${toplamSoru} cevap</span></div>
          <div class="istat"><b>${toplamSoru}</b><span>çözülen soru</span></div></div></div>
    </div>
  </div>
  ${kompakt ? "" : `
  ${(() => { const l = alintilar().filter((a) => a.metin); if (!l.length) return ""; const a = l[Math.floor(Math.random() * l.length)]; const k = kaynakEtiket(a.kaynak);
    return `<a class="kart gunun-alintisi" href="#/alintilar"><span class="soluk kucuk">Alıntılarından · ${l.length} kayıt</span><blockquote data-icerik>${esc(a.metin.length > 320 ? a.metin.slice(0, 320) + "…" : a.metin)}</blockquote><span class="soluk kucuk" data-icerik>— ${esc(k.yazi)}</span></a>`; })()}
  <div class="bolum-blok"><h2>Çalıştığın kitaplar</h2><span class="ara-bosluk"></span><a href="#/kutuphane">Tüm kütüphane →</a></div>
  ${suren.length ? `<div class="izgara otomatik">${suren.map(([kid]) => kitapKartHtml(kid)).join("")}</div>`
    : `<p class="soluk">Henüz bir kitaba başlamadın. <a href="#/kutuphane" style="color:var(--interactive-accent)">Kütüphaneden</a> bir kitap ya da <a href="#/yollar" style="color:var(--interactive-accent)">öğrenme yolu</a> seç.</p>`}
  <div class="bolum-blok"><h2>Son etkinlik</h2></div>
  <div class="kart" style="padding:6px 16px">${P.gecmis.length ? `<table class="tablo"><tbody>${P.gecmis.slice(-4).reverse().map((h) => `<tr><td data-icerik>${esc(h.baslik)}</td><td class="mono">${h.d}/${h.n}</td><td class="soluk kucuk">${new Date(h.t).toLocaleDateString(DIL.arayuz() === "en" ? "en-GB" : "tr-TR")}</td></tr>`).join("")}</tbody></table>` : `<p class="soluk">Henüz test yok.</p>`}</div>
  <div class="bolum-blok"><h2>Hızlı başla</h2></div>
  <div class="izgara uc">
    <a class="kart tik mod-kart" href="#/test?mod=hizli"><h3>10 soruluk hızlı test</h3><p>Açık modüllerden karışık on soru.</p></a>
    <a class="kart tik mod-kart" href="#/okuma"><h3>Gözlem testi</h3><p>Fotoğrafa bak; gördüğünü, çıkardığını ve bilmediğini ayır.</p></a>
    <a class="kart tik mod-kart" href="#/test?mod=dy"><h3>Doğru mu, yanlış mı?</h3><p>Kartlardan hızlı doğru/yanlış turu.</p></a>
  </div>`}`;
  $("#plan-sure").onchange = (e) => { P.ayarlar.plan_sure = +e.target.value; kaydet(); sayfaBugun(); };
  $("#plan-degistir").onclick = () => { const s = $("#plan-sure"); s.scrollIntoView({ block: "center" }); s.focus(); };
  $("#plan-profil").onchange = (e) => {
    P.ayarlar.plan_profil = e.target.value; kaydet();
    if (e.target.value === "ozel") return KABUK.cokluSec({ baslik: t("Plan için kitaplar"), gruplar: kitapGruplari(), secili: P.ayarlar.plan_kitaplar || [], anahtar: "plan", onay: (l) => { P.ayarlar.plan_kitaplar = l; kaydet(); sayfaBugun(); } });
    sayfaBugun();
  };
  $("#bugun-gorunum").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; P.ayarlar.bugun_kompakt = b.dataset.v === "1"; kaydet(); sayfaBugun(); };
}
/* Kart turu: Bugün planının ilk satırı ile ana düğmenin açtığı aynı kuyruk */
function sayfaKartTuru(ek) {
  const plan = gunlukPlan(); let a = plan.find((x) => x.tur === "kart");
  if (ek) { P.gunluk_tur = P.gunluk_tur && P.gunluk_tur.tarih === bugun() ? P.gunluk_tur : { tarih: bugun(), ids: [], ek: 0 }; P.gunluk_tur.ek = (P.gunluk_tur.ek || 0) + Math.max(1, Math.floor((a?.dk || 4) * 60 / hizSn("kart"))); kaydet(); a = gunlukPlan().find((x) => x.tur === "kart"); history.replaceState(null, "", "#/kartlar/tur"); }
  if (!a || !a.kart.kalan) { location.hash = "#/"; bildir(a && a.kart.toplam ? "Bu tur bitti; Bugün ekranından bir tur daha başlatabilirsin." : "Vadesi gelen kart yok."); return; }
  const ids = a.kart.bekleyen; const tum = new Map(vadeli().map((x) => [x.id, x]));
  const liste = ids.map((id) => tum.get(id)).filter(Boolean);
  kartOturumu(liste, "Bugünün kart turu", false, false, { tur: true });
}
function kitapGruplari() {
  return KONULAR.map(([, ad, l]) => ({ ad: t(ad), ogeler: l.filter((k) => D.kitaplar[k]).map((k) => ({ id: k, ad: kitapAd(k), renk: D.kitaplar[k].renk, sayi: kitapMod(k).length })) }));
}

/* ---------------- KÜTÜPHANE ---------------- */
function kitapKartHtml(kid) {
  const k = D.kitaplar[kid]; const s = kitapSayilar(kid); const fav = favoriler().includes(kid);
  return `<a class="kart tik kitap-kart" href="#/kitap/${kid}" style="--kitap:${k.renk}">
    <div class="ust-satir"><span><span class="konu">${esc(t(kitapKonu(kid)[1]))}</span><br><span class="simge">${k.simge || "📘"}</span></span>${halka(kitapYuzde(kid), 44)}</div>
    <h3 data-icerik>${esc(kitapAd(kid))}</h3><p data-icerik>${esc(k.yazar)}</p>
    <span class="ara-bosluk"></span>
    <p class="kucuk mono">${s.modul} modül · ${s.ders} ders · ${s.soru + s.senaryo} soru · ${s.kart} kart</p>
    <button class="yildiz-d ${fav ? "aktif" : ""}" data-fav="${kid}" title="Favori" aria-label="Favori" style="position:absolute;right:12px;bottom:10px">${fav ? "★" : "☆"}</button></a>`;
}
const KTP = { q: "", konu: "", durum: "", gorunum: "izgara" };
function sayfaKutuphane() {
  baslikYaz("Kütüphane");
  KTP.gorunum = P.ayarlar.ktp_gorunum || "izgara";
  const toplam = { modul: D.moduller.length, ders: D.moduller.reduce((a, m) => a + m.dersler.length, 0) };
  ana().innerHTML = `<div class="ust"><div><span class="ust-etiket">Akademi</span><h1>Kütüphane</h1><p class="soluk">${Object.keys(D.kitaplar).length} kitap · ${toplam.modul} modül · ${toplam.ders} ders. Her kitap bölüm bölüm, her bölüm modül modül.</p></div>
    <a class="dugme" href="#/yollar">Öğrenme yolları</a></div>
  <div class="filtre-cubuk">
    <input type="search" id="ktp-ara" placeholder="Kitap ya da yazar ara…" value="${esc(KTP.q)}">
    <select id="ktp-durum"><option value="">Tüm durumlar</option><option value="suruyor">Çalışılıyor</option><option value="bitti">Tamamlanan</option><option value="yeni">Başlanmamış</option><option value="fav">Favoriler</option></select>
    <div class="segment" id="ktp-gorunum"><button data-v="izgara">Izgara</button><button data-v="liste">Liste</button></div>
  </div>
  <div class="secim-grup" id="ktp-konu" style="margin-bottom:18px"><button data-v="">Tümü</button>${KONULAR.map(([v, a]) => `<button data-v="${v}">${a}</button>`).join("")}</div>
  <div id="ktp-liste"></div>`;
  $("#ktp-durum").value = KTP.durum;
  const ciz = () => {
    const q = KABUK.katla(KTP.q);
    const l = kitapSirali().filter(([kid, k]) => (!q || KABUK.katla([k.ad, k.en?.ad, k.yazar].join(" ")).includes(q))
      && (!KTP.konu || kitapKonu(kid)[0] === KTP.konu)
      && (!KTP.durum || (KTP.durum === "fav" ? favoriler().includes(kid) : kitapDurum(kid) === KTP.durum)));
    $("#ktp-konu").querySelectorAll("button").forEach((b) => b.classList.toggle("aktif", b.dataset.v === KTP.konu));
    $("#ktp-gorunum").querySelectorAll("button").forEach((b) => b.classList.toggle("aktif", b.dataset.v === KTP.gorunum));
    $("#ktp-liste").innerHTML = !l.length ? `<div class="bos">Bu filtreyle kitap yok.</div>` : KTP.gorunum === "liste"
      ? `<div>${l.map(([kid, k]) => { const s = kitapSayilar(kid); return `<a class="kitap-satir" href="#/kitap/${kid}" style="--kitap:${k.renk}"><span class="renk"></span><span><b data-icerik>${esc(kitapAd(kid))}</b><br><span data-icerik>${esc(k.yazar)}</span> · <span>${esc(t(kitapKonu(kid)[1]))}</span></span><span class="soluk kucuk mono">${s.modul} modül · ${s.ders} ders</span><span class="mono">%${kitapYuzde(kid)}</span></a>`; }).join("")}</div>`
      : `<div class="izgara otomatik">${l.map(([kid]) => kitapKartHtml(kid)).join("")}</div>`;
  };
  $("#ktp-ara").oninput = (e) => { KTP.q = e.target.value; ciz(); };
  $("#ktp-durum").onchange = (e) => { KTP.durum = e.target.value; ciz(); };
  $("#ktp-konu").onclick = (e) => { const b = e.target.closest("button"); if (b) { KTP.konu = b.dataset.v; ciz(); } };
  $("#ktp-gorunum").onclick = (e) => { const b = e.target.closest("button"); if (b) { KTP.gorunum = P.ayarlar.ktp_gorunum = b.dataset.v; kaydet(); ciz(); } };
  ciz();
}
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-fav]"); if (!b) return;
  e.preventDefault(); e.stopPropagation();
  const kid = b.dataset.fav; const f = favoriler();
  if (f.includes(kid)) f.splice(f.indexOf(kid), 1); else f.push(kid);
  kaydet(); b.classList.toggle("aktif"); b.textContent = f.includes(kid) ? "★" : "☆";
}, true);

/* ---------------- ÖĞRENME YOLLARI ---------------- */
const YOLLAR = [
  { id: "gozlem", ad: "Gözlem Ustalığı", aciklama: "Beden dilini küme ve bağlam içinde okumak; yüz ifadeleri, davranış profili ve göz hareketleri modelinin sınırları.",
    parcalar: [{ kitap: "beden" }, { kitap: "ekmanyuz" }, { kitap: "ekmanduygu", sinir: 12 }, { kitap: "etkili", re: /navarro|mikro|yalan|ayak|bacak/i }, { kitap: "cues", sinir: 6 }, { kitap: "xray", sinir: 8 }, { kitap: "nlp" }] },
  { id: "muzakere", ad: "Müzakere Ustalığı", aciklama: "Taktik empati, kalibre sorular ve pazarlık; ikna ilkeleri ve karar yanlılıklarıyla birlikte.",
    parcalar: [{ kitap: "voss" }, { kitap: "cialdini" }, { kitap: "kahneman", re: /çapa|çerçeve|kayıp|beklenti|sahiplik|anchor|fram|loss/i }, { kitap: "yes", sinir: 4 }] },
  { id: "karizma", ad: "Karizma ve İletişim", aciklama: "Varlık, güç ve sıcaklık; sohbet teknikleri, sözsüz ipuçları ve ses.",
    parcalar: [{ kitap: "karizma" }, { kitap: "konus" }, { kitap: "cues" }, { kitap: "ses" }] },
  { id: "yanlilik", ad: "Bilişsel Yanlılıklar", aciklama: "Sistem 1 ve Sistem 2, sezgisel yanılgılar ve iknanın otomatik tepkileri.",
    parcalar: [{ kitap: "kahneman" }, { kitap: "cialdini", sinir: 12 }, { kitap: "yes" }] },
  { id: "strateji", ad: "Stratejik Literatür", aciklama: "Robert Greene'in karakter tipleri ve süreç analizi; müzakere ve karar teorisiyle karşılaştırmalı, eleştirel okuma.",
    parcalar: [{ kitap: "greene" }, { kitap: "voss", re: /kaldıraç|kara kuğu|ackerman|leverage|black swan/i }, { kitap: "kahneman", re: /aşırı güven|planlama|dış bakış|overconf|planning/i }, { kitap: "karanlik", sinir: 8 }] },
  { id: "ozguven", ad: "Sosyal Özgüven", aciklama: "Korkuyla çalışmak, yaklaşma kaygısı, dürüstlük ve şimdide kalmak; karşı tarafın sınırlarına saygıyla.",
    parcalar: [{ kitap: "jeffers" }, { kitap: "kaygi" }, { kitap: "antiaa" }, { kitap: "models", re: /kaygı|kırılgan|dürüst|ihtiyaçsız/i }, { kitap: "karizma", re: /engel|kaygı|rahat|zihinsel/i }, { kitap: "simdi", sinir: 6 }, { kitap: "natural", re: /kaygı/i }, { kitap: "daygame", re: /kaygı|kendini kabul/i }] },
];
function yolModulleri(y) {
  const l = [];
  for (const p of y.parcalar) {
    let ms = kitapMod(p.kitap);
    if (p.re) ms = ms.filter((m) => p.re.test((m._tr?.baslik || m.baslik) + " " + (m._tr?.alt || m.alt) + " " + (m._tr?.ozet || m.ozet)));
    if (p.sinir) ms = ms.slice(0, p.sinir);
    ms.forEach((m) => { if (!l.includes(m)) l.push(m); });
  }
  return l;
}
const yolBitti = (m) => modulYuzde(m) >= 80 || (mp(m.id).test || 0) >= P.ayarlar.baraj;
function sayfaYollar(yid) {
  if (yid) return sayfaYol(yid);
  baslikYaz("Öğrenme yolları");
  ana().innerHTML = `<div class="ust"><div><span class="ust-etiket">Akademi</span><h1>Öğrenme yolları</h1><p class="soluk">Kitaplar arası konu yolları. Yollar mevcut modüllere bağlanır; ilerlemen ortaktır, içerik çoğaltılmaz.</p></div></div>
  <div class="izgara otomatik">${YOLLAR.map((y) => { const l = yolModulleri(y); const b = l.filter(yolBitti).length; const kitaplar = [...new Set(l.map((m) => m.kitap))];
    return `<a class="kart tik" href="#/yollar/${y.id}" style="display:flex;flex-direction:column;gap:8px"><span class="ust-etiket">${kitaplar.length} kitap · ${l.length} modül</span><h3>${esc(y.ad)}</h3><p class="soluk kucuk" style="margin:0">${esc(y.aciklama)}</p>
      <div class="ilerleme" style="margin-top:auto"><i style="width:${l.length ? b / l.length * 100 : 0}%"></i></div><span class="soluk kucuk mono">${b}/${l.length} tamamlandı</span></a>`; }).join("")}</div>`;
}
function sayfaYol(yid) {
  const y = YOLLAR.find((x) => x.id === yid); if (!y) return sayfaYollar();
  baslikYaz(y.ad);
  const l = yolModulleri(y); const ilk = l.find((m) => !yolBitti(m) && modulAcik(m)) || l[0];
  const gruplar = []; for (const m of l) { let g = gruplar.find((x) => x.k === m.kitap); if (!g) gruplar.push(g = { k: m.kitap, m: [] }); g.m.push(m); }
  ana().innerHTML = `<div class="ust"><div><a class="soluk kucuk" href="#/yollar">Öğrenme yolları</a><h1>${esc(y.ad)}</h1><p class="soluk">${esc(y.aciklama)}</p></div>
    ${ilk ? `<a class="dugme ana" href="#/modul/${ilk.id}/ogren">Sıradaki modül</a>` : ""}</div>
  <div class="ilerleme" style="margin-bottom:6px"><i style="width:${l.length ? l.filter(yolBitti).length / l.length * 100 : 0}%"></i></div>
  <p class="soluk kucuk mono">${l.filter(yolBitti).length}/${l.length} modül tamamlandı (ders %80 ya da test barajı)</p>
  ${gruplar.map((g) => `<div class="bolum-blok"><h2 data-icerik>${esc(kitapAd(g.k))}</h2><span class="soluk kucuk">${g.m.length} modül</span></div>
    <div class="modul-liste" style="--kitap:${D.kitaplar[g.k].renk}">${g.m.map((m) => modulSatirHtml(m, null)).join("")}</div>`).join("")}`;
  ana().querySelectorAll("[data-kilit]").forEach((a) => a.onclick = (e) => { e.preventDefault(); kilitPaneli(a); });
}
function modulSatirHtml(m, no) {
  const p = mp(m.id); const acik = modulAcik(m); const y = modulYuzde(m);
  return `<a class="modul-satir ${acik ? "" : "kilitli"} ${p.test >= P.ayarlar.baraj ? "bitti" : ""}" href="${acik ? `#/modul/${m.id}/ogren` : "#"}" ${acik ? "" : `data-kilit="1" data-mid="${m.id}"`} data-ara="${esc(KABUK.katla(m.baslik + " " + m.alt + " " + (m._tr?.baslik || "")))}">
    <span class="modul-no">${acik ? (no ?? "·") : "🔒"}</span>
    <span><b data-icerik>${esc(m.baslik)}</b><br><span class="alt" data-icerik>${esc(m.alt || "")}</span></span>
    <span class="etiketler"><span class="etiket mono">${m.dersler.length} ders</span>${m.gorsel_sorular.length ? `<span class="etiket mono">${m.gorsel_sorular.length} görsel</span>` : ""}
      ${p.test_sayi ? `<span class="etiket mono ${p.test >= P.ayarlar.baraj ? "iyi" : "kotu"}">test %${p.test}</span>` : ""}<span class="etiket mono">%${y}</span>${m._en && DIL.get().ders !== "tr" ? '<span class="etiket dil">EN</span>' : ""}</span></a>`;
}

/* ---------------- KİTAP ---------------- */
const KTF = {};
function sayfaKitap(kid) {
  const k = D.kitaplar[kid]; baslikYaz(kitapAd(kid));
  const l = kitapMod(kid); const s = kitapSayilar(kid);
  const f = (KTF[kid] ||= { q: "", filtre: "", kapali: [] });
  const bolumler = []; for (const m of l) { let b = bolumler.find((x) => x.ad === m.bolum); if (!b) bolumler.push(b = { ad: m.bolum, m: [] }); b.m.push(m); }
  const devam = l.find((m) => modulAcik(m) && modulYuzde(m) < 100);
  const basladi = l.some((m) => mp(m.id).okunan.length);
  ana().innerHTML = `<div style="--kitap:${k.renk}">
  <div class="ust"><div><span class="ust-etiket">${esc(t(kitapKonu(kid)[1]))}</span>
    <h1 data-icerik>${k.simge || ""} ${esc(kitapAd(kid))}</h1>
    <p class="soluk" style="margin-top:4px"><span data-icerik>${esc(k.yazar)}</span>${k.en?.ad && DIL.arayuz() !== "en" ? ` · <i data-icerik>${esc(k.en.ad)}</i>` : ""} · Kaynak dili: ${KAYNAK_DIL[kid] || "EN"}</p>
    <p class="soluk" data-icerik>${esc(kitapAciklama(kid))}</p></div>
    <div class="satir">${devam ? `<a class="dugme ana" href="#/modul/${devam.id}/ogren">${basladi ? "Devam et" : "Başla"}</a>` : ""}
      <a class="dugme" href="#/kartlar/${kid}">Tekrar et</a><button class="dugme" id="ustalik">Ustalık sınavı</button>
      ${k.okuyucu ? `<a class="dugme" href="#/oku/${kid}">Orijinal metin</a>` : ""}${k.sayfalar?.length ? `<button class="dugme" id="kitap-oku">Kitabın sayfaları</button>` : ""}</div></div>
  <div class="istat-satir" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr));margin-bottom:18px">
    ${[["modül", s.modul], ["ders", s.ders], ["soru", s.soru], ["senaryo", s.senaryo], ["kart", s.kart], ["görsel soru", s.gorsel]].map(([a, n]) => `<div class="istat"><b>${n}</b><span>${a}</span></div>`).join("")}
    <div class="istat"><b>%${kitapYuzde(kid)}</b><span>ilerleme</span></div></div>
  <div class="ilerleme" style="margin-bottom:10px"><i style="width:${kitapYuzde(kid)}%"></i></div>
  <p class="soluk kucuk">${P.ayarlar.sirali ? `Sıralı mod açık: bir modülün testinde %${P.ayarlar.baraj} yapınca sonraki açılır. Kilitli bir modüle dokununca seçenekler çıkar (testi atlayıp açabilirsin).` : "Tüm modüller açık; testler isteğe bağlı."}</p>
  <div class="filtre-cubuk"><input type="search" id="kt-ara" placeholder="Bu kitapta modül ara…" value="${esc(f.q)}">
    <div class="secim-grup" id="kt-filtre">${[["", "Hepsi"], ["okunmamis", "Okunmamış"], ["biten", "Tamamlanan"], ["zor", "Zorlandıklarım"]].map(([v, a]) => `<button data-v="${v}" class="${f.filtre === v ? "aktif" : ""}">${a}</button>`).join("")}</div>
    <button class="dugme kucuk hayalet" id="kt-katla">Tümünü daralt / aç</button></div>
  <div id="kt-bolumler"></div></div>`;
  let no = 0; const numara = new Map(); l.forEach((m) => numara.set(m.id, ++no));
  const ciz = () => {
    const q = KABUK.katla(f.q);
    const uygun = (m) => {
      const p = mp(m.id);
      if (f.filtre === "okunmamis" && p.okunan.length >= m.dersler.length) return false;
      if (f.filtre === "biten" && !(p.test >= P.ayarlar.baraj || modulYuzde(m) >= 95)) return false;
      if (f.filtre === "zor" && !(p.test_sayi && p.test < P.ayarlar.baraj)) return false;
      return !q || KABUK.katla(m.baslik + " " + m.alt + " " + (m._tr?.baslik || "")).includes(q);
    };
    $("#kt-bolumler").innerHTML = bolumler.map((b, bi) => { const ms = b.m.filter(uygun); if (!ms.length) return "";
      const kapali = f.kapali.includes(bi) && !q && !f.filtre;
      return `<div class="bolum-blok ${kapali ? "bolum-kapali" : ""}"><button class="bolum-baslik" data-b="${bi}"><span class="ok">▾</span><h2 data-icerik>${esc(b.ad)}</h2><span class="soluk kucuk mono">${ms.length} modül · %${Math.round(ms.reduce((a, m) => a + modulYuzde(m), 0) / ms.length)}</span></button></div>
        <div class="modul-liste">${ms.map((m) => modulSatirHtml(m, numara.get(m.id))).join("")}</div>`; }).join("") || `<div class="bos">Bu filtreyle modül yok.</div>`;
    $("#kt-bolumler").querySelectorAll("[data-b]").forEach((b) => b.onclick = () => { const i = +b.dataset.b; f.kapali = f.kapali.includes(i) ? f.kapali.filter((x) => x !== i) : f.kapali.concat(i); ciz(); });
    $("#kt-bolumler").querySelectorAll("[data-kilit]").forEach((a) => a.onclick = (e) => { e.preventDefault(); kilitPaneli(a); });
  };
  $("#kt-ara").oninput = (e) => { f.q = e.target.value; ciz(); };
  $("#kt-filtre").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; f.filtre = b.dataset.v; $("#kt-filtre").querySelectorAll("button").forEach((x) => x.classList.toggle("aktif", x === b)); ciz(); };
  $("#kt-katla").onclick = () => { f.kapali = f.kapali.length ? [] : bolumler.map((_, i) => i); ciz(); };
  ciz();
  if ($("#kitap-oku")) $("#kitap-oku").onclick = () => {
    const yer = +(localStorage.getItem("sayfa_" + kid) || 0);
    isikKutusu(k.sayfalar.map((y, i) => ({ yol: y, baslik: `${kitapAd(kid)} — ${t("sayfa")} ${i + 1}`, i })), Math.min(yer, k.sayfalar.length - 1), (i) => { try { localStorage.setItem("sayfa_" + kid, i); } catch (e) { /* yok say */ } });
  };
  $("#ustalik").onclick = () => {
    const havuz = soruHavuzu({ kitaplar: [kid], turler: ["soru", "senaryo", "gorsel"], sadeceAcik: false });
    oturumBaslat({ baslik: `${kitapAd(kid)} — ${t("Ustalık sınavı")}`, ogeler: karistir(havuz).slice(0, 30), mod: "sinav", toplamSure: 25 * 60, gecme: 80, ustalik: kid });
  };
}

/* ---------------- ARŞİV (Kütüphane çalışma alanı) ---------------- */
function sayfaArsiv() {
  baslikYaz("Kütüphane çalışma alanı");
  const okunur = kitapSirali().filter(([, k]) => k.okuyucu || k.sayfalar?.length);
  ana().innerHTML = `<div class="ust"><div><span class="ust-etiket">Kütüphane</span><h1>Orijinal kitaplar ve arşiv</h1><p class="soluk">Kitapların kendi metni, görseller, alıntıların ve tam metin arama. Orijinal metin her zaman kitabın kendi dilindedir.</p></div></div>
  <div class="arsiv-liste">
    <a class="arsiv-oge" href="#/atlas">${KABUK.svg("atlas")}<span><b>Görsel atlas</b><span>Kitaplardaki bütün resimler, ait oldukları derslerle.</span></span></a>
    <a class="arsiv-oge" href="#/alintilar">${KABUK.svg("alinti")}<span><b>Alıntılarım</b><span>${(P.alintilar || []).length} kayıt · not, favori, yazdır.</span></span></a>
    <a class="arsiv-oge" href="#/ara">${KABUK.svg("ara")}<span><b>Tam metin arama</b><span>Dersler, püf noktaları ve kartlarda.</span></span></a>
    <button class="arsiv-oge" style="background:none;border:0;border-bottom:1px solid var(--border-subtle);text-align:left;cursor:pointer;color:inherit;font:inherit" onclick="KABUK.paletAc()">${KABUK.svg("ai")}<span><b>Komut paleti</b><span>Her şeyde hızlı arama · Ctrl K</span></span></button>
  </div>
  <div class="bolum-blok"><h2>Okunabilir kitaplar</h2><span class="soluk kucuk">${okunur.length}</span></div>
  <div>${okunur.map(([kid, k]) => `<div class="kitap-satir" style="--kitap:${k.renk}"><span class="renk"></span><span><b data-icerik>${esc(kitapAd(kid))}</b><br><span data-icerik>${esc(k.yazar)}</span></span>
    <span class="soluk kucuk">${KAYNAK_DIL[kid] || "EN"}</span>
    <span class="satir">${k.okuyucu ? `<a class="dugme kucuk" href="#/oku/${kid}">Metni oku</a>` : ""}${k.sayfalar?.length ? `<a class="dugme kucuk" href="#/kitap/${kid}">${k.sayfalar.length} sayfa görüntüsü</a>` : ""}</span></div>`).join("")}</div>`;
}

/* ---------------- TEST MERKEZİ (kitap seçici ile) ---------------- */
function sayfaTestMerkezi() {
  baslikYaz("Test merkezi");
  const q = new URLSearchParams(location.hash.split("?")[1] || "");
  const hazir = q.get("mod");
  if (hazir) { history.replaceState(null, "", "#/test"); return hazirMod(hazir, +q.get("adet") || 0); }
  if (!TM.kitaplar) TM.kitaplar = Object.keys(D.kitaplar);
  const sec = (ad, secenekler, coklu) => `<div class="secim-grup" data-ad="${ad}">${secenekler.map(([v, tt]) => {
    const aktif = coklu ? TM[ad].includes(v) : TM[ad] === v;
    return `<button data-v="${v}" class="${aktif ? "aktif" : ""}">${tt}</button>`;
  }).join("")}</div>`;
  const havuz = soruHavuzu({ kitaplar: TM.kitaplar, turler: TM.turler, zorluk: TM.zorluk });
  const hata = Object.values(P.sorular).filter((s) => s.hata).length;
  const n = TM.kitaplar.length, tum = Object.keys(D.kitaplar).length;
  const ozet = n === tum ? t("Tüm kitaplar") : TM.kitaplar.slice(0, 2).map(kitapAd).join(", ") + (n > 2 ? ` +${n - 2}` : "");
  ana().innerHTML = `<div class="ust"><div><span class="ust-etiket">Pratik</span><h1>Test merkezi</h1><p class="soluk">Kendi testini kur ya da hazır modlardan birini seç. Kilitli modüllerin soruları gelmez.</p></div></div>
  <div class="izgara iki test-ust">
    <div class="kart"><h2 style="margin-bottom:8px">Kendi testini kur</h2>
      <div class="form-satir"><b>Kitaplar</b><div class="satir"><button class="dugme secici-dugme" id="kitap-sec"><span data-icerik>${esc(ozet)}</span> <b>${n}/${tum}</b> ▾</button></div></div>
      <div class="form-satir"><b>Soru türü</b>${sec("turler", [["soru", "Bilgi"], ["senaryo", "Senaryo"], ["gorsel", "Görsel"]], true)}</div>
      <div class="form-satir"><b>Zorluk</b>${sec("zorluk", [[0, "Hepsi"], [1, "Kolay"], [2, "Orta"], [3, "Zor"]])}</div>
      <div class="form-satir"><b>Soru sayısı</b>${sec("sayi", [[5, "5"], [10, "10"], [20, "20"], [30, "30"], [50, "50"], [9999, "Hepsi"]])}</div>
      <div class="form-satir"><b>Mod</b>${sec("mod", [["normal", "Öğretici"], ["sinav", "Sınav (süreli)"], ["aniolum", "Ani ölüm"]])}</div>
      <div class="satir" style="margin-top:14px"><span class="soluk mono">${havuz.length} soru uygun</span><span class="ara-bosluk"></span><button class="dugme ana" id="kur">Testi başlat</button></div>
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
    <div class="kart mod-kart"><h3>Ustalık sınavları</h3><p>Her kitap için 30 soru, 25 dakika, geçme notu %80.</p><div class="satir"><select id="ust-sec"><option value="">Kitap seç…</option>${kitapSirali().map(([kk]) => `<option value="${kk}">${esc(kitapAd(kk))}</option>`).join("")}</select><button class="dugme kucuk" id="ust-bas">Başla</button></div></div>
  </div>`;
  ana().querySelectorAll(".secim-grup").forEach((gr) => gr.onclick = (e) => {
    const b = e.target.closest("button"); if (!b) return;
    const ad = gr.dataset.ad; let v = b.dataset.v; if (!isNaN(+v) && ad !== "turler") v = +v;
    if (Array.isArray(TM[ad])) { TM[ad] = TM[ad].includes(v) ? TM[ad].filter((x) => x !== v) : TM[ad].concat(v); if (!TM[ad].length) TM[ad] = [v]; }
    else TM[ad] = v;
    sayfaTestMerkezi();
  });
  $("#kitap-sec").onclick = () => KABUK.cokluSec({ baslik: t("Kitapları seç"), gruplar: kitapGruplari(), secili: TM.kitaplar, anahtar: "test", onay: (l) => { TM.kitaplar = l; sayfaTestMerkezi(); } });
  $("#kur").onclick = () => {
    const h = karistir(soruHavuzu({ kitaplar: TM.kitaplar, turler: TM.turler, zorluk: TM.zorluk })).slice(0, TM.sayi);
    oturumBaslat({ baslik: t("Özel test"), ogeler: h, mod: TM.mod, soruSure: TM.mod === "sinav" ? 40 : null });
  };
  ana().querySelectorAll("[data-hm]").forEach((b) => b.onclick = () => hazirMod(b.dataset.hm));
  $("#ust-bas").onclick = () => {
    const kid = $("#ust-sec").value; if (!kid) return bildir(t("Önce bir kitap seç."));
    oturumBaslat({ baslik: `${kitapAd(kid)} — ${t("Ustalık sınavı")}`, ogeler: karistir(soruHavuzu({ kitaplar: [kid], turler: ["soru", "senaryo", "gorsel"], sadeceAcik: false })).slice(0, 30), mod: "sinav", toplamSure: 25 * 60, gecme: 80, ustalik: kid });
  };
}

/* ---------------- AYARLAR ---------------- */
const TEMALAR = [
  ["tm", "Trader Math (açık)", ["#0D0D10", "#FFFFFF", "#F07D1A", "#181A20"]],
  ["tm-koyu", "Trader Math (koyu)", ["#0D0D10", "#1A1B20", "#F07D1A", "#E6E6EB"]],
  ["obsidian", "Strategum Obsidian", ["#0B0D10", "#191D24", "#C7AC82", "#7198F5"]],
  ["lacivert", "Midnight Navy", ["#0A1020", "#152036", "#C9B48A", "#7FA7FF"]],
  ["bronz", "Classical Bronze", ["#110E0A", "#1F1A13", "#D2B07A", "#D9B26C"]],
  ["grafit", "Professional Graphite", ["#141516", "#212225", "#BFAE92", "#8CA6E8"]],
  ["oled", "OLED Black", ["#000000", "#0D0D0F", "#C7AC82", "#7198F5"]],
  ["fildisi", "Editorial Ivory", ["#F6F3EC", "#FFFDF8", "#8A6D3B", "#2F5FD0"]],
  ["orman", "Forest Library", ["#0B120F", "#15211B", "#C8B58A", "#79C2A0"]],
  ["yk-koyu", "Yüksek kontrast (koyu)", ["#000000", "#0A0A0A", "#FFD27A", "#8DB4FF"]],
  ["yk-acik", "Yüksek kontrast (açık)", ["#FFFFFF", "#F0F0F0", "#6A4A12", "#0038B8"]],
  ["sistem", "Sistem teması", ["#0B0D10", "#F6F3EC", "#C7AC82", "#2F5FD0"]],
  ["koyu", "Klasik koyu (v5)", ["#10242b", "#17323b", "#f0b44c", "#5cc08b"]],
  ["acik", "Klasik açık (v5)", ["#e9eeec", "#f8faf9", "#b7741a", "#1f8a55"]],
];
const OLCEKLER = [["arayuz", "Arayüz metni"], ["ders", "Ders metni"], ["okuyucu", "Kitap okuyucu"], ["soru", "Sorular ve şıklar"], ["aciklama", "Cevap açıklamaları"], ["gorsel", "Görsel boyutu"]];
function temaUygula() {
  const a = P.ayarlar;
  let tema = a.tema || "tm";
  if (tema === "sistem") tema = matchMedia("(prefers-color-scheme: light)").matches ? "fildisi" : "obsidian";
  document.documentElement.dataset.tema = tema;
  try { localStorage.setItem("strategum_tema_onbellek", JSON.stringify(tema)); } catch (e) { /* yok say */ }
  const kok = document.documentElement.style;
  kok.setProperty("--yazi", (a.yazi || 16) + "px");
  for (const [k] of OLCEKLER) kok.setProperty("--olcek-" + k, (a.olcek?.[k] || 100) / 100);
  if (a.okuyucu_satir) kok.setProperty("--okuyucu-satir", a.okuyucu_satir);
  if (a.okuyucu_gen) kok.setProperty("--okuyucu-gen", a.okuyucu_gen + "ch");
  document.body.classList.toggle("az-hareket", !!a.az_hareket);
  document.body.classList.toggle("buyuk-kontrol", !!a.buyuk_kontrol);
  const mt = document.querySelector('meta[name="theme-color"]'); if (mt) mt.content = getComputedStyle(document.documentElement).getPropertyValue("--tm-cubuk").trim() || getComputedStyle(document.documentElement).getPropertyValue("--background-canvas").trim() || "#0B0D10";
}
matchMedia("(prefers-color-scheme: light)").addEventListener?.("change", () => { if (P?.ayarlar?.tema === "sistem") temaUygula(); });
function sayfaAyarlar() {
  baslikYaz("Ayarlar");
  const a = P.ayarlar; a.olcek ||= {};
  const d = DIL.get();
  const seg = (ad, sec) => `<div class="segment" data-dil-ayar="${ad}">${sec.map(([v, e]) => `<button data-v="${v}" class="${d[ad] === v ? "aktif" : ""}">${e}</button>`).join("")}</div>`;
  const hedefB = new URLSearchParams(location.hash.split("?")[1] || "").get("b");
  ana().innerHTML = `<div class="ust"><div><span class="ust-etiket">Kişisel</span><h1>Ayarlar</h1></div><input type="search" id="ayar-ara" placeholder="Ayarlarda ara…"></div>
  <div style="max-width:820px">
  <section class="kart ayar-bolum" id="b-dil"><h2>Dil</h2>
    <div class="form-satir"><b>Arayüz</b>${seg("arayuz", [["tr", "Türkçe"], ["en", "English"]])}</div>
    <div class="form-satir"><b>Dersler</b>${seg("ders", [["tr", "TR"], ["en", "EN"], ["iki", "İki dilli"]])}</div>
    <div class="form-satir"><b>Sorular</b>${seg("soru", [["tr", "TR"], ["en", "EN"]])}</div>
    <div class="form-satir"><b>Açıklamalar</b>${seg("aciklama", [["tr", "TR"], ["en", "EN"]])}</div>
    <div class="form-satir"><b>Yapay zekâ</b>${seg("ai", [["tr", "TR"], ["en", "EN"]])}</div>
    <p class="soluk kucuk" style="margin:10px 0 0">İngilizce içerik şu an ${D.moduller.filter((m) => m._en).length} / ${D.moduller.length} modülde hazır. Olmayan modüllerde Türkçe gösterilir. Dil değişince ilerleme bölünmez: aynı soru her iki dilde aynı geçmişe yazılır.</p></section>
  <section class="kart ayar-bolum" id="b-tema"><h2>Görünüm</h2>
    <div class="tema-izgara">${TEMALAR.map(([v, ad, r]) => `<button class="tema-sec ${(a.tema || "tm") === v ? "aktif" : ""}" data-tema="${v}"><span class="ornek">${r.map((c) => `<i style="background:${c}"></i>`).join("")}</span><span>${ad}</span></button>`).join("")}</div></section>
  <section class="kart ayar-bolum" id="b-tipografi"><h2>Tipografi</h2>
    <div class="form-satir"><b>Temel yazı boyutu</b><label class="olcek-satir"><input type="range" id="yazi" min="14" max="21" value="${a.yazi}"><span id="yazi-d" class="mono">${a.yazi}px</span></label></div>
    ${OLCEKLER.map(([k, ad]) => `<div class="form-satir"><b>${ad}</b><label class="olcek-satir"><input type="range" data-olcek="${k}" min="80" max="150" step="5" value="${a.olcek[k] || 100}"><span class="mono" data-olcek-d="${k}">%${a.olcek[k] || 100}</span></label></div>`).join("")}
    <div class="form-satir"><b>Okuyucu satır aralığı</b><label class="olcek-satir"><input type="range" id="ok-satir" min="1.4" max="2.2" step="0.1" value="${a.okuyucu_satir || 1.8}"><span class="mono" id="ok-satir-d">${a.okuyucu_satir || 1.8}</span></label></div>
    <div class="form-satir"><b>Okuyucu genişliği</b><label class="olcek-satir"><input type="range" id="ok-gen" min="50" max="90" step="2" value="${a.okuyucu_gen || 68}"><span class="mono" id="ok-gen-d">${a.okuyucu_gen || 68} ch</span></label></div></section>
  <section class="kart ayar-bolum" id="b-gezinme"><h2>Gezinme</h2>
    <p class="soluk kucuk" style="margin:0 0 8px">Telefonda alttaki beş düğme (soldan sağa):</p>
    <div class="satir">${[0, 1, 2, 3, 4].map((i) => `<select data-altnav="${i}">${Object.entries(KABUK.ALT_SECENEK).map(([k, v]) => `<option value="${k}" ${KABUK.altNavSecim()[i] === k ? "selected" : ""}>${v[1]}</option>`).join("")}</select>`).join("")}</div>
    <div class="satir" style="margin-top:12px"><button class="dugme kucuk" id="yan-sifirla">Kenar çubuğu genişliğini sıfırla</button></div></section>
  <section class="kart ayar-bolum" id="b-ogrenme"><h2>Öğrenme</h2>
    <div class="form-satir"><b>Sıralı mod</b><label class="satir"><input type="checkbox" id="sirali" ${a.sirali ? "checked" : ""}> Bir modülün testini geçmeden sonrakini kilitle. Kilitli modüle dokununca testi atlayıp açma seçeneği çıkar.</label></div>
    <div class="form-satir"><b>Geçme barajı</b><label class="olcek-satir"><input type="range" id="baraj" min="50" max="95" step="5" value="${a.baraj}"><span id="baraj-d" class="mono">%${a.baraj}</span></label></div>
    <div class="form-satir"><b>Günlük hedef</b><label class="satir"><input type="number" id="hedef" min="10" max="1000" step="10" value="${a.gunluk_hedef}" style="width:100px"> XP</label></div>
    <div class="form-satir"><b>Yeni kart / gün</b><label class="satir"><input type="number" id="yenik" min="5" max="200" step="5" value="${a.yeni_kart}" style="width:100px"></label></div></section>
  <section class="kart ayar-bolum" id="b-erisim"><h2>Erişilebilirlik</h2>
    <div class="form-satir"><b>Hareketi azalt</b><label class="satir"><input type="checkbox" id="az-hareket" ${a.az_hareket ? "checked" : ""}> Geçiş ve animasyonları kapat.</label></div>
    <div class="form-satir"><b>Büyük kontroller</b><label class="satir"><input type="checkbox" id="buyuk-kontrol" ${a.buyuk_kontrol ? "checked" : ""}> Düğme ve şıkları büyüt.</label></div>
    <p class="soluk kucuk" style="margin:8px 0 0">Yüksek kontrast için Görünüm'den yüksek kontrast temalarını seç. Süresiz çalışmak için Test merkezinde "Öğretici" modu süre içermez.</p></section>
  <section class="kart ayar-bolum" id="b-ai"><h2>✦ Yapay zekâ asistanı</h2>
    <p class="soluk kucuk">Okurken ✦ Sor düğmesiyle ya da bir metni seçip ✦ Sor diyerek soru sorabilirsin. Asistan bütün kitapların tam metninde arar, gerekirse webe bakar ve kaynak gösterir. Kendi Anthropic API anahtarınla çalışır; internet gerekir.</p>
    <button class="dugme" id="ai-ayar-ac">Asistan ayarlarını aç</button></section>
  <section class="kart ayar-bolum" id="b-veri"><h2>Veri</h2>
    <p class="soluk kucuk">İlerlemen uygulama klasöründe <b>veri/ilerleme.json</b> dosyasında; her gün otomatik yedek alınır (veri/yedek_GGAAYY.json).</p>
    <div class="satir"><button class="dugme" id="disa">İlerlemeyi indir</button><label class="dugme">İlerleme yükle<input type="file" id="ice" accept=".json" hidden></label><span class="ara-bosluk"></span><button class="dugme" id="sifirla" style="color:var(--yanlis)">Tüm ilerlemeyi sıfırla</button></div>
    <p class="soluk kucuk" style="margin:10px 0 0">API anahtarı ilerleme dosyasına ve yedeklere yazılmaz.</p></section>
  <div class="kart" id="kapat-kart" style="margin-top:16px"><h3>Uygulamayı kapat</h3>
    <p class="soluk kucuk">Uygulama arka planda küçük bir yerel sunucu olarak çalışır. Pencereyi kapatmak yeterli; sunucuyu da tamamen durdurmak istersen bu düğmeyi kullan.</p>
    <button class="dugme" id="kapat">Uygulamayı tamamen kapat</button></div>
  <p class="soluk kucuk" style="margin-top:18px">Strategum ${esc(window.AKADEMI_SURUM || "")} · Human Intelligence Academy</p>
  </div>`;
  const kay = () => { kaydet(); temaUygula(); yanCiz(); };
  ana().querySelectorAll("[data-dil-ayar]").forEach((sg) => sg.onclick = (e) => {
    const b = e.target.closest("button"); if (!b) return; const ad = sg.dataset.dilAyar;
    if (ad === "arayuz") { KABUK.dilDegistir(b.dataset.v); return; }
    DIL.ayarla({ [ad]: b.dataset.v }); a.dil = DIL.get(); kaydet();
  });
  ana().querySelectorAll("[data-tema]").forEach((b) => b.onclick = () => { a.tema = b.dataset.tema; kay(); ana().querySelectorAll("[data-tema]").forEach((x) => x.classList.toggle("aktif", x === b)); });
  $("#yazi").oninput = (e) => { a.yazi = +e.target.value; $("#yazi-d").textContent = a.yazi + "px"; kay(); };
  ana().querySelectorAll("[data-olcek]").forEach((r) => r.oninput = () => { a.olcek[r.dataset.olcek] = +r.value; ana().querySelector(`[data-olcek-d="${r.dataset.olcek}"]`).textContent = "%" + r.value; kay(); });
  $("#ok-satir").oninput = (e) => { a.okuyucu_satir = +e.target.value; $("#ok-satir-d").textContent = a.okuyucu_satir; kay(); };
  $("#ok-gen").oninput = (e) => { a.okuyucu_gen = +e.target.value; $("#ok-gen-d").textContent = a.okuyucu_gen + " ch"; kay(); };
  ana().querySelectorAll("[data-altnav]").forEach((s) => s.onchange = () => { const l = [...ana().querySelectorAll("[data-altnav]")].map((x) => x.value); if (new Set(l).size < 5) { bildir(t("Her düğme farklı olmalı.")); return; } KABUK.yerel.koy("strategum_altnav", l); KABUK.altNavCiz(); });
  $("#yan-sifirla").onclick = () => { document.documentElement.style.setProperty("--yan-gen", "268px"); KABUK.yerel.koy("strategum_yan_gen", 268); };
  $("#sirali").onchange = (e) => { a.sirali = e.target.checked; kay(); };
  $("#baraj").oninput = (e) => { a.baraj = +e.target.value; $("#baraj-d").textContent = "%" + a.baraj; kay(); };
  $("#hedef").onchange = (e) => { a.gunluk_hedef = Math.max(10, +e.target.value || 60); kay(); };
  $("#yenik").onchange = (e) => { a.yeni_kart = Math.max(5, +e.target.value || 20); kay(); };
  $("#az-hareket").onchange = (e) => { a.az_hareket = e.target.checked; kay(); };
  $("#buyuk-kontrol").onchange = (e) => { a.buyuk_kontrol = e.target.checked; kay(); };
  $("#ai-ayar-ac").onclick = () => window.asistanAyar && asistanAyar();
  $("#disa").onclick = () => { const u = URL.createObjectURL(new Blob([JSON.stringify(P, null, 1)], { type: "application/json" })); const l = document.createElement("a"); l.href = u; l.download = "strategum_ilerleme.json"; l.click(); };
  if ($("#ice")) $("#ice").onchange = async (e) => {
    try { const v = JSON.parse(await e.target.files[0].text()); if (!v.ayarlar) throw 0;
      const ok = await KABUK.onayla({ baslik: t("İlerleme yüklensin mi?"), metin: t("Dosyadaki ilerleme mevcut ilerlemenin yerine geçecek ({xp} XP, {n} cevaplanmış soru). Günlük yedekler klasörde kalır.", { xp: v.xp || 0, n: Object.keys(v.sorular || {}).length }), evet: t("Yükle") });
      if (!ok) return; P = Object.assign(bosIlerleme(), v); kaydet(true); temaUygula(); yanCiz(); bildir(t("İlerleme yüklendi")); sayfaAyarlar(); }
    catch { bildir(t("Bu dosya bir ilerleme dosyası değil.")); }
  };
  $("#kapat").onclick = async () => { kaydet(true); await new Promise((r) => setTimeout(r, 300)); try { await fetch("/api/kapat", { method: "POST", headers: { "X-Strategum": "1" } }); } catch (e) { /* kapandı */ } ana().innerHTML = '<div class="bos"><h2>Uygulama kapatıldı</h2><p>Bu pencereyi kapatabilirsin. Yeniden açmak için masaüstündeki Strategum simgesine tıkla.</p></div>'; };
  $("#sifirla").onclick = async () => { if (await KABUK.onayla({ baslik: t("Tüm ilerleme silinsin mi?"), metin: t("XP, seri, test geçmişi, kart takvimi ve alıntılar silinir. Günlük yedekler klasörde kalır."), evet: t("Sıfırla") })) { P = bosIlerleme(); kaydet(true); temaUygula(); yanCiz(); sayfaAyarlar(); bildir(t("Sıfırlandı")); } };
  $("#ayar-ara").oninput = (e) => { const q = KABUK.katla(e.target.value); ana().querySelectorAll(".ayar-bolum").forEach((s) => { s.hidden = q && !KABUK.katla(s.textContent).includes(q); }); };
  if (hedefB) setTimeout(() => { const el = document.getElementById("b-" + ({ ogrenme: "ogrenme", tema: "tema", dil: "dil", tipografi: "tipografi", ai: "ai", veri: "veri", gezinme: "gezinme", erisim: "erisim" }[hedefB] || hedefB)); el?.scrollIntoView({ block: "start" }); }, 30);
}

/* ---------------- yönlendirme ---------------- */
function yonlendir() {
  if (aktifTemizle) { aktifTemizle(); aktifTemizle = null; }
  document.body.classList.remove("menu-acik", "genis-icerik");
  const tam = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
  const h = tam.split("?")[0];
  const [a, b, c] = h.split("/");
  const sorgu = new URLSearchParams(tam.split("?")[1] || "");
  navAktif(h); KABUK.altAktif();
  window.scrollTo(0, 0);
  baslikYaz("");   // 7.0: başlığı yazmayan sayfalarda bir önceki sayfanın adı konum izinde kalmasın
  if (!a) return sayfaBugun();
  if (a === "kutuphane") return sayfaKutuphane();
  if (a === "yollar") return sayfaYollar(b);
  if (a === "arsiv") return sayfaArsiv();
  if (a === "kitap" && D.kitaplar[b]) return sayfaKitap(b);
  if (a === "modul" && MOD[b]) { if (sorgu.has("ders")) bekleyenDers = +sorgu.get("ders"); return sayfaModul(MOD[b], c || "ogren"); }
  if (a === "oku" && D.kitaplar[b]?.okuyucu) return sayfaOku(b, c);
  if (a === "test") return sayfaTestMerkezi();
  if (a === "kartlar" && b === "tur") return sayfaKartTuru(sorgu.get("ek"));
  if (a === "kartlar") return sayfaKartlar(b);
  if (a === "atlas") { document.body.classList.add("genis-icerik"); return sayfaAtlas(); }
  if (a === "okuma" && typeof sayfaOkuma === "function") return sayfaOkuma(b);
  if (a === "ara") return sayfaAra();
  if (a === "alintilar") return sayfaAlintilar(b);
  if (a === "istatistik") return sayfaIstatistik();
  if (a === "ayarlar") return sayfaAyarlar();
  sayfaBugun();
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
  if (!P.ayarlar.tema_v6) { if (!P.ayarlar.tema || P.ayarlar.tema === "koyu") P.ayarlar.tema = "obsidian"; P.ayarlar.tema_v6 = 1; kaydet(); }
  if (!P.ayarlar.tm67) { P.ayarlar.tema = "tm"; P.ayarlar.tm67 = 1; kaydet(); }   // 6.7: Trader Math görünümüne bir kez geçilir; eski temalar Ayarlar > Görünüm'de duruyor
  if (P.ayarlar.dil) DIL.ayarla(P.ayarlar.dil, true); else P.ayarlar.dil = DIL.get();
  D.moduller.forEach((m) => MOD[m.id] = m);
  const d = DIL.get();
  if (d.ders !== "tr" || d.soru !== "tr" || d.aciklama !== "tr") await enYukle(); else enYukle().then(() => { icerikDiliUygula(); });
  icerikDiliUygula();
  temaUygula(); yanCiz();
  document.getElementById("ust-dil").textContent = d.arayuz.toUpperCase();
  window.addEventListener("hashchange", yonlendir);
  // süreç yeniden başlatılırsa (Android arka plan, pencere kapanması) son ekrana dön
  window.addEventListener("hashchange", () => { try { localStorage.setItem("strategum_son_ekran", JSON.stringify({ h: location.hash, t: Date.now() })); } catch (e) { /* yok say */ } });
  try { const se = JSON.parse(localStorage.getItem("strategum_son_ekran") || "null"); if (!location.hash && se && se.h && Date.now() - se.t < 2 * 3600 * 1000) history.replaceState(null, "", se.h); } catch (e) { /* yok say */ }
  document.addEventListener("visibilitychange", () => { if (document.hidden) kaydet(true); });
  window.addEventListener("pagehide", () => kaydet(true));
  balonKur();
  yonlendir();
  surumIzle();
}
// tüm betikler (kavram.js dahil) yüklendikten sonra başla: geçersiz kılınan işlevler ilk çizimden önce hazır olur
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", baslat); else baslat();
