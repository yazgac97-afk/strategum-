"""Masaüstü web uygulamasından Android WebView için statik bir www klasörü üretir.

Kullanım: python3 hazirla.py <uygulama_klasoru> <hedef_www> <uygulama_id>
 - /api/icerik  -> icerik.js (window.ICERIK)
 - /api/ilerleme -> localStorage
 - mutlak yollar -> göreli yollar; kitap JSON'ları XHR ile okunur
"""
import json, os, re, shutil, sys

kaynak, hedef, uid = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, kaynak)
import icerik  # noqa: E402

if os.path.exists(hedef):
    shutil.rmtree(hedef)
os.makedirs(hedef)
for alt in ("web", "gorseller", "sayfalar", "kitap"):
    if os.path.isdir(os.path.join(kaynak, alt)):
        shutil.copytree(os.path.join(kaynak, alt), os.path.join(hedef, alt))

paket = icerik.paket()
with open(os.path.join(hedef, "icerik.js"), "w", encoding="utf-8") as f:
    f.write("window.ICERIK=" + json.dumps(paket, ensure_ascii=False, separators=(",", ":")) + ";")
with open(os.path.join(hedef, "icerik_en.js"), "w", encoding="utf-8") as f:
    f.write("window.ICERIK_EN=" + json.dumps(icerik.icerik_en(), ensure_ascii=False, separators=(",", ":")) + ";")

# index.html
h = open(os.path.join(kaynak, "web", "index.html"), encoding="utf-8").read()
h = h.replace("{{v}}", "a")
h = h.replace('="/web/', '="web/')
h = h.replace('<script>window.AKADEMI_SURUM = "a";</script>', '<script>window.AKADEMI_SURUM = "";</script>')
h = h.replace('<script src="web/i18n_en.js?v=a"></script>', '<script src="web/android.js"></script>\n<script src="icerik.js"></script>\n<script src="web/i18n_en.js?v=a"></script>')
h = h.replace('<link rel="manifest" href="web/manifest.json">', '')
assert 'web/android.js' in h
h = h.replace("<head>", '<head>\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', 1) if 'name="viewport"' not in h else h
open(os.path.join(hedef, "index.html"), "w", encoding="utf-8").write(h)

# stil: yazı tipi yolları göreli
css = open(os.path.join(hedef, "web", "style.css"), encoding="utf-8").read()
css = css.replace('url("/web/fonts/', 'url("fonts/')
css += "\n/* Android: kendi kapatma kartı ve masaüstü sunucusu yok */\n"
css += """
/* Android */
#alinti-yazdir, #kapat-kart { display: none !important; }
body { -webkit-tap-highlight-color: transparent; overscroll-behavior: none; }
"""
open(os.path.join(hedef, "web", "style.css"), "w", encoding="utf-8").write(css)

# android.js: depolama ve onay köprüsü
anahtar = f"{uid}_ilerleme"
open(os.path.join(hedef, "web", "android.js"), "w", encoding="utf-8").write(f"""
window.ANDROID = true;
window.ilerlemeOku = function () {{ try {{ return JSON.parse(localStorage.getItem("{anahtar}") || "{{}}"); }} catch (e) {{ return {{}}; }} }};
window.ilerlemeYaz = function (P) {{ try {{ localStorage.setItem("{anahtar}", JSON.stringify(P)); return true; }} catch (e) {{ return false; }} }};
(function () {{
  var son = {{ m: null, t: 0 }};
  window.confirm = function (m) {{
    var n = Date.now();
    if (son.m === m && n - son.t < 5000) {{ son.m = null; return true; }}
    son = {{ m: m, t: n }};
    if (window.bildir) bildir("Emin misin? Onaylamak için 5 sn içinde tekrar dokun.");
    return false;
  }};
  window.print = function () {{}};
}})();
""")

# app.js yamaları
js = open(os.path.join(hedef, "web", "app.js"), encoding="utf-8").read()
def yama(eski, yeni, say=1):
    global js
    assert js.count(eski) >= 1, eski[:80]
    js = js.replace(eski, yeni) if say == 0 else js.replace(eski, yeni, say)

yama('const yap = () => fetch("/api/ilerleme", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(P) })\n    .catch(() => bildir("İlerleme kaydedilemedi — konsol penceresi açık mı?"));',
     'const yap = () => { if (!ilerlemeYaz(P)) bildir("İlerleme kaydedilemedi"); };')

