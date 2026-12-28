/* Strategum — kavram dersleri: Öğren → Hatırla → Ayırt et → Uygula → Sonra tekrar et.
   Mevcut sayfalara dokunmaz; yeni rota (#/kavram), Bugün kartı, ASE temaları ve tek dokunuşla tema geçişi ekler.
   İlerleme yalnız yeni anahtarlara yazılır: P.kavramlar, P.kendi_kartlar. Var olan kayıtların biçimi değişmez. */

const KV_ADIMLAR = [["ogren", "Öğren"], ["hatirla", "Hatırla"], ["ayirt", "Ayırt et"], ["uygula", "Uygula"], ["tekrar", "Sonra tekrar et"]];
const KV_KANIT = [["okundu", "Okundu"], ["ipuclu", "İpucuyla çözüldü"], ["yardimsiz", "Yardımsız çözüldü"], ["farkli", "Farklı örnekte hatırlandı"]];
const KV_SIRA = { okundu: 1, ipuclu: 2, yardimsiz: 3, farkli: 4 };
const KV_OZGUN = `<span class="kv-etiket ozgun" title="Bu örnek Strategum için yazıldı; kitaptan alıntı değildir.">Strategum özgün örneği · kitaptan alıntı değildir</span>`;

const kvBul = (id) => (window.KAVRAMLAR || []).find((k) => k.id === id);
function kvp(id) {
  P.kavramlar ||= {};
  const v = (P.kavramlar[id] ||= { baslangic: null, son: null, konum: {}, kanit: {}, yazilar: {}, sebepler: {}, xp: {}, not: "" });
  v.konum ||= {}; v.kanit ||= {}; v.yazilar ||= {}; v.sebepler ||= {}; v.xp ||= {};
  return v;
}
const kvBasladi = (id) => !!(P.kavramlar && P.kavramlar[id] && P.kavramlar[id].baslangic);

/* ---------- kanıt kaydı (tek yerden; aynı öğe için XP yalnız bir kez) ---------- */
let kvKanal = null;
try { kvKanal = typeof BroadcastChannel === "function" ? new BroadcastChannel("strategum") : null; } catch (e) { kvKanal = null; }
function kvYay(mesaj) { try { kvKanal && kvKanal.postMessage(mesaj); } catch (e) { /* yok say */ } }
function kanitYaz(kid, anahtar, tur, dogru) {
  const kv = kvp(kid); const g = bugun();
  if (!kv.baslangic) kv.baslangic = g;
  const e = (kv.kanit[anahtar] ||= { tur: null, d: 0, y: 0 });
  if (dogru) { e.d++; if (!e.tur || KV_SIRA[tur] > KV_SIRA[e.tur]) e.tur = tur; e.hata = false; }
  else { e.y++; if (tur !== "okundu") e.hata = true; }
  e.t = g; kv.son = g;
  let xp = 0;
  if (dogru && !kv.xp[anahtar]) { kv.xp[anahtar] = 1; xp = tur === "okundu" ? 3 : tur === "ipuclu" ? 3 : 6; }
  kvYay({ tur: "kavram", id: kid, anahtar, e, xp: !!kv.xp[anahtar] });
  if (xp) xpEkle(xp); else kaydet();
}
function kvSayac(kid) {
  const kv = P.kavramlar?.[kid]; const s = { okundu: 0, ipuclu: 0, yardimsiz: 0, farkli: 0, hata: 0, deneme: 0 };
  if (!kv) return s;
  for (const e of Object.values(kv.kanit || {})) { if (e.tur) s[e.tur]++; if (e.hata) s.hata++; s.deneme += (e.d || 0) + (e.y || 0); }
  return s;
}

/* ---------- öğe listeleri (adım tamamlama ve bağlam için) ---------- */
function kvOgeler(K, adim) {
  if (adim === "ogren") return ["ogren"];
  if (adim === "hatirla") return [K.hatirla.id];
  if (adim === "ayirt") return [...K.sahne.adimlar.map((a) => `${K.sahne.id}:${a.id}`), ...K.siniflandir.setler.map((s) => s.id)];
  if (adim === "uygula") return K.uygula.map((u) => u.id);
  if (adim === "tekrar") return K.gecikmeli.map((g) => g.id);
  return [];
}
function kvAdimBitti(K, adim) {
  const kv = P.kavramlar?.[K.id]; if (!kv) return false;
  const l = kvOgeler(K, adim);
  return adim === "tekrar" ? l.some((k) => kv.kanit[k]?.tur) : l.every((k) => kv.kanit[k]?.tur);
}
function kvSonrakiAdim(K) {
  if (!kvBasladi(K.id)) return "ogren";
  const kv = kvp(K.id);
  if (kv.konum.adim && !kvAdimBitti(K, kv.konum.adim)) return kv.konum.adim;
  return (KV_ADIMLAR.find(([a]) => !kvAdimBitti(K, a)) || ["tekrar"])[0];
}
const kvGecikmeAcik = (K) => { const kv = P.kavramlar?.[K.id]; return !!(kv && kv.baslangic && kv.baslangic < bugun()); };

function kvKaynakHtml(kaynak) {
  return (kaynak || []).map(([mid, i]) => { const m = MOD[mid]; if (!m || !m.dersler[i]) return "";
    return `<a class="kv-etiket kitap" href="#/modul/${mid}/ogren?ders=${i}" title="Kitap kaynağı: dersi aç">📖 ${esc(kitapAd(m.kitap))} — ${esc(m.dersler[i].baslik)}</a>`; }).join(" ");
}
function kvBagliDersler(K) {
  const l = []; const gor = new Set();
  for (const d of K.derin) for (const [mid, i] of d.kaynak || []) { const k = mid + ":" + i; if (!gor.has(k)) { gor.add(k); l.push([mid, i]); } }
  for (const [mid, i] of K.karsi_ornek.kaynak || []) { const k = mid + ":" + i; if (!gor.has(k)) { gor.add(k); l.push([mid, i]); } }
  return l.filter(([mid, i]) => MOD[mid]?.dersler[i]);
}

/* ---------- AI bağlamı ---------- */
let kvAktif = null;   // { K, adim, oge: {anahtar, metin}, sonCevap }
window.kavramBaglam = function (id) {
  const K = kvBul(id); if (!K) return "";
  const kv = P.kavramlar?.[id]; const s = kvSayac(id);
  let t = `Kullanıcı Strategum'da "${K.baslik}" kavram dersinde (id ${K.id}). Öğrenme döngüsü: Öğren → Hatırla → Ayırt et → Uygula → Sonra tekrar et.
Hedef: ${K.hedef}
Kısa açıklama: ${K.kisa}
Kural: ${K.kural.ifade} Koşul: ${K.kural.kosul} İstisna: ${K.kural.istisna}
Kitap bağlantıları: ${kvBagliDersler(K).map(([mid, i]) => `[[kaynak:${MOD[mid].kitap}/ders:${mid}:${i}]] ${MOD[mid].dersler[i].baslik}`).join("; ")}
Sahne örnekleri ve sorular "Strategum özgün örneği"dir, kitap alıntısı değildir.
Kanıt durumu (uygulamanın kaydı): okundu ${s.okundu}, ipucuyla çözülen ${s.ipuclu}, yardımsız çözülen ${s.yardimsiz}, farklı örnekte hatırlanan ${s.farkli}, hatalı kalan ${s.hata}. Az veri varken ustalık iddia etme.`;
  if (kvAktif && kvAktif.K.id === id) {
    t += `\nŞu anki adım: ${(KV_ADIMLAR.find(([a]) => a === kvAktif.adim) || [])[1] || kvAktif.adim}.`;
    if (kvAktif.oge) t += `\nEkrandaki soru/öğe:\n${kvAktif.oge.metin}${kvAktif.oge.cevaplandi ? "\n(Kullanıcı bu öğeyi cevapladı; çözüm ekranda görünüyor.)" : "\n(Kullanıcı henüz cevaplamadı: cevabı ya da doğru şıkkı söyleme.)"}`;
    if (kvAktif.sonCevap) t += `\nSon cevap: ${kvAktif.sonCevap}`;
  }
  if (kv?.yazilar?.[K.hatirla.id]) t += `\nKullanıcının hatırlama cevabı (kendi notu): ${kv.yazilar[K.hatirla.id].slice(0, 1200)}`;
  return t;
};
const KV_OGRETMEN = [
  ["ogret", "Bana öğret", "Kavramı adım adım öğret: bir cümlelik tanım, kural ve koşulu, sonra tek bir örnek. Her adımdan sonra tek bir kısa kontrol sorusu sor ve cevabımı bekle. Uzun ders anlatma."],
  ["ipucu", "İpucu ver", "Ekrandaki soru için yalnızca BİR ipucu ver; doğru cevabı ya da şıkkı söyleme. Bu sohbette aynı soru için ikinci kez ipucu istersem daha belirgin bir ipucu ver; üçüncüde çözümü gerekçesiyle anlat."],
  ["neden", "Neden bu cevap?", "Son cevapladığım öğenin beklenen cevabının neden doğru olduğunu, diğer seçeneklerin her birinin neden zayıf olduğunu açıkla ve kuralla bağla."],
  ["ornek", "Örnek ve karşı örnek", "Bu kavram için uygulamadakilerden farklı, günlük hayattan bir örnek ve kuralın işlemediği bir karşı örnek üret. Bunların senin ürettiğin örnekler olduğunu açıkça belirt."],
  ["sozlu", "Beni sözlü gibi çalıştır", "Sözlü sınav yapan bir hoca gibi bana tek tek soru sor, her seferinde cevabımı bekle, değerlendir ve sonra bir sonraki soruya geç. Cevabı ben vermeden söyleme."],
  ["karsilastir", "Yazarları karşılaştır", "Bu kavramı Pease (beden), Karanlık Psikoloji (karanlik) ve Hughes (nlp) nasıl ele alıyor? kitaplarda_ara ile kontrol et, her yazarın görüşünü kaynak etiketiyle ver, nerede ayrıştıklarını söyle. Kitapta bulamadığın şeyi söyleme."],
  ["ezber", "Ezberlememe yardım et", "Kuralı akılda tutmam için kısa bir hatırlatıcı cümle ve 3 hızlı soru-cevap kartı öner. Kartları 'Ön: … / Arka: …' biçiminde yaz."],
  ["sina", "Yeni durumda sına", "Uygulamadakilerden farklı yeni bir sahne yaz ve benden gözlemi, en az iki olası yorumu ve bilinmeyeni ayırmamı iste. Cevabımı bekle, sonra değerlendir."],
  ["ozet", "Ders sonunda özetle", "Bu dersi 5 maddede özetle ve bağlamdaki kanıt durumuma göre neyi tekrar etmem gerektiğini söyle. Veri azsa ustalık iddia etme."],
];

