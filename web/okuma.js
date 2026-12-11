/* Beden Dili Okuma Testleri — görsellere bakarak gözlem soruları (ipuçlu, 4 seviye). */
const OKUMA_SEVIYE = ["", "Kolay", "Orta", "Zor", "Çok zor"];
const OKUMA_SEVIYE_ACK = ["", "Tek ve belirgin ipucu", "Ayrıntıya bak, benzerleri ayırt et", "İpuçlarını birlikte oku (küme, bağlam)", "İnce, çelişkili, maskelenmiş sinyaller"];
const OKUMA_KONU = {
  "eller": "Eller", "yüz": "Yüz", "gözler": "Gözler", "baş": "Baş", "duruş": "Duruş", "bacak-ayak": "Bacak & ayak",
  "mesafe-yönelim": "Mesafe & yönelim", "dokunma": "Dokunma", "kümeler": "Kümeler", "uyumsuzluk": "Uyumsuzluk",
  "flört": "Flört", "güç-statü": "Güç & statü", "savunma": "Savunma", "yalan-stres": "Yalan & stres",
  "sahiplenme": "Sahiplenme", "aynalama": "Aynalama",
};
const okumaSecim = (() => {
  const v = { seviye: [1, 2, 3, 4], konu: [], kitap: "", adet: 20, mod: "normal", filtre: "hepsi" };
  try { Object.assign(v, JSON.parse(localStorage.getItem("okuma_secim") || "{}")); } catch (e) { /* yok */ }
  return v;
})();
function okumaSecimKaydet() { try { localStorage.setItem("okuma_secim", JSON.stringify(okumaSecim)); } catch (e) { /* yok */ } }

function okumaIst(liste) {
  let cozulen = 0, d = 0, y = 0;
  for (const q of liste) { const s = P.sorular["ok:" + q.id]; if (s && s.d + s.y) { cozulen++; d += s.d; y += s.y; } }
  return { n: liste.length, cozulen, oran: d + y ? Math.round(d / (d + y) * 100) : null };
}

function okumaHavuz() {
  const S = okumaSecim;
  return (D.okuma || []).filter((q) =>
    S.seviye.includes(q.seviye) && (!S.konu.length || S.konu.includes(q.konu)) && (!S.kitap || q.kitap === S.kitap) &&
    (S.filtre === "hepsi" || (S.filtre === "yeni" && !P.sorular["ok:" + q.id]) || (S.filtre === "yanlis" && P.sorular["ok:" + q.id]?.hata)));
}

