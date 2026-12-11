"""Yapay zekâ asistanının arayacağı kitap bilgisi: web/bilgi.js (window.BILGI = [[kod, ref, başlık, metin], ...])
Kullanım: python3 bilgi_yap.py <uygulama_klasoru>
 - Okuyucusu olan kitaplar: kitap/<kod>.json parçaları (ref = kNNN)
 - PDF kitaplar: sayfa metinleri (ref = sNNN)
"""
import json, os, re, sys, html

kok = sys.argv[1]
cikti = []


def temiz(t):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t).strip()


kd = os.path.join(kok, "kitap")
for f in sorted(os.listdir(kd)) if os.path.isdir(kd) else []:
    if not f.endswith(".json") or f.startswith("_"):
        continue
    kod = f[:-5]
    B = json.load(open(os.path.join(kd, f), encoding="utf-8"))
    for t in B["toc"]:
        metin = temiz(B["parcalar"].get(t["id"], ""))
        if len(metin) < 40:
            continue
        # uzun parçaları ~2500 karakterlik dilimlere böl (aynı ref)
        for i in range(0, len(metin), 2500):
            cikti.append([kod, t["id"], t["baslik"][:80], metin[i:i + 2600]])

SAYFA_KAYNAK = {  # kod -> (klasör, dosya kalıbı)
    "pandora": ("/home/claude/kitaplar/sayfa/pandora", "s{:03d}.txt"),
    "antiaa": ("/home/claude/kitaplar/sayfa/antiaa", "s{:03d}.txt"),
    "etkili": ("/home/claude/ebd/ocr", "p{}.txt"),
    "perper": ("/home/claude/sinyal/metin/perper", "s{:03d}.txt"),
    "webbink": ("/home/claude/sinyal/metin/webbink", "s{:03d}.txt"),
    "sozluk": ("/home/claude/sinyal/metin/sozluk", "s{:03d}.txt"),
}
istenen = [a for a in sys.argv[2:]] or ["pandora", "antiaa", "etkili"]
for kod in istenen:
    klasor, kalip = SAYFA_KAYNAK[kod]
    if not os.path.isdir(klasor):
        continue
    for n in range(1, 2000):
        yol = os.path.join(klasor, kalip.format(n))
        if not os.path.exists(yol):
            if n > 5:
                break
            continue
        metin = re.sub(r"\s+", " ", open(yol, encoding="utf-8", errors="replace").read()).strip()
        if len(metin) < 60:
            continue
        cikti.append([kod, f"s{n:03d}", f"sayfa {n}", metin[:3200]])

yol = os.path.join(kok, "web", "bilgi.js")
with open(yol, "w", encoding="utf-8") as fh:
    fh.write("window.BILGI=" + json.dumps(cikti, ensure_ascii=False, separators=(",", ":")) + ";")
print(yol, len(cikti), "parça,", round(os.path.getsize(yol) / 1e6, 1), "MB")