/* ---------- sayfa ---------- */
function sayfaKavramlar() {
  baslikYaz("Kavram dersleri");
  const L = window.KAVRAMLAR || [];
  ana().innerHTML = `<div class="ust"><div><span class="ust-etiket">Akademi</span><h1>Kavram dersleri</h1>
    <p class="soluk">Her kavram beş adımda çalışılır: öğren, kitaba bakmadan hatırla, benzer durumlardan ayırt et, yeni bir durumda uygula ve ertesi gün farklı bir örnekte yeniden sına.</p></div></div>
    <div class="izgara otomatik">${L.map((K) => { const s = kvSayac(K.id); const sonraki = kvSonrakiAdim(K); const bas = kvBasladi(K.id);
      return `<a class="kart tik" href="#/kavram/${K.id}/${sonraki}" style="--kitap:${D.kitaplar[K.kitap]?.renk || "var(--brand-accent)"}">
        <span class="soluk kucuk">~${K.sure_dk} dk · ${KV_ADIMLAR.length} adım${K.dil === "tr" ? " · yalnız Türkçe" : ""}</span>
        <h3 style="margin:4px 0 6px" data-icerik>${esc(K.baslik)}</h3><p class="soluk kucuk" style="margin:0 0 10px" data-icerik>${esc(K.hedef)}</p>
        <div class="kv-kanit">${bas ? KV_KANIT.map(([k, a]) => `<div><span>${a}</span><span class="mono">${s[k]}</span></div>`).join("") : `<div><span class="soluk">Henüz başlamadın</span></div>`}</div>
        <span class="dugme ${bas ? "" : "ana"} kucuk" style="margin-top:10px">${bas ? "Devam et · " + KV_ADIMLAR.find(([a]) => a === sonraki)[1] : "Başla"}</span></a>`; }).join("")}</div>`;
}

function sayfaKavram(id, adim) {
  const K = kvBul(id);
  if (!K) return sayfaKavramlar();
  if (!KV_ADIMLAR.some(([a]) => a === adim)) adim = kvSonrakiAdim(K);
  document.body.classList.add("kavram-sayfa");
  const onceki = aktifTemizle;
  const tusTemizle = kvTusKur();
  aktifTemizle = () => { document.body.classList.remove("kavram-sayfa"); tusTemizle(); kvAktif = null; if (onceki) onceki(); };
  baslikYaz(K.baslik);
  const kv = kvp(id);
  if (kv.konum.adim !== adim) { kv.konum.adim = adim; if (kvBasladi(id)) kaydet(); }
  kvAktif = { K, adim, oge: null, sonCevap: null };
  const dil = DIL.get();
  const yalnizTr = K.dil === "tr" && (dil.ders !== "tr" || dil.soru !== "tr");
  const sira = KV_ADIMLAR.findIndex(([a]) => a === adim);
  ana().innerHTML = `<div class="kv-duzen">
    <aside class="kv-dizin" aria-label="Ders adımları"><div class="kart">
      <div class="kv-dizin-baslik"><span class="ust-etiket">Kavram dersi</span><p style="margin:4px 0 10px;font-weight:600" data-icerik>${esc(K.baslik)}</p></div>
      <ol>${KV_ADIMLAR.map(([a, ad], i) => `<li><button type="button" data-adim="${a}" class="${a === adim ? "aktif" : ""} ${kvAdimBitti(K, a) ? "bitti" : ""}" ${a === adim ? 'aria-current="step"' : ""}><span class="no">${kvAdimBitti(K, a) ? "✓" : i + 1}</span><span>${ad}</span></button></li>`).join("")}</ol>
    </div><a class="dugme kucuk hayalet" href="#/kavram">‹ Tüm kavramlar</a></aside>
    <section class="kv-govde" id="kv-govde">
      <div class="kv-adim-ust"><span class="ust-etiket">${sira + 1} / ${KV_ADIMLAR.length} · ${KV_ADIMLAR[sira][1]}</span><span class="ara-bosluk"></span>
        ${yalnizTr ? `<span class="etiket dil" title="Bu kavram dersi şimdilik yalnız Türkçe hazır. Dil ayarın değişmedi; ilerleme dilden bağımsız tek kayıtta tutulur.">Yalnız TR</span>` : ""}
        <span class="soluk kucuk">${(() => { const kalan = KV_ADIMLAR.filter(([a]) => !kvAdimBitti(K, a)).length; const dk = Math.max(1, Math.round(K.sure_dk * kalan / KV_ADIMLAR.length)); return kalan ? `Ders ~${K.sure_dk} dk · kalan ~${dk} dk` : `Ders ~${K.sure_dk} dk · adımlar tamam`; })()}</span></div>
      <h1 data-icerik style="margin:0">${esc(K.baslik)}</h1>
      <nav class="kv-mobil-adim" aria-label="Ders adımları"><ol>${KV_ADIMLAR.map(([a, ad], i) => `<li><button type="button" class="${a === adim ? "aktif" : ""} ${kvAdimBitti(K, a) ? "bitti" : ""}" data-adim="${a}" ${a === adim ? 'aria-current="step"' : ""}><span class="no">${kvAdimBitti(K, a) ? "✓" : i + 1}</span><span>${ad}</span></button></li>`).join("")}</ol></nav>
      <div id="kv-adim"></div>
      <div class="kv-alt">
        ${sira > 0 ? `<button class="dugme" data-adim="${KV_ADIMLAR[sira - 1][0]}">‹ ${KV_ADIMLAR[sira - 1][1]}</button>` : "<span></span>"}
        ${sira < KV_ADIMLAR.length - 1 ? (kvAdimBitti(K, adim) ? `<button class="dugme" data-adim="${KV_ADIMLAR[sira + 1][0]}" id="kv-sonraki">${KV_ADIMLAR[sira + 1][1]} ›</button>` : `<span class="soluk kucuk">Başka adıma yukarıdaki adım listesinden geçebilirsin.</span>`) : `<a class="dugme" href="#/kavram">Tüm kavramlar</a>`}
      </div>
    </section>
    <aside class="kv-yan" id="kv-yan"></aside></div>`;
  ana().querySelectorAll("[data-adim]").forEach((b) => b.onclick = () => {
    const o = kvAktif?.oge;   // 6.5: yarım kalan soru sessizce atlanmaz; seçimler taslakta kalır, çözülmüş sayılmaz
    if (b.dataset.adim !== adim && o && !o.cevaplandi && o.secimVar && !confirm("Bu soruyu henüz kontrol etmedin. Seçimlerin saklanır ama soru çözülmüş sayılmaz. Başka adıma geçilsin mi?")) return;
    location.hash = `#/kavram/${id}/${b.dataset.adim}`;
  });
  const kap = document.getElementById("kv-adim");
  ({ ogren: kvOgren, hatirla: kvHatirla, ayirt: kvAyirt, uygula: kvUygula, tekrar: kvTekrar })[adim](K, kap);
  kvYanCiz(K);
}