function sayfaOkuma() {
  const L = D.okuma || [];
  const S = okumaSecim;
  if (!L.length) { ana().innerHTML = `<div class="kart"><h2>Okuma testleri</h2><p class="soluk">Henüz okuma sorusu yüklenmedi.</p></div>`; return; }
  const konular = Object.keys(OKUMA_KONU).filter((k) => L.some((q) => q.konu === k));
  const kitaplar = [...new Set(L.map((q) => q.kitap))];
  const ist = okumaIst(L);
  const havuz = okumaHavuz();
  // önerilen seviye: oranı %80'in altında kalan ilk seviye
  let oneri = 1;
  for (let s = 1; s <= 4; s++) { const i = okumaIst(L.filter((q) => q.seviye === s)); oneri = s; if (i.oran === null || i.oran < 80 || i.cozulen < i.n * 0.6) break; }
  ana().innerHTML = `
  <div class="sayfa-ust"><div><h1>Beden Dili Okuma Testleri</h1>
    <p class="soluk">Resme bak, ipuçlarını yakala, yorumla. Gerekirse 💡 ipucu aç (ipucu kullanınca daha az XP). Her cevaptan sonra neye bakman gerektiğini ve gerçek hayatta bu ipucunu nasıl yakalayacağını görürsün.</p></div></div>
  <div class="okuma-seviyeler">${[1, 2, 3, 4].map((s) => { const l = L.filter((q) => q.seviye === s); const i = okumaIst(l); const sec = S.seviye.includes(s);
    return `<button class="okuma-seviye s${s} ${sec ? "secili" : ""}" data-sev="${s}">
      <span class="okuma-sev-ad">${OKUMA_SEVIYE[s]}${s === oneri ? ' <em>önerilen</em>' : ""}</span>
      <span class="soluk kucuk">${OKUMA_SEVIYE_ACK[s]}</span>
      <span class="okuma-sev-ist"><b>${i.cozulen}</b>/${i.n} çözüldü${i.oran !== null ? ` · %${i.oran} doğru` : ""}</span>
      <span class="ilerleme"><i style="width:${i.n ? Math.round(i.cozulen / i.n * 100) : 0}%"></i></span></button>`; }).join("")}</div>
  <div class="kart okuma-ayar">
    <div class="form-satir"><b>Konu</b><div class="etiketler">${konular.map((k) => `<button class="etiket ${S.konu.includes(k) ? "secili" : ""}" data-konu="${k}">${OKUMA_KONU[k]} <span class="soluk">${L.filter((q) => q.konu === k).length}</span></button>`).join("")}</div>
      <span class="soluk kucuk">Hiçbiri seçili değilse tüm konular.</span></div>
    <div class="form-satir"><b>Kaynak</b><select id="ok-kitap"><option value="">Tüm kitaplar</option>${kitaplar.map((k) => `<option value="${k}" ${S.kitap === k ? "selected" : ""}>${esc(D.kitaplar[k]?.ad || k)} (${L.filter((q) => q.kitap === k).length})</option>`).join("")}</select></div>
    <div class="form-satir"><b>Sorular</b><div class="etiketler">
      ${[["hepsi", "Hepsi"], ["yeni", "Görmediklerim"], ["yanlis", "Yanlışlarım"]].map(([k, a]) => `<button class="etiket ${S.filtre === k ? "secili" : ""}" data-filtre="${k}">${a}</button>`).join("")}</div></div>
    <div class="form-satir"><b>Soru sayısı</b><div class="etiketler">${[10, 20, 30, 50].map((n) => `<button class="etiket ${S.adet === n ? "secili" : ""}" data-adet="${n}">${n}</button>`).join("")}</div></div>
    <div class="form-satir"><b>Mod</b><div class="etiketler">
      <button class="etiket ${S.mod === "normal" ? "secili" : ""}" data-mod="normal">Alıştırma (ipucu + açıklama)</button>
      <button class="etiket ${S.mod === "sinav" ? "secili" : ""}" data-mod="sinav">Sınav (ipucu yok, sonuç sonda)</button></div></div>
    <div class="satir" style="margin-top:14px"><span class="soluk">${havuz.length} soru bu seçime uyuyor · toplam ${ist.n} soru, ${ist.cozulen} çözüldü${ist.oran !== null ? `, %${ist.oran} doğru` : ""}</span><span class="ara-bosluk"></span>
      <button class="dugme ana" id="ok-bas" ${havuz.length ? "" : "disabled"}>Teste başla</button></div>
  </div>`;
  const yenile = () => { okumaSecimKaydet(); sayfaOkuma(); };
  ana().querySelectorAll("[data-sev]").forEach((b) => b.onclick = () => {
    const s = +b.dataset.sev; S.seviye = S.seviye.includes(s) ? S.seviye.filter((x) => x !== s) : [...S.seviye, s].sort();
    if (!S.seviye.length) S.seviye = [s]; yenile(); });
  ana().querySelectorAll("[data-konu]").forEach((b) => b.onclick = () => { const k = b.dataset.konu; S.konu = S.konu.includes(k) ? S.konu.filter((x) => x !== k) : [...S.konu, k]; yenile(); });
  ana().querySelectorAll("[data-filtre]").forEach((b) => b.onclick = () => { S.filtre = b.dataset.filtre; yenile(); });
  ana().querySelectorAll("[data-adet]").forEach((b) => b.onclick = () => { S.adet = +b.dataset.adet; yenile(); });
  ana().querySelectorAll("[data-mod]").forEach((b) => b.onclick = () => { S.mod = b.dataset.mod; yenile(); });
  $("#ok-kitap").onchange = (e) => { S.kitap = e.target.value; yenile(); };
  $("#ok-bas").onclick = () => {
    // kolaydan zora sırala; aynı seviyede karıştır
    const secim = karistir(havuz).slice(0, S.adet).sort((a, b) => a.seviye - b.seviye);
    const ogeler = secim.map((q) => ({ tip: "gorsel", qid: "ok:" + q.id, q: { ...q, zorluk: q.seviye },
      m: { id: "okuma", kitap: q.kitap, baslik: "Okuma · " + (OKUMA_KONU[q.konu] || q.konu) } }));
    oturumBaslat({ baslik: `${t("Okuma testi")} — ${S.seviye.map((s) => t(OKUMA_SEVIYE[s])).join(", ")}`, ogeler, mod: S.mod });
  };
}
