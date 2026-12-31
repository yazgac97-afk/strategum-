/* Strategum 7.0 — okuyucu: kendini yokla, hatırla, dinle, okuma çubuğu, ders süreleri;
   kart tekrarı: 14 günlük takvim, kart durumları, kitap kitap tablo, en zor kartlar, kart tarayıcı;
   ilerleme: çalışma takvimi (ısı haritası), haftalık karşılaştırma, kitap kitap ilerleme.
   Mevcut özellikler korunur; bu dosya yalnızca ekler. Hiçbir kayıtlı veri silinmez. */
(function () {
  "use strict";
  const $1 = (s, k = document) => k.querySelector(s);
  const katla = (s) => String(s || "").toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i");
  const sayiFmt = (n) => Number(n || 0).toLocaleString(window.DIL?.arayuz?.() === "en" ? "en-US" : "tr-TR");

  /* =================== OKUYUCU =================== */
  const dersSoruOnbellek = new Map();   // mid -> [[soru indeksleri] ders başına]
  function dersSorulari(m) {
    if (dersSoruOnbellek.has(m.id)) return dersSoruOnbellek.get(m.id);
    const l = m.dersler.map(() => []);
    if (typeof window.dersBul === "function") (m.sorular || []).forEach((q, j) => { const i = window.dersBul(m, q); if (i >= 0 && l[i]) l[i].push(j); });
    dersSoruOnbellek.set(m.id, l); return l;
  }
  const kelimeSay = (d) => String([d.metin, ...(d.noktalar || [])].join(" ")).split(/\s+/).filter(Boolean).length;
  const okumaDk = (d) => Math.max(1, Math.round(kelimeSay(d) / 180));

  // Hatırla: noktadaki en uzun anlamlı kelime gizlenir, dokununca açılır, kendin puanlarsın
  function hatirlaKartlari(d) {
    return (d.noktalar || []).map((n) => {
      const w = String(n).split(/[\s,.;:()"“”'’!?]+/).filter((x) => x.length >= 5 && !/^\d+$/.test(x)).sort((a, b) => b.length - a.length)[0];
      return w ? { metin: n, gizli: w } : null;
    }).filter(Boolean);
  }

  function yoklaPanel(m, i, kutu) {
    const sorular = karistir(dersSorulari(m)[i] || []).slice(0, 3);
    if (!sorular.length) return hatirlaPanel(m, i, kutu);
    let k = 0, dogru = 0;
    const ciz = () => {
      if (k >= sorular.length) {
        kutu.innerHTML = `<div class="yokla-son"><b>${dogru}/${sorular.length}</b> ${t("doğru")} · ${dogru === sorular.length ? t("Bu dersi kavramışsın.") : t("Yanlışlar Hatalarım listesine eklendi; dersi bir kez daha gözden geçir.")}
          <span class="ara-bosluk"></span><button class="dugme kucuk" data-y="tekrar">↻ ${t("Yeniden yokla")}</button><button class="dugme kucuk" data-y="kapat">${t("Kapat")}</button></div>`;
        kutu.querySelector('[data-y="tekrar"]').onclick = () => yoklaPanel(m, i, kutu);
        kutu.querySelector('[data-y="kapat"]').onclick = () => { kutu.hidden = true; kutu.innerHTML = ""; };
        return;
      }
      const j = sorular[k], q = m.sorular[j]; const sira = karistir(q.secenekler.map((_, x) => x));
      kutu.innerHTML = `<div class="yokla-ust"><span class="soluk kucuk">${t("Kendini yokla")} · ${k + 1}/${sorular.length}</span></div>
        <p class="yokla-soru" data-icerik>${esc(q.soru)}</p>
        <div class="yokla-secenek">${sira.map((x, n) => `<button class="secenek" data-x="${x}"><span class="harf">${"ABCD"[n] || n + 1}</span> <span data-icerik>${esc(q.secenekler[x])}</span></button>`).join("")}</div>
        <div class="yokla-geri" hidden></div>`;
      kutu.querySelectorAll("[data-x]").forEach((b) => b.onclick = () => {
        const x = +b.dataset.x, ok = x === q.dogru;
        kutu.querySelectorAll("[data-x]").forEach((c) => { c.disabled = true; if (+c.dataset.x === q.dogru) c.classList.add("dogru"); else if (c === b) c.classList.add("yanlis"); });
        if (ok) dogru++;
        soruKaydet(`${m.id}:s${j}`, ok); xpEkle(ok ? 2 : 1); kaydet();
        const g = kutu.querySelector(".yokla-geri"); g.hidden = false;
        g.innerHTML = `<p><b>${ok ? t("Doğru.") : t("Yanlış.")}</b> <span data-icerik>${esc(q.aciklama || "")}</span></p><button class="dugme ana kucuk" data-y="ileri">${k + 1 < sorular.length ? t("Sonraki") : t("Sonucu gör")}</button>`;
        g.querySelector('[data-y="ileri"]').onclick = () => { k++; ciz(); };
        g.querySelector('[data-y="ileri"]').focus({ preventScroll: true });
      });
    };
    kutu.hidden = false; ciz();
  }
  function hatirlaPanel(m, i, kutu) {
    const kartlar = karistir(hatirlaKartlari(m.dersler[i])).slice(0, 4);
    if (!kartlar.length) { kutu.hidden = true; return; }
    let k = 0, bildi = 0;
    const ciz = () => {
      if (k >= kartlar.length) {
        kutu.innerHTML = `<div class="yokla-son"><b>${bildi}/${kartlar.length}</b> ${t("hatırladın")}<span class="ara-bosluk"></span><button class="dugme kucuk" data-y="tekrar">↻ ${t("Yeniden")}</button><button class="dugme kucuk" data-y="kapat">${t("Kapat")}</button></div>`;
        kutu.querySelector('[data-y="tekrar"]').onclick = () => hatirlaPanel(m, i, kutu);
        kutu.querySelector('[data-y="kapat"]').onclick = () => { kutu.hidden = true; kutu.innerHTML = ""; };
        return;
      }
      const c = kartlar[k];
      const gizli = esc(c.metin).replace(esc(c.gizli), `<button class="hatirla-bosluk" aria-label="${t("Göster")}">${"_".repeat(Math.min(12, c.gizli.length))}</button>`);
      kutu.innerHTML = `<div class="yokla-ust"><span class="soluk kucuk">${t("Hatırla")} · ${k + 1}/${kartlar.length} · ${t("boşluğu aklından tamamla, sonra dokun")}</span></div><p class="yokla-soru">${gizli}</p><div class="satir yokla-puan" hidden><button class="dugme kucuk" data-y="0">${t("Hatırlamadım")}</button><button class="dugme ana kucuk" data-y="1">${t("Hatırladım")}</button></div>`;
      const ac = () => { const b = kutu.querySelector(".hatirla-bosluk"); if (!b) return; b.outerHTML = `<mark>${esc(c.gizli)}</mark>`; kutu.querySelector(".yokla-puan").hidden = false; kutu.querySelector('[data-y="1"]').focus({ preventScroll: true }); };
      kutu.querySelector(".hatirla-bosluk").onclick = ac;
      kutu.querySelectorAll(".yokla-puan [data-y]").forEach((b) => b.onclick = () => { if (b.dataset.y === "1") bildi++; xpEkle(1); k++; ciz(); });
    };
    kutu.hidden = false; ciz();
  }

  // Dinle: tarayıcının konuşma sentezi varsa (masaüstü). Android WebView'de genellikle yoktur; düğme o zaman çıkmaz.
  const SES = typeof window.speechSynthesis !== "undefined" && typeof window.SpeechSynthesisUtterance !== "undefined";
  let okunanDugme = null;
  function dinle(d, dugme) {
    if (!SES) return;
    if (okunanDugme === dugme && (speechSynthesis.speaking || speechSynthesis.pending)) { speechSynthesis.cancel(); dugme.classList.remove("aktif"); dugme.textContent = "🔊 " + t("Dinle"); okunanDugme = null; return; }
    speechSynthesis.cancel(); if (okunanDugme) { okunanDugme.classList.remove("aktif"); okunanDugme.textContent = "🔊 " + t("Dinle"); }
    const dil = window.DIL?.get?.().ders === "en" ? "en-US" : "tr-TR";
    const metin = [d.baslik, d.metin, ...(d.noktalar || [])].join(". ").replace(/\s+/g, " ");
    const parcalar = metin.match(/[^.!?]+[.!?]*/g) || [metin];
    const sesler = speechSynthesis.getVoices(); const ses = sesler.find((v) => v.lang?.toLowerCase().startsWith(dil.slice(0, 2)));
    parcalar.forEach((p, n) => { const u = new SpeechSynthesisUtterance(p.trim()); u.lang = dil; if (ses) u.voice = ses; u.rate = +(P.ayarlar.dinle_hiz || 1);
      if (n === parcalar.length - 1) u.onend = () => { dugme.classList.remove("aktif"); dugme.textContent = "🔊 " + t("Dinle"); okunanDugme = null; };
      speechSynthesis.speak(u); });
    okunanDugme = dugme; dugme.classList.add("aktif"); dugme.textContent = "■ " + t("Durdur");
  }

  function okuyucuEkle(m, g) {
    const ds = dersSorulari(m);
    g.querySelectorAll(".ders-icindekiler [data-git]").forEach((a) => { const d = m.dersler[+a.dataset.git]; if (d && !a.querySelector(".ok-sure")) a.insertAdjacentHTML("beforeend", ` <span class="ok-sure">~${okumaDk(d)} ${t("dk")}</span>`); });
    g.querySelectorAll("section.ders[data-i]").forEach((sec) => {
      const i = +sec.dataset.i, d = m.dersler[i]; if (!d || sec.querySelector(".ders-arac70")) return;
      const n = ds[i]?.length || 0, h = hatirlaKartlari(d).length;
      const ust = sec.querySelector("h2");
      if (SES && ust) ust.insertAdjacentHTML("afterend", `<div class="ders-dinle"><button class="dugme kucuk" data-dinle="${i}">🔊 ${t("Dinle")}</button><span class="soluk kucuk">~${okumaDk(d)} ${t("dk okuma")}</span></div>`);
      if (!n && !h) return;
      sec.insertAdjacentHTML("beforeend", `<div class="ders-arac70">${n ? `<button class="dugme kucuk" data-yokla="${i}">✓ ${t("Kendini yokla")} <span class="soluk">${Math.min(3, n)} ${t("soru")}</span></button>` : ""}${h ? `<button class="dugme kucuk" data-hatirla="${i}">↻ ${t("Hatırla")} <span class="soluk">${Math.min(4, h)} ${t("nokta")}</span></button>` : ""}</div><div class="yokla-kutu" hidden></div>`);
    });
    g.querySelectorAll("[data-yokla]").forEach((b) => b.onclick = () => yoklaPanel(m, +b.dataset.yokla, b.closest("section").querySelector(".yokla-kutu")));
    g.querySelectorAll("[data-hatirla]").forEach((b) => b.onclick = () => hatirlaPanel(m, +b.dataset.hatirla, b.closest("section").querySelector(".yokla-kutu")));
    g.querySelectorAll("[data-dinle]").forEach((b) => b.onclick = () => dinle(m.dersler[+b.dataset.dinle], b));
  }
  if (typeof sekmeOgren === "function") {
    const eskiOgren = sekmeOgren;
    sekmeOgren = function (m, g) { const r = eskiOgren.apply(this, arguments); try { okuyucuEkle(m, g); } catch (e) { console.error(e); } return r; };
  }
  // okuma çubuğu: ders sayfasında ne kadar ilerlediğin, üstte ince bir çizgi
  const cubuk = document.createElement("div"); cubuk.id = "okuma-cubugu"; cubuk.hidden = true; cubuk.innerHTML = "<i></i>"; document.body.appendChild(cubuk);
  const cubukGuncel = () => {
    const y = document.querySelector(".ders-yerlesim");
    if (!y) { cubuk.hidden = true; return; }
    const r = y.getBoundingClientRect(); const top = r.top + window.scrollY; const boy = Math.max(1, y.offsetHeight - innerHeight * 0.6);
    const o = Math.max(0, Math.min(1, (window.scrollY - top + innerHeight * 0.25) / boy));
    cubuk.hidden = false; cubuk.firstChild.style.width = (o * 100).toFixed(1) + "%";
  };
  window.addEventListener("scroll", cubukGuncel, { passive: true });
  window.addEventListener("hashchange", () => { setTimeout(cubukGuncel, 60); if (SES) speechSynthesis.cancel(); });

  /* =================== KART TEKRARI =================== */
  function kartDurum(d) { if (!d) return "yeni"; if ((d.aralik || 0) >= 21) return "olgun"; if ((d.aralik || 0) >= 7) return "genc"; return "ogren"; }
  const DURUM_AD = { yeni: "Yeni", ogren: "Öğreniliyor", genc: "Genç", olgun: "Olgun" };
  function kartEk(kid) {
    const filtre = kid ? (m) => m.kitap === kid : null;
    const hepsi = kartlarHepsi(filtre); const g = bugun();
    // 14 günlük takvim
    const gunler = [...Array(14)].map((_, n) => gunEkle(n));
    const say = gunler.map(() => 0);
    for (const x of hepsi) { const d = P.kartlar[x.id]; if (!d?.sonraki) continue; const n = d.sonraki <= g ? 0 : gunler.indexOf(d.sonraki); if (n >= 0) say[n]++; }
    const ust = Math.max(1, ...say);
    // durum dağılımı
    const dag = { yeni: 0, ogren: 0, genc: 0, olgun: 0 }; for (const x of hepsi) dag[kartDurum(P.kartlar[x.id])]++;
    const top = hepsi.length || 1;
    // kitap kitap
    const kitaplar = kid ? [[kid, D.kitaplar[kid]]] : kitapSirali();
    const satirlar = kitaplar.map(([k, b]) => {
      const l = hepsi.filter((x) => x.m.kitap === k); if (!l.length) return null;
      let v = 0, ol = 0, tk = 0; for (const x of l) { const d = P.kartlar[x.id]; if (!d) continue; tk++; if (d.sonraki <= g) v++; if ((d.aralik || 0) >= 21) ol++; }
      return { k, ad: kitapAd(k), v, tk, ol, n: l.length };
    }).filter(Boolean);
    const zor = hepsi.filter((x) => P.kartlar[x.id]).sort((a, b) => (P.kartlar[a.id].ef - P.kartlar[b.id].ef) || ((P.kartlar[a.id].aralik || 0) - (P.kartlar[b.id].aralik || 0))).slice(0, 20);
    const gunAd = (s, n) => n === 0 ? t("Bugün") : n === 1 ? t("Yarın") : new Date(s + "T12:00").toLocaleDateString(window.DIL?.arayuz?.() === "en" ? "en-GB" : "tr-TR", { weekday: "short", day: "numeric" });
    return `<div class="k70">
      <div class="izgara iki k70-ust">
        <section class="kart"><h3>${t("Önümüzdeki 14 gün")}</h3><p class="soluk kucuk">${t("Her gün kaç kartın vadesi geliyor. Bugünkü sütun gecikenleri de içerir.")}</p>
          <div class="k70-takvim" role="img" aria-label="${t("Önümüzdeki 14 gün")}">${say.map((n, i) => `<div class="k70-gun" title="${esc(gunler[i])}: ${n}"><b>${n || ""}</b><i style="height:${Math.round(n / ust * 100)}%"></i><span>${esc(gunAd(gunler[i], i))}</span></div>`).join("")}</div>
          <p class="soluk kucuk">${t("Bu hafta toplam")}: <b>${sayiFmt(say.slice(0, 7).reduce((a, b) => a + b, 0))}</b> · ${t("sonraki hafta")}: <b>${sayiFmt(say.slice(7).reduce((a, b) => a + b, 0))}</b></p></section>
        <section class="kart"><h3>${t("Kartların durumu")}</h3><p class="soluk kucuk">${t("Öğreniliyor: aralık 7 günden kısa · Genç: 7–20 gün · Olgun: 21 gün ve üstü.")}</p>
          <div class="k70-dag">${Object.entries(dag).map(([k, n]) => n ? `<i class="k70-${k}" style="flex:${n}" title="${t(DURUM_AD[k])}: ${n}"></i>` : "").join("")}</div>
          <ul class="k70-lejant">${Object.entries(dag).map(([k, n]) => `<li><i class="k70-${k}"></i>${t(DURUM_AD[k])} <b>${sayiFmt(n)}</b> <span class="soluk">%${Math.round(n / top * 100)}</span></li>`).join("")}</ul></section>
      </div>
      ${satirlar.length > 1 ? `<section class="kart k70-kitap"><h3>${t("Kitap kitap")}</h3><table class="masa-tablo"><thead><tr><th>${t("Kitap")}</th><th>${t("Vadesi gelen")}</th><th>${t("Takvimde")}</th><th>${t("Olgun")}</th><th></th></tr></thead>
        <tbody>${satirlar.filter((s) => s.tk).map((s) => satir(s)).join("")}</tbody>${satirlar.some((s) => !s.tk) ? `<tbody class="k70-bos" hidden>${satirlar.filter((s) => !s.tk).map((s) => satir(s)).join("")}</tbody>` : ""}</table>
        ${satirlar.some((s) => !s.tk) ? `<button class="dugme kucuk" id="k70-tum">${t("Henüz kartına başlamadığın kitapları da göster")} (${satirlar.filter((s) => !s.tk).length})</button>` : ""}</section>` : ""}
      ${zor.length ? `<section class="kart"><div class="satir"><h3>${t("En zor kartların")}</h3><span class="ara-bosluk"></span><button class="dugme kucuk" id="k70-zor">${t("Bu kartları çalış (takvime yazmaz)")}</button></div>
        <p class="soluk kucuk">${t("Kolaylık katsayısı en düşük olanlar: en çok zorlandığın kartlar.")}</p>
        <ul class="k70-liste">${zor.slice(0, 8).map((x) => `<li><b data-icerik>${esc(x.k.on)}</b><span class="soluk kucuk" data-icerik>${esc(kitapAd(x.m.kitap))} · ${esc(x.m.baslik)}</span></li>`).join("")}</ul></section>` : ""}
      ${KART_TARAYICI_F()}</div>`;
    function satir(s) { return `<tr><td><a href="#/kartlar/${s.k}" data-icerik>${esc(s.ad)}</a></td><td data-l="${t("Vadesi gelen")}"><b>${s.v}</b></td><td data-l="${t("Takvimde")}">${s.tk}/${s.n}</td><td data-l="${t("Olgun")}"><span class="k70-mini"><i style="width:${s.tk ? Math.round(s.ol / s.tk * 100) : 0}%"></i></span> ${s.tk ? Math.round(s.ol / s.tk * 100) : 0}%</td><td>${s.v ? `<button class="dugme kucuk" data-k70-kitap="${s.k}">${t("Çalış")}</button>` : ""}</td></tr>`; }
  }
  const KART_TARAYICI_F = () => `<section class="kart k70-tarayici"><h3>${t("Kart tarayıcı")}</h3><p class="soluk kucuk">${t("Bütün kartlarda ara; ön yüz, arka yüz ve modül adında.")}</p>
        <div class="satir"><input id="k70-ara" type="search" placeholder="${t("Kartlarda ara…")}" autocomplete="off"><select id="k70-durum"><option value="">${t("Tüm durumlar")}</option>${Object.keys(DURUM_AD).map((k) => `<option value="${k}">${t(DURUM_AD[k])}</option>`).join("")}<option value="vade">${t("Vadesi gelen")}</option></select></div>
        <div id="k70-sonuc"></div></section>`;
  function tarayiciKur(kid) {
    const filtre = kid ? (m) => m.kitap === kid : null;
    const hepsi = kartlarHepsi(filtre).map((x) => ({ ...x, ara: katla(`${x.k.on} ${x.k.arka} ${x.m.baslik}`) }));
    const ara = $1("#k70-ara"), dur = $1("#k70-durum"), out = $1("#k70-sonuc"); if (!ara) return;
    const ciz = () => {
      const q = katla(ara.value.trim()), f = dur.value, g = bugun();
      if (!q && !f) { out.innerHTML = `<p class="soluk kucuk">${sayiFmt(hepsi.length)} ${t("kart. Aramak için yaz ya da bir durum seç.")}</p>`; return; }
      const l = hepsi.filter((x) => (!q || q.split(/\s+/).every((w) => x.ara.includes(w))) && (!f || (f === "vade" ? P.kartlar[x.id]?.sonraki <= g : kartDurum(P.kartlar[x.id]) === f)));
      out.innerHTML = `<p class="soluk kucuk">${sayiFmt(l.length)} ${t("sonuç")}${l.length > 60 ? ` · ${t("ilk 60 gösteriliyor")}` : ""}</p>
        <div class="k70-kartlar">${l.slice(0, 60).map((x) => { const d = P.kartlar[x.id]; const s = kartDurum(d); return `<details class="k70-kart"><summary><span class="k70-nokta k70-${s}" title="${t(DURUM_AD[s])}"></span><b data-icerik>${esc(x.k.on)}</b></summary>
          <p data-icerik>${esc(x.k.arka)}</p><p class="soluk kucuk"><span data-icerik>${esc(kitapAd(x.m.kitap))} · ${esc(x.m.baslik)}</span> · ${t(DURUM_AD[s])}${d?.sonraki ? ` · ${t("sonraki")}: ${esc(d.sonraki)}` : ""} · <a href="#/modul/${x.m.id}/ogren">${t("Derse git")}</a></p></details>`; }).join("")}</div>
        ${l.length ? `<button class="dugme kucuk" id="k70-bunlar">${t("Bu sonuçları çalış (takvime yazmaz)")}</button>` : ""}`;
      const b = $1("#k70-bunlar"); if (b) b.onclick = () => kartOturumu(karistir(l).slice(0, 30), t("Kart tarayıcı"), false, true);
    };
    let z; ara.oninput = () => { clearTimeout(z); z = setTimeout(ciz, 150); }; dur.onchange = ciz; ciz();
  }
  if (typeof sayfaKartlar === "function") {
    const eskiKartlar = sayfaKartlar;
    sayfaKartlar = function (kid) {
      const r = eskiKartlar.apply(this, arguments);
      try {
        baslikYaz(t("Kart tekrarı"));
        ana().insertAdjacentHTML("beforeend", kartEk(kid));
        ana().querySelectorAll("[data-k70-kitap]").forEach((b) => b.onclick = () => { const k = b.dataset.k70Kitap; kartOturumu(karistir(vadeli((m) => m.kitap === k)), `${t("Vadesi gelen kartlar")} — ${kitapAd(k)}`); });
        const tb = $1("#k70-tum"); if (tb) tb.onclick = () => { $1(".k70-bos").hidden = false; tb.remove(); };
        const z = $1("#k70-zor"); if (z) z.onclick = () => { const filtre = kid ? (m) => m.kitap === kid : null; const l = kartlarHepsi(filtre).filter((x) => P.kartlar[x.id]).sort((a, b) => P.kartlar[a.id].ef - P.kartlar[b.id].ef).slice(0, 20); kartOturumu(l, t("En zor kartların"), false, true); };
        tarayiciKur(kid);
      } catch (e) { console.error(e); }
      return r;
    };
  }

  /* =================== İLERLEME =================== */
  function isiHaritasi() {
    const HAFTA = 26; const bas = new Date(); bas.setHours(12, 0, 0, 0);
    const pzt = new Date(bas); pzt.setDate(bas.getDate() - ((bas.getDay() + 6) % 7) - (HAFTA - 1) * 7);
    const hucre = []; const degerler = [];
    for (let h = 0; h < HAFTA; h++) for (let g = 0; g < 7; g++) {
      const d = new Date(pzt); d.setDate(pzt.getDate() + h * 7 + g); const s = d.toLocaleDateString("sv-SE");
      const v = d > bas ? null : (P.gunler[s] || 0); hucre.push({ s, v, h, g }); if (v) degerler.push(v);
    }
    degerler.sort((a, b) => a - b); const q = (p) => degerler[Math.floor(p * (degerler.length - 1))] || 0;
    const esik = [q(0.25), q(0.5), q(0.75)];
    const seviye = (v) => (v == null ? -1 : !v ? 0 : v <= esik[0] ? 1 : v <= esik[1] ? 2 : v <= esik[2] ? 3 : 4);
    const yerel = window.DIL?.arayuz?.() === "en" ? "en-GB" : "tr-TR";
    const aylar = []; let sonAy = -1;
    for (let h = 0; h < HAFTA; h++) { const d = new Date(pzt); d.setDate(pzt.getDate() + h * 7); if (d.getMonth() !== sonAy) { aylar.push(`<span style="grid-column:${h + 1}">${d.toLocaleDateString(yerel, { month: "short" })}</span>`); sonAy = d.getMonth(); } }
    const aktif = Object.entries(P.gunler).filter(([s, v]) => v > 0 && s >= pzt.toLocaleDateString("sv-SE")).length;
    const enIyi = Object.entries(P.gunler).sort((a, b) => b[1] - a[1])[0];
    const haftaTop = (o) => { let n = 0; for (let g = 0; g < 7; g++) { const d = new Date(bas); d.setDate(bas.getDate() - ((bas.getDay() + 6) % 7) - o * 7 + g); n += P.gunler[d.toLocaleDateString("sv-SE")] || 0; } return n; };
    const buH = haftaTop(0), gecenH = haftaTop(1);
    return `<section class="kart i70"><div class="satir"><h3>${t("Çalışma takvimi")}</h3><span class="ara-bosluk"></span><span class="soluk kucuk">${t("Son 26 hafta")} · ${aktif} ${t("aktif gün")}</span></div>
      <div class="i70-sarmal"><div class="i70-gunad"><span></span><span>${t("Pzt")}</span><span></span><span>${t("Çar")}</span><span></span><span>${t("Cum")}</span><span></span></div>
      <div><div class="i70-ay" style="grid-template-columns:repeat(${HAFTA},14px)">${aylar.join("")}</div>
      <div class="i70-izgara" style="grid-template-columns:repeat(${HAFTA},14px)">${hucre.map((c) => `<i class="s${seviye(c.v)}" style="grid-column:${c.h + 1};grid-row:${c.g + 1}" title="${c.s}${c.v != null ? ": " + c.v + " XP" : ""}"></i>`).join("")}</div></div></div>
      <div class="i70-alt"><span class="soluk kucuk">${t("Az")}</span>${[0, 1, 2, 3, 4].map((n) => `<i class="s${n}"></i>`).join("")}<span class="soluk kucuk">${t("Çok")}</span><span class="ara-bosluk"></span>
        <span class="kucuk">${t("Bu hafta")} <b>${sayiFmt(buH)} XP</b> · ${t("geçen hafta")} <b>${sayiFmt(gecenH)} XP</b>${gecenH ? ` <span class="${buH >= gecenH ? "i70-art" : "i70-az"}">${buH >= gecenH ? "▲" : "▼"} %${Math.abs(Math.round((buH - gecenH) / gecenH * 100))}</span>` : ""}${enIyi ? ` · ${t("en iyi gün")} <b>${esc(enIyi[0])}</b> (${enIyi[1]} XP)` : ""}</span></div></section>`;
  }
  function kitapIlerleme() {
    const l = kitapSirali().map(([k]) => { const mods = kitapMod(k); const biten = mods.filter((m) => modulYuzde(m) >= 100).length; const okunan = mods.reduce((a, m) => a + mp(m.id).okunan.length, 0); const ders = mods.reduce((a, m) => a + m.dersler.length, 0); return { k, y: kitapYuzde(k), biten, n: mods.length, okunan, ders }; }).sort((a, b) => b.y - a.y || b.okunan - a.okunan);
    const baslanan = l.filter((x) => x.okunan > 0);
    return `<section class="kart i70-kitap"><div class="satir"><h3>${t("Kitap kitap ilerleme")}</h3><span class="ara-bosluk"></span><span class="soluk kucuk">${baslanan.length}/${l.length} ${t("kitaba başladın")}</span></div>
      <ul>${l.map((x) => `<li class="${x.okunan ? "" : "soluk"}"><a href="#/kitap/${x.k}" data-icerik>${esc(kitapAd(x.k))}</a><span class="i70-cubuk"><i style="width:${x.y}%;background:${D.kitaplar[x.k].renk || "var(--interactive-accent)"}"></i></span><b>%${x.y}</b><span class="soluk kucuk">${x.okunan}/${x.ders} ${t("ders")} · ${x.biten}/${x.n} ${t("modül tamam")}</span></li>`).join("")}</ul></section>`;
  }
  if (typeof sayfaIstatistik === "function") {
    const eskiIst = sayfaIstatistik;
    sayfaIstatistik = function () {
      const r = eskiIst.apply(this, arguments);
      try {
        baslikYaz(t("İlerleme"));
        const ust = ana().querySelector(".ust") || ana().firstElementChild;
        ust.insertAdjacentHTML("afterend", isiHaritasi());
        const bloklar = [...ana().querySelectorAll(":scope > .bolum-blok")].filter((b) => b.querySelector("h2[data-icerik]") && b.nextElementSibling?.querySelector("table"));
        if (bloklar.length) {
          bloklar[0].insertAdjacentHTML("beforebegin", kitapIlerleme() + `<div class="bolum-blok"><h2>${t("Modül modül ayrıntı")}</h2><span class="soluk kucuk">${t("Bir kitaba dokun: modüllerinin ders, test, görsel, senaryo ve isabet tablosu açılır.")}</span></div>`);
          for (const b of bloklar) {
            const kart = b.nextElementSibling; const d = document.createElement("details"); d.className = "i70-ayrinti";
            d.innerHTML = `<summary>${b.innerHTML}</summary>`; b.replaceWith(d); d.appendChild(kart);
          }
        } else ana().insertAdjacentHTML("beforeend", kitapIlerleme());
      } catch (e) { console.error(e); }
      return r;
    };
  }
})();