function kvYanCiz(K) {
  const y = document.getElementById("kv-yan"); if (!y) return;
  const s = kvSayac(K.id); const kv = P.kavramlar?.[K.id];
  const yeterli = s.deneme >= 8;
  y.innerHTML = `<div class="kart"><h3>Öğrenme kanıtı</h3>
      <div class="kv-kanit">${KV_KANIT.map(([k, a]) => `<div><span>${a}</span><span class="mono">${k === "okundu" ? (s.okundu ? "✓" : "–") : s[k]}</span></div>`).join("")}
      ${s.hata ? `<div><span style="color:var(--status-error)">Hatalı kalan</span><span class="mono">${s.hata}</span></div>` : ""}</div>
      <p class="soluk kucuk" style="margin:8px 0 0">${yeterli ? "Sayılar yalnız kaydedilen cevaplardan gelir; ustalık yüzdesi hesaplanmaz." : "Ustalık hakkında konuşmak için henüz yeterli veri yok."}</p></div>
    <div class="kart"><h3>Öğretmen <span class="kv-etiket ai" style="text-transform:none;letter-spacing:0">✦ Model üretimi</span></h3>
      <div class="kv-ai-eylem">${KV_OGRETMEN.map(([k, a]) => `<button type="button" class="dugme kucuk" data-ogretmen="${k}">${a}</button>`).join("")}</div>
      <p class="soluk kucuk" style="margin:8px 0 0">Asistan bu dersi ve ekrandaki soruyu bağlam olarak alır; panelde her parçayı ayrı ayrı kaldırabilirsin.</p></div>
    <div class="kart"><h3>Kitap kaynakları</h3>${kvBagliDersler(K).map(([mid, i]) => `<a class="bag" href="#/modul/${mid}/ogren?ders=${i}"><span>${esc(kitapAd(MOD[mid].kitap))}</span><b data-icerik>${esc(MOD[mid].dersler[i].baslik)}</b></a>`).join("")}
      <a class="bag" href="#/okuma"><span>Pratik</span><b>Gözlem testleri (görsellerle)</b></a></div>
    <div class="kart"><h3>Notum <span class="kv-etiket not" style="text-transform:none;letter-spacing:0">Kullanıcı notu</span></h3>
      <textarea class="kv-yazi" id="kv-not" placeholder="Bu kavramla ilgili kendi notun…" style="min-height:80px">${esc(kv?.not || "")}</textarea></div>`;
  y.querySelectorAll("[data-ogretmen]").forEach((b) => b.onclick = () => kvOgretmen(K, b.dataset.ogretmen));
  const n = document.getElementById("kv-not");
  let zz; n.oninput = () => { clearTimeout(zz); zz = setTimeout(() => { const v = kvp(K.id); v.not = n.value; if (!v.baslangic) v.baslangic = bugun(); kaydet(); }, 500); };
}
function kvOgretmen(K, k) {
  const e = KV_OGRETMEN.find((x) => x[0] === k); if (!e) return;
  if (k === "ipucu" && kvAktif?.oge && !kvAktif.oge.cevaplandi && kvAktif.oge.ipucuIsle) kvAktif.oge.ipucuIsle(1, true);   // asistan ipucu verdiyse öğe "ipucuyla" sayılır
  if (!window.asistanGonder) return bildir("Asistan yüklenemedi");
  const ekler = [{ tur: "kavram", ad: K.baslik, metin: `${K.kural.ifade} — ${K.kural.kosul}` }];
  if (kvAktif?.oge) ekler.push({ tur: "soru", ad: kvAktif.oge.ad || "Ekrandaki öğe", metin: kvAktif.oge.metin });
  window.asistanGonder(e[1] + (kvAktif?.oge && ["ipucu", "neden"].includes(k) ? ` (${kvAktif.oge.ad || "ekrandaki soru"})` : ""), { ogretmen: { ad: e[1], talimat: e[2] }, ekler });
}

/* ---------- ortak: ipucu ve geri bildirim ---------- */
function kvIpucuKutu(ipuclari, cozumHtml, durum) {   // durum: {seviye, cozum}
  return `<div class="satir" style="gap:6px"><button type="button" class="dugme kucuk" data-ipucu>${durum.cozum ? "Çözüm gösterildi" : durum.seviye >= ipuclari.length ? "Çözümü göster" : durum.seviye ? `Bir ipucu daha (${durum.seviye}/${ipuclari.length})` : "💡 İpucu"}</button>
    <span class="soluk kucuk">${durum.seviye ? "Bu öğe “ipucuyla çözüldü” olarak kaydedilecek." : "İpucu kullanmadan çözersen “yardımsız” sayılır."}</span></div>
    <div data-ipucu-alan>${ipuclari.slice(0, durum.seviye).map((t, i) => `<div class="kv-ipucu"><b>İpucu ${i + 1}:</b> <span data-icerik>${esc(t)}</span></div>`).join("")}${durum.cozum ? `<div class="kv-ipucu"><b>Çözüm:</b> ${cozumHtml}<br><span class="soluk kucuk">Çözümü gördükten sonra verilen cevap çözülmüş sayılmaz; yarın yeniden gelir.</span></div>` : ""}</div>`;
}
function kvSebepHtml(kv, anahtar) {
  const sec = kv.sebepler[anahtar];
  return `<div class="kv-sebep"><span class="soluk kucuk">İstersen nedenini işaretle (zorunlu değil):</span>${HATA_SEBEPLERI.map(([v, a]) => `<button type="button" data-kvsebep="${v}" class="${sec === v ? "aktif" : ""}">${a}</button>`).join("")}</div>`;
}
function kvSebepBagla(kap, K, anahtar) {
  kap.querySelectorAll("[data-kvsebep]").forEach((b) => b.onclick = () => {
    const kv = kvp(K.id); const ayni = kv.sebepler[anahtar] === b.dataset.kvsebep;
    if (ayni) delete kv.sebepler[anahtar]; else kv.sebepler[anahtar] = b.dataset.kvsebep;
    kap.querySelectorAll("[data-kvsebep]").forEach((x) => x.classList.toggle("aktif", !ayni && x === b)); kaydet();
  });
}
function kvGeriHtml({ dogru, kendi, beklenen, neden, K, derste }) {
  // 6.5 (S05): doğru cevapta seçilen cevap bir kez, belirleyici neden ve kaynak; yanlışta seçilen, beklenen ve kural
  const tek = dogru && (kendi === beklenen || !beklenen);
  return `<div class="kv-geri ${dogru ? "iyi" : "kotu"}" role="status"><h4 style="color:${dogru ? "var(--status-success)" : "var(--status-error)"}">${dogru ? "✓ Doğru" : "✗ Henüz değil"}</h4>
    <dl>${tek ? `<dt>Cevabın</dt><dd data-icerik>${kendi}</dd>` : `<dt>Senin seçimin</dt><dd data-icerik>${kendi}</dd><dt>Beklenen</dt><dd data-icerik>${beklenen}</dd>`}
    <dt>Belirleyici neden</dt><dd data-icerik>${esc(neden)}</dd>${dogru ? "" : `<dt>İlgili kural</dt><dd data-icerik>${esc(K.kural.ifade)}</dd>`}</dl>
    <div class="satir" style="margin-top:8px">${derste ? `<a class="dugme kucuk" href="#/kavram/${K.id}/ogren">Derste aç</a>` : ""}${kvKaynakHtml((K.derin[1] || {}).kaynak?.slice(0, 1))}</div></div>`;
}

/* ---------- 1. Öğren ---------- */
function kvOgren(K, kap) {
  const kv = kvp(K.id);
  kvAktif.oge = null;
  kap.innerHTML = `<div class="kart"><span class="ust-etiket">Hedef</span><p style="margin:6px 0 0;font-weight:600" data-icerik>${esc(K.hedef)}</p></div>
    <div class="kart okuma-metni"><p data-icerik>${esc(K.kisa)}</p></div>
    <div class="kv-kural"><b>Kural</b><span data-icerik>${esc(K.kural.ifade)}</span>
      <p class="kucuk" style="margin:8px 0 0"><b style="display:inline">Ne zaman:</b> <span data-icerik>${esc(K.kural.kosul)}</span></p>
      <p class="kucuk" style="margin:6px 0 0"><b style="display:inline">İstisna:</b> <span data-icerik>${esc(K.kural.istisna)}</span></p></div>
    <div class="izgara iki">
      <div class="kart"><div class="satir"><b>Örnek</b>${KV_OZGUN}</div><p class="okuma-metni" style="margin:8px 0 0" data-icerik>${esc(K.ornek.metin)}</p></div>
      <div class="kart"><div class="satir"><b>Karşı örnek</b>${KV_OZGUN}</div><p class="okuma-metni" style="margin:8px 0 0" data-icerik>${esc(K.karsi_ornek.metin)}</p>
        <div class="satir" style="margin-top:6px">${kvKaynakHtml(K.karsi_ornek.kaynak)}</div></div></div>
    <details class="kart" ${kv.konum.derin ? "open" : ""} id="kv-derin"><summary style="cursor:pointer;font-weight:600">Derin açıklama · kitaplarla bağlantı</summary>
      ${K.derin.map((d) => `<h3 style="margin:14px 0 6px">${esc(d.baslik)}</h3><div class="okuma-metni"><p data-icerik>${esc(d.metin)}</p></div>
        ${d.kaynak ? `<div class="satir">${kvKaynakHtml(d.kaynak)}</div>` : `<span class="kv-etiket ai" style="color:var(--foreground-muted)">Strategum açıklaması</span>`}`).join("")}
    </details>
    <div class="satir"><span class="soluk kucuk">${kv.kanit.ogren ? "Bu adımı okudun." : "Okuyunca devam et; sonraki adımda kitaba bakmadan hatırlayacaksın."}</span><span class="ara-bosluk"></span>
      <button class="dugme ana" id="kv-okudum">${kv.kanit.ogren ? "Hatırla adımına geç ›" : "Okudum, hatırlamaya geç ›"}</button></div>`;
  document.getElementById("kv-derin").ontoggle = (e) => { kvp(K.id).konum.derin = e.target.open; };
  document.getElementById("kv-okudum").onclick = () => {
    if (!kvp(K.id).kanit.ogren) kanitYaz(K.id, "ogren", "okundu", true);
    location.hash = `#/kavram/${K.id}/hatirla`;
  };
}

