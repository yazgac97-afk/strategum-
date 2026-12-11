/* Strategum — dil katmanı (arayüz TR/EN + içerik dili ayarları)
   Arayüz çevirisi: Türkçe kaynak metin anahtar olarak kullanılır (window.I18N_EN, i18n_en.js).
   Görünen metin düğümleri ve placeholder/title/aria-label öznitelikleri işlenir.
   İçerik (ders, soru, kitap metni) taşıyan kapsayıcılar data-icerik ile işaretlenir ve arayüz sözlüğüyle çevrilmez. */
(function () {
  const VARSAYILAN = { arayuz: "tr", ders: "tr", soru: "tr", aciklama: "tr", ai: "tr" };
  let ayar = Object.assign({}, VARSAYILAN);
  try { Object.assign(ayar, JSON.parse(localStorage.getItem("strategum_dil") || "{}")); } catch (e) { /* özel pencere */ }

  const SOZ = () => window.I18N_EN || {};
  const KALIP = () => window.I18N_EN_KALIP || [];
  const ATLA = new Set(["SCRIPT", "STYLE", "TEXTAREA", "CODE", "PRE", "NOSCRIPT"]);
  const OZNITELIK = ["placeholder", "title", "aria-label", "alt"];
  // içerik taşıyan kapsayıcılar (arayüz sözlüğü bunlara dokunmaz)
  const ICERIK = "[data-icerik], .ara-sonuc, .atlas figcaption, .alinti-kart blockquote, .alinti-kaynak, .alinti-not, .okuyucu-metin, #toc-liste, #ara-sonuc, .okuyucu-ilgili .etiket, .puf p, .durum, .soru-metni, .secenek span:not(.harf), .ipucu, .ai-mesaj, .ders-icindekiler, .eslesme button, .gunun-alintisi blockquote, .tablo td a, .po-metin, .modul-satir b, .modul-satir .alt";
  const islenen = new WeakMap();   // metin düğümü -> özgün TR metin

  function cevirMetin(tr) {
    if (ayar.arayuz !== "en" || !tr) return tr;
    const sade = tr.replace(/\s+/g, " ").trim();
    if (!sade) return tr;
    const s = SOZ();
    let en = s[sade];
    if (en == null) {
      for (const [re, fn] of KALIP()) {
        const m = re.exec(sade);
        if (m) { en = typeof fn === "function" ? fn(...m.slice(1)) : fn.replace(/\$(\d)/g, (_, i) => cevirMetin(m[+i] ?? "").trim() || (m[+i] ?? "")); break; }
      }
    }
    if (en == null) return tr;
    const bas = tr.match(/^\s*/)[0], son = tr.match(/\s*$/)[0];
    return bas + en + son;
  }
  window.t = function (tr, degisken) {
    let sonuc = cevirMetin(tr);
    if (degisken) for (const k in degisken) sonuc = sonuc.split("{" + k + "}").join(degisken[k]);
    return sonuc;
  };

  function icerikMi(el) {
    for (let e = el; e && e !== document.body; e = e.parentElement) {
      if (e.matches && (ATLA.has(e.tagName) || e.matches(ICERIK))) return true;
    }
    return false;
  }
  function dugumIsle(n) {
    if (n.nodeType === 3) {
      const ozgun = islenen.has(n) ? islenen.get(n) : n.nodeValue;
      if (!/\S/.test(ozgun)) return;
      if (n.parentElement && icerikMi(n.parentElement)) return;
      const yeni = cevirMetin(ozgun);
      if (yeni !== ozgun) { islenen.set(n, ozgun); if (n.nodeValue !== yeni) n.nodeValue = yeni; }
      else if (islenen.has(n) && n.nodeValue !== ozgun) n.nodeValue = ozgun;
      return;
    }
    if (n.nodeType !== 1 || ATLA.has(n.tagName) || n.matches(ICERIK) || (n.parentElement && icerikMi(n.parentElement))) return;
    for (const a of OZNITELIK) {
      if (!n.hasAttribute(a)) continue;
      const anahtar = "data-tr-" + a;
      const ozgun = n.getAttribute(anahtar) ?? n.getAttribute(a);
      const yeni = cevirMetin(ozgun);
      if (yeni !== ozgun) { n.setAttribute(anahtar, ozgun); n.setAttribute(a, yeni); }
      else if (n.hasAttribute(anahtar)) { n.setAttribute(a, ozgun); n.removeAttribute(anahtar); }
    }
    const w = document.createTreeWalker(n, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, {
      acceptNode: (x) => (x.nodeType === 1 && (ATLA.has(x.tagName) || x.matches(ICERIK))) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
    });
    let x = w.nextNode();
    while (x) {
      if (x.nodeType === 3) dugumIsle(x);
      else for (const a of OZNITELIK) if (x.hasAttribute(a)) {
        const anahtar = "data-tr-" + a; const ozgun = x.getAttribute(anahtar) ?? x.getAttribute(a); const yeni = cevirMetin(ozgun);
        if (yeni !== ozgun) { x.setAttribute(anahtar, ozgun); x.setAttribute(a, yeni); }
        else if (x.hasAttribute(anahtar)) { x.setAttribute(a, ozgun); x.removeAttribute(anahtar); }
      }
      x = w.nextNode();
    }
  }
  let calisiyor = false;
  const gozcu = new MutationObserver((kayitlar) => {
    if (calisiyor) return;
    calisiyor = true;
    try {
      for (const k of kayitlar) {
        if (k.type === "characterData") { if (!islenen.has(k.target) || k.target.nodeValue !== cevirMetin(islenen.get(k.target))) { islenen.delete(k.target); dugumIsle(k.target); } }
        else if (k.type === "attributes") { if (!k.attributeName.startsWith("data-tr-")) { k.target.removeAttribute("data-tr-" + k.attributeName); dugumIsle(k.target); } }
        else k.addedNodes.forEach(dugumIsle);
      }
    } finally { gozcu.takeRecords(); calisiyor = false; }
  });
  function tumunuIsle() { calisiyor = true; try { dugumIsle(document.body); document.title = cevirMetin(document.title); } finally { gozcu.takeRecords(); calisiyor = false; } }
  function baslat() {
    document.documentElement.lang = ayar.arayuz;
    tumunuIsle();
    gozcu.observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: OZNITELIK });
  }
  if (document.body) baslat(); else document.addEventListener("DOMContentLoaded", baslat);

  window.DIL = {
    get: () => Object.assign({}, ayar),
    arayuz: () => ayar.arayuz,
    ayarla(yeni, sessiz) {
      Object.assign(ayar, yeni);
      try { localStorage.setItem("strategum_dil", JSON.stringify(ayar)); } catch (e) { /* yok say */ }
      document.documentElement.lang = ayar.arayuz;
      tumunuIsle();
      if (!sessiz) window.dispatchEvent(new CustomEvent("dil-degisti", { detail: Object.assign({}, ayar) }));
    },
    cevirMetin,
  };
})();
