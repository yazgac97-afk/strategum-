"""i18n/en/<modid>.json dosyalarını TR kaynağına göre denetler.
Kullanım: python3 araclar/en_dogrula.py bd01 bd02 ...   (boş: hepsi)"""
import sys, os, json, re, glob
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRK = re.compile(r"[ğĞşŞıİçÇöÖüÜ]")
ids = sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(f"{KOK}/i18n/en/*.json"))
toplam_hata = 0
for mid in ids:
    h = []
    try:
        tr = json.load(open(f"{KOK}/i18n/tr_kaynak/{mid}.json", encoding="utf-8"))
    except FileNotFoundError:
        print(mid, "TR kaynak yok"); continue
    try:
        en = json.load(open(f"{KOK}/i18n/en/{mid}.json", encoding="utf-8"))
    except FileNotFoundError:
        print(mid, "EN dosyası yok"); toplam_hata += 1; continue
    except Exception as e:
        print(mid, "JSON bozuk:", e); toplam_hata += 1; continue
    if en.get("id") != mid: h.append("id farklı")
    for k in ("bolum", "baslik", "alt", "ozet"):
        if not str(en.get(k, "")).strip(): h.append(f"{k} boş")
    def bak(yol, a, b):
        if isinstance(a, list):
            if not isinstance(b, list) or len(a) != len(b): h.append(f"{yol}: uzunluk {len(a)} ≠ {len(b) if isinstance(b, list) else type(b).__name__}"); return
            for i, (x, y) in enumerate(zip(a, b)): bak(f"{yol}[{i}]", x, y)
        elif isinstance(a, dict):
            if not isinstance(b, dict): h.append(f"{yol}: sözlük değil"); return
            for k in a:
                if k in ("id", "kitap"): continue
                if k not in b: h.append(f"{yol}.{k} eksik"); continue
                bak(f"{yol}.{k}", a[k], b[k])
        else:
            if not str(b).strip() and str(a).strip(): h.append(f"{yol}: boş")
            elif TRK.search(str(b)) and len(TRK.findall(str(b))) > 2: h.append(f"{yol}: Türkçe karakter kalmış: {str(b)[:60]}")
    for k in ("dersler", "puf", "senaryolar", "sorular", "kartlar", "gorsel_sorular"):
        bak(k, tr[k], en.get(k))
    # şık kopyası: aynı soruda tekrar eden seçenek
    for k in ("senaryolar", "sorular", "gorsel_sorular"):
        for i, q in enumerate(en.get(k, []) or []):
            s = [x.strip().lower() for x in q.get("secenekler", [])]
            if len(set(s)) != len(s): h.append(f"{k}[{i}]: tekrar eden şık")
    toplam_hata += len(h)
    print(mid, "OK" if not h else f"{len(h)} sorun", *h[:8], sep="\n  " if h else " ")
print("TOPLAM SORUN:", toplam_hata)