/* ---------- 2. Hatırla ---------- */
function kvHatirla(K, kap) {
  const H = K.hatirla; const kv = kvp(K.id);
  const d = { seviye: 0, cozum: false, kontrol: false, isaret: new Set(), bitti: !!kv.kanit[H.id]?.tur && false };
  const ciz = () => {
    kvAktif.oge = { ad: "Hatırlama sorusu", metin: H.soru, cevaplandi: d.kontrol, ipucuIsle: (n) => { d.seviye = Math.max(d.seviye, n); ciz(); } };
    const e = kv.kanit[H.id];
    kap.innerHTML = `<div class="kart"><span class="ust-etiket">Kitaba bakmadan</span><h2 style="margin:6px 0 10px;font-size:1.2rem" data-icerik>${esc(H.soru)}</h2>
      <textarea class="kv-yazi" id="kv-h-yazi" placeholder="Kendi cümlelerinle yaz… (taslak otomatik saklanır)" ${d.kontrol ? "readonly" : ""}>${esc(kv.yazilar[H.id] || "")}</textarea>
      ${e?.tur ? `<p class="soluk kucuk" style="margin:6px 0 0">Daha önce: ${KV_KANIT.find(([k]) => k === e.tur)[1]} (${e.t}). İstersen yeniden yaz.</p>` : ""}
      <div style="margin-top:10px">${d.kontrol ? "" : kvIpucuKutu(H.ipuclari, `<ul style="margin:4px 0 0">${H.beklenen.map((b) => `<li data-icerik>${esc(b)}</li>`).join("")}</ul>`, d)}</div>
      ${d.kontrol ? `<div class="kv-geri" style="margin-top:10px"><h4>Beklenen noktalar — yazdıklarını işaretle</h4>
          <p class="soluk kucuk" style="margin:0 0 8px">Uygulama cevabını yorumlamaz; hangi noktayı gerçekten yazdığına sen karar verirsin.</p>
          <div class="kv-liste">${H.beklenen.map((b, i) => `<button type="button" class="kv-secenek ${d.isaret.has(i) ? "isaretli" : ""}" data-nokta="${i}"><span class="kutu">${d.isaret.has(i) ? "✓" : ""}</span><span data-icerik>${esc(b)}</span></button>`).join("")}</div>
          <div class="satir" style="margin-top:10px"><button class="dugme ana" id="kv-h-degerlendir">Kaydet</button><button class="dugme" id="kv-h-ai">✦ Öğretmen değerlendirsin</button><button class="dugme hayalet" id="kv-h-yeniden">Yeniden yaz</button></div></div>`
        : `<div class="satir" style="margin-top:10px"><span class="ara-bosluk"></span><button class="dugme ana" id="kv-h-kontrol">Beklenenle karşılaştır</button></div>`}</div>
      <div class="kart"><b>İstersen kuralı kendi cümlenle yaz</b> <span class="kv-etiket not">Kullanıcı notu</span>
        <textarea class="kv-yazi" id="kv-h-kural" style="min-height:70px;margin-top:8px" placeholder="Örn. Önce gördüğümü söylerim…">${esc(kv.yazilar.kural || "")}</textarea></div>`;
    const ta = document.getElementById("kv-h-yazi"); let zz;
    ta.oninput = () => { clearTimeout(zz); zz = setTimeout(() => { kv.yazilar[H.id] = ta.value; if (!kv.baslangic) kv.baslangic = bugun(); kaydet(); }, 500); };
    const kt = document.getElementById("kv-h-kural"); let zk;
    kt.oninput = () => { clearTimeout(zk); zk = setTimeout(() => { kv.yazilar.kural = kt.value; kaydet(); }, 500); };
    const ib = kap.querySelector("[data-ipucu]");
    if (ib) ib.onclick = () => { if (d.cozum) return; if (d.seviye < H.ipuclari.length) d.seviye++; else d.cozum = true; kv.yazilar[H.id] = ta.value; ciz(); };
    const k = document.getElementById("kv-h-kontrol");
    if (k) k.onclick = () => { kv.yazilar[H.id] = ta.value; if (ta.value.trim().length < 15) { bildir("Önce birkaç cümle yaz"); ta.focus(); return; } d.kontrol = true; kaydet(); ciz(); };
    kap.querySelectorAll("[data-nokta]").forEach((b) => b.onclick = () => { const i = +b.dataset.nokta; d.isaret.has(i) ? d.isaret.delete(i) : d.isaret.add(i); ciz(); });
    const dg = document.getElementById("kv-h-degerlendir");
    if (dg) dg.onclick = () => {
      const yeter = d.isaret.size >= 2 && !d.cozum;
      kanitYaz(K.id, H.id, d.seviye ? "ipuclu" : "yardimsiz", yeter);
      kvAktif.sonCevap = `Hatırlama: ${d.isaret.size}/${H.beklenen.length} nokta işaretlendi`;
      bildir(yeter ? (d.seviye ? "Kaydedildi: ipucuyla hatırlandı" : "Kaydedildi: yardımsız hatırlandı") : d.cozum ? "Çözüm görüldü; yarın yeniden dene" : "Kaydedildi: en az iki noktayı yakalamak hedef");
      location.hash = `#/kavram/${K.id}/ayirt`;
    };
    const ai = document.getElementById("kv-h-ai");
    if (ai) ai.onclick = () => window.asistanGonder && window.asistanGonder("Hatırlama cevabımı değerlendir", { ogretmen: { ad: "Hatırlama değerlendirmesi", talimat: "Kullanıcının hatırlama cevabını (bağlamda) beklenen noktalarla karşılaştır: neyi doğru yakaladığını, neyi eksik bıraktığını ve neyi karıştırdığını söyle. Puan verme, kısa tut." } , ekler: [{ tur: "cevap", ad: "Hatırlama cevabım", metin: ta.value }, { tur: "beklenen", ad: "Beklenen noktalar", metin: H.beklenen.join(" | ") }] });
    const yz = document.getElementById("kv-h-yeniden");
    if (yz) yz.onclick = () => { d.kontrol = false; d.isaret.clear(); ciz(); };
  };
  ciz();
}