yama('function kitapYukle(kod) { return (KITAP_ONBELLEK[kod] ||= fetch(`/kitap/${kod}.json`).then((r) => r.json())); }',
     'function kitapYukle(kod) { return (KITAP_ONBELLEK[kod] ||= new Promise((ok, red) => { const x = new XMLHttpRequest(); x.open("GET", `kitap/${kod}.json`); x.onload = () => { try { ok(JSON.parse(x.responseText)); } catch (e) { red(e); } }; x.onerror = red; x.send(); })); }')
js = js.replace('src="/${', 'src="${').replace('src="/gorseller/', 'src="gorseller/').replace('src="/web/', 'src="web/')
open(os.path.join(hedef, "web", "app.js"), "w", encoding="utf-8").write(js)
# sayfalar.js yamaları (başlatma ve ayarlar burada)
js = open(os.path.join(hedef, "web", "sayfalar.js"), encoding="utf-8").read()
yama('const [ic, il] = await Promise.all([fetch("/api/icerik").then((r) => r.json()), fetch("/api/ilerleme").then((r) => r.json())]);',
     'const [ic, il] = [window.ICERIK, ilerlemeOku()];')
# ayarlar: indir/yükle yerine kopyala/yapıştır; kapat kartını gizle
yama('<div class="satir"><button class="dugme" id="disa">İlerlemeyi indir</button><label class="dugme">İlerleme yükle<input type="file" id="ice" accept=".json" hidden></label>',
     '<div class="satir"><button class="dugme" id="disa">İlerlemeyi kopyala</button><button class="dugme" id="ice-ac">Yapıştırarak yükle</button>')
yama('<p class="soluk kucuk">İlerlemen uygulama klasöründe <b>veri/ilerleme.json</b> dosyasında; her gün otomatik yedek alınır (veri/yedek_GGAAYY.json).</p>',
     '<p class="soluk kucuk">İlerlemen telefonda bu uygulamanın içinde saklanır. Bilgisayarla taşımak için: bilgisayarda “İlerlemeyi indir” ile aldığın dosyanın içeriğini buraya yapıştırabilirsin; telefondakini de kopyalayıp bilgisayara aktarabilirsin.</p><textarea id="ice-metin" rows="5" placeholder="İlerleme JSON metnini buraya yapıştır…" style="display:none;width:100%;margin:8px 0;padding:10px;border-radius:10px;background:var(--zemin);color:inherit;border:1px solid var(--cizgi);font:12px monospace"></textarea>')

yama('$("#disa").onclick = () => { const u = URL.createObjectURL(new Blob([JSON.stringify(P, null, 1)], { type: "application/json" })); const l = document.createElement("a"); l.href = u; l.download = "strategum_ilerleme.json"; l.click(); };',
     '$("#disa").onclick = () => kopyala(JSON.stringify(P));\n'
     '  $("#ice-ac").onclick = () => { const t = $("#ice-metin"); if (t.style.display === "none") { t.style.display = "block"; t.focus(); $("#ice-ac").textContent = "Yüklemeyi onayla"; return; }\n'
     '    try { const v = JSON.parse(t.value); if (!v.ayarlar) throw 0; P = Object.assign(bosIlerleme(), v); kaydet(true); temaUygula(); yanCiz(); bildir("İlerleme yüklendi"); sayfaAyarlar(); } catch (e) { bildir("Bu metin bir ilerleme kaydı değil."); } };')
js = js.replace('src="/${', 'src="${').replace('src="/gorseller/', 'src="gorseller/').replace('src="/web/', 'src="web/')
open(os.path.join(hedef, "web", "sayfalar.js"), "w", encoding="utf-8").write(js)
for ad in ("kabuk.js", "asistan.js", "okuma.js", "i18n.js", "kavram.js"):
    y = os.path.join(hedef, "web", ad); x = open(y, encoding="utf-8").read()
    x = x.replace('src="/${', 'src="${').replace('src="/gorseller/', 'src="gorseller/').replace('src="/web/', 'src="web/')
    open(y, "w", encoding="utf-8").write(x)
kalan = re.findall(r'(?:src|href)="/[a-z$]', js) + re.findall(r'fetch\([`"]/', js)
print("www hazır:", hedef, "| kalan mutlak yol/fetch:", kalan)