/* ---------- 3–5. Soru öğeleri (çoklu seçim, tek seçim, sınıflandırma) ---------- */
function kvOgeCiz(K, kap, oge, ayar) {   // ayar: {anahtar, tur: "yardimsiz"|"farkli", baslik, sahne, bitince}
  const kv = kvp(K.id);
  const d = { seviye: 0, cozum: false, cevaplandi: false, secim: new Set(), sinif: {} };
  // 6.5 (J3): yarım seçimler (sınıflandırma satırları, işaretli şıklar, kullanılan ipucu) yeniden çizim, katlama,
  // tema değişimi ve yenilemede korunur. Yalnızca bu cihazda tutulur; kontrol edilince silinir.
  const TASLAK = "strategum_kv_taslak";
  const taslakAnahtar = `${K.id}|${ayar.anahtar || ayar.baslik}`;
  const taslakYaz = () => { try { const t = JSON.parse(localStorage.getItem(TASLAK) || "{}"); if (d.cevaplandi) delete t[taslakAnahtar]; else t[taslakAnahtar] = { secim: [...d.secim], sinif: d.sinif, seviye: d.seviye, cozum: d.cozum, t: Date.now() }; localStorage.setItem(TASLAK, JSON.stringify(t)); } catch (e) { /* yok */ } };
  try { const t = JSON.parse(localStorage.getItem(TASLAK) || "{}")[taslakAnahtar]; if (t && Date.now() - t.t < 7 * 864e5) { d.secim = new Set(t.secim || []); d.sinif = t.sinif || {}; d.seviye = t.seviye || 0; d.cozum = !!t.cozum; } } catch (e) { /* yok */ }
  const tip = oge.tip || (oge.maddeler ? "siniflandir" : "tek");
  const metinOzet = () => {
    if (tip === "siniflandir") return `${oge.sahne}\nHer maddeyi Gözlem / Çıkarım / Bilinmiyor olarak sınıflandır:\n` + oge.maddeler.map((m, i) => `${i + 1}. ${m.t}`).join("\n");
    return `${ayar.sahne ? ayar.sahne + "\n" : ""}${oge.durum ? oge.durum + "\n" : ""}${oge.soru}\n` + oge.secenekler.map((s, i) => `${HARF[i]}) ${s.t}`).join("\n");
  };
  const dogruCoklu = () => new Set(oge.secenekler.map((s, i) => (s.d ? i : -1)).filter((i) => i >= 0));
  const cozumHtml = () => {
    if (tip === "siniflandir") return oge.maddeler.map((m) => `<div data-icerik>${esc(m.t)} → <b>${esc(K.siniflandir.etiketler.find(([v]) => v === m.c)[1])}</b></div>`).join("");
    if (tip === "tek") return `<span data-icerik>${esc(oge.secenekler[oge.dogru].t)}</span>`;
    return [...dogruCoklu()].map((i) => `<div data-icerik>• ${esc(oge.secenekler[i].t)}</div>`).join("");
  };
  const ciz = () => {
    taslakYaz();
    kvAktif.oge = { ad: ayar.baslik, metin: metinOzet(), cevaplandi: d.cevaplandi, secimVar: d.secim.size > 0 || Object.keys(d.sinif).length > 0, ipucuIsle: (n) => { if (d.cevaplandi) return; d.seviye = Math.max(d.seviye, n); ciz(); } };
    const ipuclari = oge.ipuclari || (tip === "siniflandir" ? K.siniflandir.ipuclari : []);
    let govde = "";
    if (tip === "siniflandir") {
      govde = `<div class="kv-sahne" data-icerik>${esc(oge.sahne)}</div>${KV_OZGUN}
        <p class="soluk kucuk" style="margin:4px 0 0">${esc(K.siniflandir.aciklama)}</p>
        <div class="kv-liste">${oge.maddeler.map((m) => { const s = d.sinif[m.id]; const ok = d.cevaplandi ? (s === m.c ? "dogru" : "yanlis") : "";
          return `<div class="kv-sinif ${ok}"><span data-icerik>${esc(m.t)}</span>
            <div class="segment" role="radiogroup" aria-label="${esc(m.t)}">${K.siniflandir.etiketler.map(([v, a]) => `<button type="button" role="radio" aria-checked="${s === v}" data-madde="${m.id}" data-v="${v}" class="${s === v ? "aktif" : ""}" ${d.cevaplandi ? "disabled" : ""}>${a}</button>`).join("")}</div>
            ${d.cevaplandi ? `<span class="not">${s === m.c ? "✓" : `✗ Beklenen: <b>${esc(K.siniflandir.etiketler.find(([v]) => v === m.c)[1])}</b> ·`} <span data-icerik>${esc(m.n)}</span></span>` : ""}</div>`; }).join("")}</div>`;
    } else {
      const coklu = tip === "coklu"; const dc = coklu ? dogruCoklu() : null;
      govde = `${ayar.sahne ? `<div class="kv-sahne" data-icerik>${esc(ayar.sahne)}</div>` : ""}${oge.durum ? `<div class="kv-sahne" data-icerik>${esc(oge.durum)}</div>` : ""}${oge.tur === "ozgun" || ayar.sahne ? KV_OZGUN : ""}
        <h3 style="margin:4px 0 0;font-family:var(--font-ui)" data-icerik>${esc(oge.soru)}</h3>${coklu ? `<span class="soluk kucuk">Birden fazla seçebilirsin.</span>` : ""}
        <div class="kv-liste" role="${coklu ? "group" : "radiogroup"}">${oge.secenekler.map((s, i) => { const sec = d.secim.has(i);
          const dogruMu = coklu ? dc.has(i) : i === oge.dogru;
          const sinif = d.cevaplandi ? (dogruMu ? "dogru" : sec ? "yanlis" : "") : "";
          return `<button type="button" class="kv-secenek ${sec ? "isaretli" : ""} ${sinif}" data-sec="${i}" ${d.cevaplandi ? "disabled" : ""} role="${coklu ? "checkbox" : "radio"}" aria-checked="${sec}">
            <span class="kutu">${coklu ? (sec ? "✓" : "") : HARF[i]}</span><span><span data-icerik>${esc(s.t)}</span>${d.cevaplandi ? `<span class="not" data-icerik>${esc(s.n)}</span>` : ""}</span>
            ${d.cevaplandi ? `<span class="durum-i">${dogruMu ? "✓" : sec ? "✗" : ""}</span>` : ""}</button>`; }).join("")}</div>`;
    }
    let geri = "";
    if (d.cevaplandi) {
      const dogru = d.sonuc;
      let kendi, beklenen, neden;
      if (tip === "siniflandir") {
        const yanlis = oge.maddeler.filter((m) => d.sinif[m.id] !== m.c).length;
        kendi = esc(`${oge.maddeler.length - yanlis} / ${oge.maddeler.length} madde doğru sınıflandı`);
        beklenen = "Her maddenin altındaki açıklamaya bak.";
        neden = "Gözlem kayıtta görünür ya da duyulur; çıkarım ona eklenen anlamdır; sahnenin cevap vermediği şey bilinmeyendir.";
      } else if (tip === "tek") {
        kendi = d.secim.size ? esc(oge.secenekler[[...d.secim][0]].t) : "—";
        beklenen = esc(oge.secenekler[oge.dogru].t);
        neden = oge.gerekce || oge.secenekler[oge.dogru].n;
      } else {
        kendi = d.secim.size ? [...d.secim].map((i) => esc(oge.secenekler[i].t)).join("<br>") : "—";
        beklenen = [...dogruCoklu()].map((i) => esc(oge.secenekler[i].t)).join("<br>") + (oge.en_az ? `<br><span class="soluk kucuk">(En az ${oge.en_az} savunulabilir yorum seçmek yeterli.)</span>` : "");
        neden = oge.en_az ? "Savunulabilir yorumlar kesinlik iddia etmez ve sahnede başka açıklamalara yer bırakır." : "Yalnız sahnede gerçekten bulunan ya da sahneden öğrenilemeyen şeyler bu kümeye girer; diğerleri yorumdur.";
      }
      geri = kvGeriHtml({ dogru, kendi, beklenen, neden, K, derste: !dogru }) + (!dogru ? kvSebepHtml(kv, ayar.anahtar) : "")
        + `<div class="satir" style="margin-top:6px"><span class="soluk kucuk">${d.cozum ? "Çözüm görüldüğü için çözülmüş sayılmadı." : dogru ? (d.seviye ? "İpucuyla çözüldü olarak kaydedildi." : (ayar.tur === "farkli" ? "Farklı örnekte hatırlandı olarak kaydedildi." : "Yardımsız çözüldü olarak kaydedildi.")) : "Bu öğe Hatalarım'a ve sonraki tekrara eklendi."}</span><span class="ara-bosluk"></span>
          ${dogru && !d.cozum ? "" : `<button class="dugme hayalet" id="kv-o-tekrar">Yeniden dene</button>`}<button class="dugme ana" id="kv-o-ileri">${esc(ayar.ileri || "Devam")} ›</button></div>`;
    }
    kap.innerHTML = `<div class="kart" style="display:flex;flex-direction:column;gap:10px">
      <div class="kv-adim-ust"><b>${esc(ayar.baslik)}</b>${oge.baglam ? `<span class="etiket">${esc(oge.baglam)}</span>` : ""}<span class="ara-bosluk"></span>${ayar.sayac ? `<span class="soluk kucuk mono">${ayar.sayac}</span>` : ""}</div>
      ${ayar.ilerleme != null ? `<div class="kv-ilerleme"><i style="width:${ayar.ilerleme}%"></i></div>` : ""}
      ${govde}
      ${d.cevaplandi ? "" : `${ipuclari.length ? kvIpucuKutu(ipuclari, cozumHtml(), d) : ""}<div class="satir"><span class="soluk kucuk">${tip === "tek" ? `<span class="klavye-ipucu">1–4 ya da A–D ile seç, Enter ile kontrol et.</span>` : ""}</span><span class="ara-bosluk"></span><button class="dugme ana" id="kv-o-kontrol">Kontrol et</button></div>`}
      ${geri}</div>`;
    kap.querySelectorAll("[data-sec]").forEach((b) => b.onclick = () => sec(+b.dataset.sec));
    kap.querySelectorAll("[data-madde]").forEach((b) => b.onclick = () => { d.sinif[b.dataset.madde] = b.dataset.v; ciz(); });
    const ib = kap.querySelector("[data-ipucu]");
    if (ib) ib.onclick = () => { if (d.cozum) return; if (d.seviye < ipuclari.length) d.seviye++; else d.cozum = true; ciz(); };
    const k = document.getElementById("kv-o-kontrol"); if (k) k.onclick = kontrol;
    const ti = document.getElementById("kv-o-tekrar"); if (ti) ti.onclick = () => { Object.assign(d, { seviye: ipuclari.length, cozum: true, cevaplandi: false, secim: new Set(), sinif: {} }); ciz(); };   // çözüm görüldü: yeniden deneme alıştırmadır, kanıt sayılmaz
    const il = document.getElementById("kv-o-ileri"); if (il) { il.onclick = ayar.bitince; il.focus({ preventScroll: true }); }
    if (ayar.anahtar) kvSebepBagla(kap, K, ayar.anahtar);
  };
  function sec(i) {
    if (d.cevaplandi || tip === "siniflandir" || i >= oge.secenekler.length) return;
    if (tip === "tek") d.secim = new Set([i]); else d.secim.has(i) ? d.secim.delete(i) : d.secim.add(i);
    ciz();
  }
  function kontrol() {
    if (d.cevaplandi) return;
    let dogru;
    if (tip === "siniflandir") {
      if (oge.maddeler.some((m) => !d.sinif[m.id])) return bildir("Önce her maddeyi sınıflandır");
      dogru = oge.maddeler.every((m) => d.sinif[m.id] === m.c);
    } else if (tip === "tek") {
      if (!d.secim.size) return bildir("Bir seçenek seç");
      dogru = [...d.secim][0] === oge.dogru;
    } else {
      if (!d.secim.size) return bildir("En az bir seçenek seç");
      const dc = dogruCoklu();
      dogru = oge.en_az ? [...d.secim].every((i) => dc.has(i)) && d.secim.size >= oge.en_az : d.secim.size === dc.size && [...d.secim].every((i) => dc.has(i));
    }
    d.cevaplandi = true; d.sonuc = dogru && !d.cozum;
    kanitYaz(K.id, ayar.anahtar, d.seviye ? "ipuclu" : ayar.tur || "yardimsiz", d.sonuc);
    kvAktif.sonCevap = `${ayar.baslik}: ${d.sonuc ? "doğru" : "yanlış"}${d.seviye ? " (ipucuyla)" : ""}`;
    ciz(); kvDizinYenile(K); kvYanCiz(K);
  }
  ciz();
  return { sec, kontrol, ileri: () => d.cevaplandi && ayar.bitince(), d };
}
let kvAktifOge = null;   // klavye kısayolları için
function kvTusKur() {
  const tus = (e) => {
    if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
    if (e.ctrlKey || e.metaKey || e.altKey || !kvAktifOge) return;
    const n = "12345abcde".indexOf(e.key.toLowerCase());
    if (n >= 0) { e.preventDefault(); kvAktifOge.sec(n % 5); }
    else if (e.key === "Enter") { if (e.target.tagName === "BUTTON" && !e.target.id.startsWith("kv-o-")) return; e.preventDefault(); kvAktifOge.d.cevaplandi ? kvAktifOge.ileri() : kvAktifOge.kontrol(); }
  };
  document.addEventListener("keydown", tus);
  return () => { document.removeEventListener("keydown", tus); kvAktifOge = null; };
}
function kvDizinYenile(K) {
  document.querySelectorAll(".kv-dizin [data-adim]").forEach((b) => { const bitti = kvAdimBitti(K, b.dataset.adim); b.classList.toggle("bitti", bitti); const no = b.querySelector(".no"); if (no) no.textContent = bitti ? "✓" : KV_ADIMLAR.findIndex(([a]) => a === b.dataset.adim) + 1; });
}

/* ---------- 3. Ayırt et ---------- */
function kvAyirt(K, kap) {
  const kv = kvp(K.id);
  const liste = [
    { tur: "serbest" },
    ...K.sahne.adimlar.map((a, i) => ({ tur: "sahne", oge: a, anahtar: `${K.sahne.id}:${a.id}`, baslik: `Ece sahnesi · ${i + 1}. adım` })),
    { tur: "gecis" },
    ...K.siniflandir.setler.map((s) => ({ tur: "set", oge: s, anahtar: s.id, baslik: `Sınıflandır · ${s.baglam}` })),
  ];
  let i = Math.min(kv.konum.ayirt || 0, liste.length - 1);
  const git = (j) => { i = j; kv.konum.ayirt = j; kaydet(); ciz(); window.scrollTo({ top: 0 }); };
  const ciz = () => {
    kvAktifOge = null;
    const x = liste[i]; const say = `${i + 1} / ${liste.length}`; const ilr = Math.round(i / liste.length * 100);
    if (x.tur === "serbest") {
      kvAktif.oge = { ad: "Ece sahnesi · kendi cümlen", metin: `${K.sahne.metin}\nKullanıcıdan sahneyi kendi cümlesiyle özetlemesi isteniyor.`, cevaplandi: false };
      kap.innerHTML = `<div class="kart" style="display:flex;flex-direction:column;gap:10px">
        <div class="kv-adim-ust"><b>Ece sahnesi · önce kendi cümlen</b><span class="ara-bosluk"></span><span class="soluk kucuk mono">${say}</span></div>
        <div class="kv-ilerleme"><i style="width:${ilr}%"></i></div>
        <div class="kv-sahne" data-icerik>${esc(K.sahne.metin)}</div>${KV_OZGUN}
        <label for="kv-ece">Bu sahnede ne oldu? Tek cümleyle yaz.</label>
        <textarea class="kv-yazi" id="kv-ece" style="min-height:70px" placeholder="Ece…">${esc(kv.yazilar.ece || "")}</textarea>
        <div id="kv-ece-geri"></div>
        <div class="satir"><span class="soluk kucuk">Bu adım puanlanmaz; sonraki üç soru aynı cümleyi parçalara ayırır.</span><span class="ara-bosluk"></span><button class="dugme" id="kv-ece-bak">Cümlemi incele</button><button class="dugme ana" id="kv-ece-ileri">Devam ›</button></div></div>`;
      const ta = document.getElementById("kv-ece"); let zz;
      ta.oninput = () => { clearTimeout(zz); zz = setTimeout(() => { kv.yazilar.ece = ta.value; if (!kv.baslangic) kv.baslangic = bugun(); kaydet(); }, 500); };
      document.getElementById("kv-ece-bak").onclick = () => { kv.yazilar.ece = ta.value; document.getElementById("kv-ece-geri").innerHTML = kvEceYorum(ta.value); };
      document.getElementById("kv-ece-ileri").onclick = () => { kv.yazilar.ece = ta.value; git(i + 1); };
      return;
    }
    if (x.tur === "gecis") {
      kvAktif.oge = null;
      const s = K.sahne.adimlar.map((a) => kv.kanit[`${K.sahne.id}:${a.id}`]).filter((e) => e?.tur).length;
      kap.innerHTML = `<div class="kart"><div class="kv-adim-ust"><b>Aynı kural, başka sahneler</b><span class="ara-bosluk"></span><span class="soluk kucuk mono">${say}</span></div>
        <div class="kv-ilerleme" style="margin:10px 0"><i style="width:${ilr}%"></i></div>
        <p>Ece sahnesinde ${s} / ${K.sahne.adimlar.length} adımı çözdün. Şimdi aynı ayrımı bir <b>müzakere</b> ve bir <b>arkadaş buluşması</b> sahnesinde yapacaksın: her cümlenin gözlem mi, çıkarım mı, yoksa sahneden bilinemeyen bir şey mi olduğunu seç.</p>
        <div class="satir"><span class="ara-bosluk"></span><button class="dugme ana" id="kv-gecis">Başla ›</button></div></div>`;
      document.getElementById("kv-gecis").onclick = () => git(i + 1);
      return;
    }
    kvAktifOge = kvOgeCiz(K, kap, x.oge, {
      anahtar: x.anahtar, baslik: x.baslik, sayac: say, ilerleme: ilr, sahne: x.tur === "sahne" ? K.sahne.metin : null,
      ileri: i < liste.length - 1 ? "Sonraki soruya geç" : "Uygula adımına geç",
      bitince: () => (i < liste.length - 1 ? git(i + 1) : (location.hash = `#/kavram/${K.id}/uygula`)),
    });
  };
  ciz();
}
function kvEceYorum(t) {
  const m = (t || "").toLocaleLowerCase("tr");
  if (!m.trim()) return `<div class="kv-ipucu">Önce bir cümle yaz.</div>`;
  const karsi = /karşı çık|karsi cik|itiraz|katılm|katilm|beğenm|begenm|reddet|onaylam/.test(m);
  const duygu = /sıkıl|sikil|ilgisiz|dinlemi|umursam|kızgın|kizgin|sinirl|rahatsız|savunma|kapalı|kapali|gergin/.test(m);
  const gozlem = /kol|pencere|bak/.test(m);
  if (karsi) return `<div class="kv-geri kotu"><h4>Bu, olası yorumlardan yalnızca biri</h4><p style="margin:0">“Ece fikre karşı çıktı” bir çıkarım. Cümlede gördüğümüz yalnızca şu: kollarını göğsünde birleştirdi ve pencereye baktı. Karşı çıktığını gösteren bir söz ya da başka bir işaret yok; üşüyor, düşünüyor ya da dışarıdaki bir şeye bakıyor da olabilir. Bunu bir hipotez olarak tut ve doğrulamak için ne sorabileceğini düşün.</p></div>`;
  if (duygu) return `<div class="kv-geri kotu"><h4>Cümlende bir yorum var</h4><p style="margin:0">Duygu ya da tutum bildiren kelimeler (sıkılmak, ilgisizlik, savunma…) sahnede görülmez; davranışa eklenen anlamdır. Önce yalnız kameranın kaydedebileceğini yazmayı dene.</p></div>`;
  if (gozlem) return `<div class="kv-geri iyi"><h4>Gözlemde kaldın</h4><p style="margin:0">Cümlen sahnede görüleni anlatıyor. Sonraki adımlarda buna hangi yorumların eklenebileceğini ve neyi bilmediğimizi ayıracağız.</p></div>`;
  return `<div class="kv-ipucu">Cümlende sahnedeki davranışlar (kollar, bakış) geçmiyor. Kameranın kaydedeceği şeyle başlamayı dene.</div>`;
}

/* ---------- 4. Uygula ---------- */
function kvUygula(K, kap) {
  const kv = kvp(K.id);
  let i = Math.min(kv.konum.uygula || 0, K.uygula.length - 1);
  const git = (j) => { i = j; kv.konum.uygula = j; kaydet(); ciz(); window.scrollTo({ top: 0 }); };
  const ciz = () => {
    const u = K.uygula[i];
    kvAktifOge = kvOgeCiz(K, kap, u, {
      anahtar: u.id, baslik: `Uygulama senaryosu`, sayac: `${i + 1} / ${K.uygula.length}`, ilerleme: Math.round(i / K.uygula.length * 100),
      ileri: i < K.uygula.length - 1 ? (i === 0 ? "İkinci örneğe geç" : `${i + 2}. örneğe geç`) : "Tekrar adımına geç",
      bitince: () => (i < K.uygula.length - 1 ? git(i + 1) : (location.hash = `#/kavram/${K.id}/tekrar`)),
    });
  };
  ciz();
}

/* ---------- 5. Sonra tekrar et ---------- */
function kvKartId(K, k) { return `kv:${K.id}:${k.id}`; }
function kvTekrar(K, kap) {
  const kv = kvp(K.id); const g = bugun();
  const kartlar = K.kartlar.map((k) => ({ k, id: kvKartId(K, k), d: P.kartlar[kvKartId(K, k)] }));
  const vadeli = kartlar.filter((x) => !x.d || x.d.sonraki <= g);
  const gecAcik = kvGecikmeAcik(K);
  const bagli = K.bagli.kartlar.map((cid) => { const [mid, k] = cid.split(":k"); const m = MOD[mid]; return m && m.kartlar[+k] ? { id: cid, k: m.kartlar[+k], m } : null; }).filter(Boolean);
  const kendi = (P.kendi_kartlar || []).filter((x) => x.kavram === K.id);
  kvAktif.oge = null;
  kap.innerHTML = `<div class="kart"><div class="kv-adim-ust"><b>Kural kartları</b><span class="ara-bosluk"></span><span class="soluk kucuk">${vadeli.length ? `${vadeli.length} kart bugün tekrar bekliyor` : "Bugün bekleyen kural kartı yok"}</span></div>
      <p class="soluk kucuk" style="margin:4px 0 10px">Ön yüz durumu sorar; arka yüz cevabı, örneği ve istisnayı verir. Değerlendirme mevcut aralıklı tekrar (SM-2) takvimine yazılır; aynı kart aynı gün ikinci kez puanlanmaz.</p>
      <div id="kv-kart"></div></div>
    <div class="kart"><div class="kv-adim-ust"><b>Farklı örnekte sınama</b><span class="ara-bosluk"></span><span class="soluk kucuk">${K.gecikmeli.length} yeni sahne</span></div>
      ${gecAcik ? `<p class="soluk kucuk" style="margin:4px 0 10px">İlk çalışmandan (${kv.baslangic}) sonra açıldı. Yardımsız doğru cevaplar “farklı örnekte hatırlandı” olarak kaydedilir.</p><div id="kv-gec"></div>`
        : `<p class="soluk kucuk" style="margin:4px 0 0">${kv.baslangic ? `Yarın açılır (ilk çalışma: ${kv.baslangic}).` : "Derse başladığın günün ertesinde açılır."} Aynı gün sınamak hatırlamayı değil kısa süreli belleği ölçer.</p>`}</div>
    <div class="kart"><b>Kitaptaki bağlı kartlar</b><p class="soluk kucuk" style="margin:4px 0 8px">Bu kavramı destekleyen ${bagli.length} kart, kitap modüllerinden.</p>
      <div class="kv-liste">${bagli.map((x) => `<div class="kv-sinif"><span><b data-icerik>${esc(x.k.on)}</b><br><span class="soluk kucuk" data-icerik>${esc(kitapAd(x.m.kitap))} · ${esc(x.m.baslik)}</span></span><span class="soluk kucuk mono">${P.kartlar[x.id] ? "sonraki: " + P.kartlar[x.id].sonraki : "yeni"}</span></div>`).join("")}</div>
      <div class="satir" style="margin-top:10px"><button class="dugme" id="kv-bagli">Bu kartları çalış</button></div></div>
    ${kendi.length ? `<div class="kart"><b>Kendi kartların</b> <span class="kv-etiket not">Kullanıcı notu</span><div class="kv-liste" style="margin-top:8px">${kendi.map((x) => `<div class="kv-sinif"><span data-icerik><b>${esc(x.on)}</b><br><span class="soluk kucuk">${esc(x.arka)}</span></span><span class="soluk kucuk mono">${P.kartlar[x.id] ? "sonraki: " + P.kartlar[x.id].sonraki : "yeni"}</span></div>`).join("")}</div></div>` : ""}`;
  // kural kartı
  const kk = document.getElementById("kv-kart");
  let j = 0; const sira = vadeli.length ? vadeli : [];
  const kartCiz = (cevrik) => {
    if (!sira.length) { kk.innerHTML = `<div class="kv-liste">${kartlar.map((x) => `<div class="kv-sinif"><span data-icerik>${esc(x.k.on)}</span><span class="soluk kucuk mono">sonraki: ${x.d?.sonraki || "—"}</span></div>`).join("")}</div>`; return; }
    if (j >= sira.length) { kk.innerHTML = `<p style="margin:0">Bugünkü kural kartları bitti. Sonraki tekrarlar takvime yazıldı.</p>`; kvYanCiz(K); return; }
    const x = sira[j];
    kk.innerHTML = `<div class="kv-kart"><div class="yuz">${!cevrik ? `<small class="soluk">Durum · ${j + 1} / ${sira.length}</small><h3 data-icerik style="margin-top:6px">${esc(x.k.on)}</h3>`
      : `<small class="soluk">Cevap</small><h3 data-icerik style="margin:6px 0 10px">${esc(x.k.arka)}</h3>
        <p class="kucuk" style="margin:0 0 6px"><b>Örnek:</b> <span data-icerik>${esc(x.k.ornek)}</span></p><p class="kucuk" style="margin:0"><b>İstisna:</b> <span data-icerik>${esc(x.k.istisna)}</span></p>`}</div>
      <div class="satir" style="margin-top:10px">${!cevrik ? `<button class="dugme ana" id="kv-cevir">Cevabı göster</button>` : ["Tekrar", "Zor", "İyi", "Kolay"].map((t, n) => `<button class="dugme ${n === 2 ? "ana" : ""}" data-q="${n}">${n + 1} · ${t}</button>`).join("")}</div></div>`;
    const c = document.getElementById("kv-cevir"); if (c) c.onclick = () => kartCiz(true);
    kk.querySelectorAll("[data-q]").forEach((b) => b.onclick = () => {
      const yeniMi = !P.kartlar[x.id];
      const oldu = kartDegerlendir(x.id, +b.dataset.q);
      if (oldu === false) bildir("Bu kart bugün zaten değerlendirildi; takvim değişmedi");
      else if (yeniMi) P.kartlar[x.id].ilk = bugun();
      if (!kv.baslangic) kv.baslangic = bugun();
      kaydet(); j++; kartCiz(false);
    });
  };
  kartCiz(false);
  // gecikmeli
  if (gecAcik) {
    const gk = document.getElementById("kv-gec");
    let gi = 0;
    const gCiz = () => {
      if (gi >= K.gecikmeli.length) { kvAktifOge = null; gk.innerHTML = `<p style="margin:0">Farklı örnek sınaması bitti. Yanlış kalanlar bir sonraki girişinde yeniden gelir.</p>`; return; }
      const og = K.gecikmeli[gi];
      kvAktifOge = kvOgeCiz(K, gk, og, { anahtar: og.id, tur: "farkli", baslik: `Farklı örnek · ${og.baglam}`, sayac: `${gi + 1} / ${K.gecikmeli.length}`, ileri: gi < K.gecikmeli.length - 1 ? "Sonraki örneğe geç" : "Sınamayı bitir", bitince: () => { gi++; gCiz(); } });
    };
    gCiz();
  }
  document.getElementById("kv-bagli").onclick = () => { if (aktifTemizle) { aktifTemizle(); aktifTemizle = null; } kartOturumu(bagli, `${K.baslik} — bağlı kartlar`, false, false); };
}

/* ---------- Bugün sayfasına kavram kartı (yalnız kayıtla desteklenen gerekçe) ---------- */
const _kvSayfaBugun = sayfaBugun;
sayfaBugun = function () {
  _kvSayfaBugun.apply(this, arguments);
  const L = window.KAVRAMLAR || []; if (!L.length) return;
  const g = bugun();
  const satirlar = L.map((K) => {
    const kv = P.kavramlar?.[K.id]; const sonraki = kvSonrakiAdim(K); const ad = KV_ADIMLAR.find(([a]) => a === sonraki)[1];
    const vade = K.kartlar.filter((k) => { const d = P.kartlar[kvKartId(K, k)]; return d && d.sonraki <= g; }).length;
    const gecBekliyor = kvGecikmeAcik(K) && K.gecikmeli.some((x) => !kv.kanit[x.id]?.tur);
    let neden;
    if (!kv?.baslangic) neden = `Henüz başlamadın · ~${K.sure_dk} dk`;
    else if (gecBekliyor) neden = `İlk çalışma ${kv.baslangic}; farklı örnekte sınama açık`;
    else if (vade) neden = `${vade} kural kartının tekrar günü geldi`;
    else if (!kvAdimBitti(K, sonraki)) neden = `Kaldığın adım: ${ad}`;
    else return "";
    const hedef = gecBekliyor || vade ? "tekrar" : sonraki;
    // 6.5: Bugün'de tek ana eylem var; kavram, adı belli ikincil bir bağlantı olarak durur
    const eylem = !kv?.baslangic ? "kavram dersine başla" : gecBekliyor ? "farklı örnekte sına" : vade ? "kural kartlarını tekrar et" : `${ad} adımına dön`;
    return `<a class="sirada kavram-bugun" href="#/kavram/${K.id}/${hedef}"><span class="soluk">Kavram</span> · <b data-icerik>${esc(K.baslik)}</b> <span>${esc(eylem)}</span> <span class="soluk kucuk">· ${esc(neden)}</span></a>`;
  }).join("");
  if (!satirlar) return;
  const yer = document.getElementById("bugun-ikincil");
  if (yer) yer.insertAdjacentHTML("beforeend", satirlar);
  else { const selam = ana().querySelector(".selam"); if (selam) selam.insertAdjacentHTML("beforebegin", satirlar); }
};

/* ---------- kartlar: kavram ve kendi kartları SM-2 destesine katılır; aynı gün çift değerlendirme yok ---------- */
const _kvKartlarHepsi = kartlarHepsi;
kartlarHepsi = function (filtre) {
  const out = _kvKartlarHepsi(filtre);
  for (const K of window.KAVRAMLAR || []) {
    if (!kvBasladi(K.id)) continue;
    const m = { id: "kv-" + K.id, kitap: K.kitap, baslik: K.baslik, kartlar: [], sanal: true };
    if (filtre && !filtre(m)) continue;
    K.kartlar.forEach((k) => { const id = kvKartId(K, k); if (P.kartlar[id]) out.push({ id, k: { on: k.on, arka: `${k.arka}\n\nÖrnek: ${k.ornek}\nİstisna: ${k.istisna}` }, m }); });
  }
  const kk = P.kendi_kartlar || [];
  if (kk.length) {
    for (const x of kk) {
      const kitap = D.kitaplar[x.kitap] ? x.kitap : "beden";
      const m = { id: "kendi", kitap, baslik: "Kendi kartlarım", kartlar: [], sanal: true };
      if (filtre && !filtre(m)) continue;
      out.push({ id: x.id, k: { on: x.on, arka: x.arka }, m });
    }
  }
  return out;
};
const _kvMp = mp;
mp = function (mid) { return /^(kv-|kendi$)/.test(mid) ? { okunan: [0], test: 0, test_sayi: 0, gorsel: 0, senaryo: 0, puf: false } : _kvMp(mid); };   // sanal modüller ilerleme dosyasına modül kaydı yazmaz
const _kvKartDegerlendir = kartDegerlendir;
kartDegerlendir = function (id, kalite) {
  const g = bugun(); const d = P.kartlar[id];
  if (d && d.son_deg === g && d.sonraki > g) return false;   // aynı kart aynı gün ikinci kez (iki pencere, yenileme, döndürme) puanlanmaz
  /* 6.8: bugün "Tekrar" denmiş kart turda yeniden gelir; ikinci cevap takvime ikinci SM-2 puanı yazmaz.
     Bilinirse yarına alınır (öğrenme adımı), yine "Tekrar" ise bugün kalır. ef ve tekrar sayısı değişmez. */
  if (d && d.son_deg === g && d.sonraki <= g) {
    d.sonraki = kalite > 0 ? gunEkle(1) : g; d.aralik = kalite > 0 ? 1 : 0; d.adim = (d.adim || 0) + 1;
    xpEkle(1); kvYay({ tur: "kart", id, d }); return "adim";
  }
  _kvKartDegerlendir(id, kalite);
  P.kartlar[id].son_deg = g;
  kvYay({ tur: "kart", id, d: P.kartlar[id] });
  return true;
};
if (kvKanal) kvKanal.onmessage = (e) => {   // başka pencerede yapılan değerlendirmeyi bu penceredeki belleğe al
  const m = e.data || {}; if (!P) return;
  if (m.tur === "kart" && m.id && m.d) { const d = P.kartlar[m.id]; if (!d || (m.d.son_deg || "") >= (d.son_deg || "")) P.kartlar[m.id] = m.d; }
  if (m.tur === "kavram" && m.id && m.anahtar && m.e) { const kv = kvp(m.id); const e0 = kv.kanit[m.anahtar]; if (!e0 || (m.e.d + m.e.y) >= (e0.d + e0.y)) kv.kanit[m.anahtar] = m.e; if (m.xp) kv.xp[m.anahtar] = 1; if (!kv.baslangic) kv.baslangic = m.e.t; }
};

/* ---------- seçim balonuna "Kart oluştur"; "Sor" seçimi kaldırılabilir bağlam parçası yapar ---------- */
(function () {
  const balon = document.getElementById("alinti-balon"); if (!balon) return;
  new MutationObserver(() => {
    if (balon.hidden || balon.dataset.mod === "menu" || balon.querySelector("[data-ab='kart']") || !balon.querySelector("[data-ab='metin']")) return;
    balon.insertAdjacentHTML("beforeend", `<button data-ab="kart" title="Seçtiğin metinden bir tekrar kartı oluştur">▣ Kart oluştur</button>`);
  }).observe(balon, { childList: true, attributes: true, attributeFilter: ["hidden"] });
  balon.addEventListener("click", (e) => {
    const t = e.target.closest("[data-ab]"); if (!t) return;
    if (t.dataset.ab === "kart") {
      e.stopImmediatePropagation();
      const b = seciliBaglam(); const metin = b?.metin || window.getSelection()?.toString().trim();
      if (!metin) return;
      window.getSelection()?.removeAllRanges(); balon.hidden = true;
      kvKartFormu(metin, b?.kaynak || {});
    } else if (t.dataset.ab === "sor" && window.asistanBaglamEkle) {
      e.stopImmediatePropagation();
      const b = seciliBaglam(); const metin = b?.metin || window.getSelection()?.toString().trim(); if (!metin) return;
      window.getSelection()?.removeAllRanges(); balon.hidden = true;
      window.asistanBaglamEkle({ tur: "seçim", ad: metin.slice(0, 60), metin: metin.slice(0, 3000) });
      window.asistanAc("Seçtiğim kısmı açıklar mısın? ");
    }
  }, true);
})();
function kvKartFormu(metin, kaynak) {
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("/");
  const kavram = h[0] === "kavram" && kvBul(h[1]) ? h[1] : null;
  const kitap = kavram ? kvBul(kavram).kitap : (kaynak.kitap || (h[0] === "modul" && MOD[h[1]] ? MOD[h[1]].kitap : null));
  const kap = document.createElement("div");
  kap.className = "kv-form-kat";
  kap.innerHTML = `<div class="kart" role="dialog" aria-modal="true" aria-label="Kart oluştur" style="position:fixed;inset:auto 16px 16px 16px;max-width:560px;margin:0 auto;z-index:90;box-shadow:var(--shadow-elevated);display:flex;flex-direction:column;gap:8px">
    <b>Yeni kart</b><label class="kucuk soluk" for="kvf-on">Ön yüz (soru ya da durum)</label><textarea id="kvf-on" class="kv-yazi" style="min-height:60px" placeholder="Örn. Bu kural ne zaman geçerli değildir?"></textarea>
    <label class="kucuk soluk" for="kvf-arka">Arka yüz (cevap)</label><textarea id="kvf-arka" class="kv-yazi" style="min-height:80px">${esc(metin)}</textarea>
    <div class="satir"><span class="soluk kucuk">Kart kendi kartlarına ve tekrar takvimine eklenir.</span><span class="ara-bosluk"></span><button class="dugme" id="kvf-iptal">Vazgeç</button><button class="dugme ana" id="kvf-kaydet">Kaydet</button></div></div>`;
  document.body.appendChild(kap);
  const kapat = () => { kap.remove(); if (window.KABUK) KABUK.katmanKapat?.(); };
  if (window.KABUK) KABUK.katmanAc?.(() => kap.remove());
  document.getElementById("kvf-on").focus();
  document.getElementById("kvf-iptal").onclick = kapat;
  document.getElementById("kvf-kaydet").onclick = () => {
    const on = document.getElementById("kvf-on").value.trim(), arka = document.getElementById("kvf-arka").value.trim();
    if (!on || !arka) return bildir("İki yüzü de doldur");
    P.kendi_kartlar ||= [];
    const id = "kendi:" + Date.now().toString(36);
    P.kendi_kartlar.push({ id, on, arka, kitap, kavram, kaynak: kaynak && kaynak.kitap ? kaynak : null, t: new Date().toISOString() });
    P.kartlar[id] = { ef: 2.5, aralik: 0, tekrar: 0, sonraki: bugun(), ilk: bugun() };
    kaydet(true); kapat(); bildir("Kart oluşturuldu ▣");
  };
}

/* ---------- ASE temaları ve tek dokunuşla tema geçişi ---------- */
TEMALAR.splice(1, 0,
  ["ase-siyah", "ASE Siyah", ["#101215", "#16191D", "#73CDEB", "#B9AAFA"]],
  ["ase-beyaz", "ASE Beyaz", ["#E9EDF1", "#FFFFFF", "#005C78", "#554191"]],
  ["ase-sistem", "ASE (sisteme göre)", ["#101215", "#E9EDF1", "#73CDEB", "#005C78"]]);
const _kvTemaUygula = temaUygula;
temaUygula = function () {
  const a = P.ayarlar;
  if (a.tema !== "ase-sistem") return _kvTemaUygula.apply(this, arguments);
  a.tema = matchMedia("(prefers-color-scheme: light)").matches ? "ase-beyaz" : "ase-siyah";
  try { _kvTemaUygula.apply(this, arguments); } finally { a.tema = "ase-sistem"; }
};
matchMedia("(prefers-color-scheme: light)").addEventListener?.("change", () => { if (P?.ayarlar?.tema === "ase-sistem") temaUygula(); });
const KV_TEMA_CIFT = { tm: "tm-koyu", "tm-koyu": "tm", obsidian: "fildisi", fildisi: "obsidian", "ase-siyah": "ase-beyaz", "ase-beyaz": "ase-siyah", "yk-koyu": "yk-acik", "yk-acik": "yk-koyu", koyu: "acik", acik: "koyu" };
function temaGecis() {   // sayfayı yeniden çizmez: soru, taslak, okuma yeri, kart yüzü ve sohbet olduğu gibi kalır
  const simdiki = document.documentElement.dataset.tema || "tm";
  const acikMi = getComputedStyle(document.documentElement).colorScheme.includes("light");
  const yeni = KV_TEMA_CIFT[simdiki] || (acikMi ? "obsidian" : "fildisi");
  P.ayarlar.tema = yeni; temaUygula(); kaydet();
  const ad = (TEMALAR.find((x) => x[0] === yeni) || [, yeni])[1];
  bildir("Tema: " + ad);
  document.querySelectorAll("#tema-gecis, #ust-tema").forEach((b) => b.setAttribute("aria-label", "Temayı değiştir (şu an " + ad + ")"));
}
window.temaGecis = temaGecis;
(function temaDugmeleri() {
  const yanAlt = document.querySelector(".yan-alt");
  if (yanAlt && !document.getElementById("tema-gecis")) yanAlt.insertAdjacentHTML("afterbegin", `<button class="dugme kucuk hayalet" id="tema-gecis" type="button" title="Koyu / açık tema (tek dokunuş)" aria-label="Temayı değiştir"><svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" style="fill:none;stroke:currentColor;stroke-width:2"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5v17a8.5 8.5 0 0 0 0-17z" style="fill:currentColor;stroke:none"/></svg></button>`);
  const ust = document.getElementById("ust-dil");
  if (ust && !document.getElementById("ust-tema")) ust.insertAdjacentHTML("beforebegin", `<button type="button" id="ust-tema" aria-label="Temayı değiştir" title="Koyu / açık tema" style="font-size:1rem">◐</button>`);
  document.querySelectorAll("#tema-gecis, #ust-tema").forEach((b) => b.onclick = () => P && temaGecis());
})();

/* ---------- rota ---------- */
const _kvYonlendir = yonlendir;
yonlendir = function () {
  const h = decodeURIComponent(location.hash.replace(/^#\/?/, "")).split("?")[0];
  const [a, b, c] = h.split("/");
  if (a !== "kavram") return _kvYonlendir.apply(this, arguments);
  if (aktifTemizle) { aktifTemizle(); aktifTemizle = null; }
  document.body.classList.remove("menu-acik", "genis-icerik");
  navAktif("kavram"); KABUK.altAktif();
  window.scrollTo(0, 0);
  if (b && kvBul(b)) return sayfaKavram(b, c);
  return sayfaKavramlar();
};
