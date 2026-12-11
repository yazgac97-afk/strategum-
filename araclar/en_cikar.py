"""TR modüllerinden çevrilecek alanları i18n/tr_kaynak/<modid>.json olarak çıkarır.
Kullanım: python3 araclar/en_cikar.py beden_1 voss_2 ...   (dosya adları)  ya da  --kitap voss"""
import sys, os, json, importlib
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, KOK)
import icerik; icerik._yukle()
def iskelet(m):
    return {"id": m["id"], "kitap": m["kitap"], "bolum": m["bolum"], "baslik": m["baslik"], "alt": m["alt"], "ozet": m["ozet"],
            "dersler": [{"baslik": d["baslik"], "metin": d["metin"], "noktalar": d.get("noktalar", [])} for d in m["dersler"]],
            "puf": list(m["puf"]),
            "senaryolar": [{"durum": s["durum"], "soru": s["soru"], "secenekler": s["secenekler"], "aciklama": s["aciklama"]} for s in m["senaryolar"]],
            "sorular": [{"soru": s["soru"], "secenekler": s["secenekler"], "aciklama": s["aciklama"]} for s in m["sorular"]],
            "kartlar": [{"on": k["on"], "arka": k["arka"]} for k in m["kartlar"]],
            "gorsel_sorular": [{"soru": g["soru"], "secenekler": g["secenekler"], "aciklama": g["aciklama"]} for g in m["gorsel_sorular"]]}
args = sys.argv[1:]
mods = []
if args and args[0] == "--kitap":
    mods = [m for m in icerik.MODULLER if m["kitap"] in args[1:]]
else:
    for f in args:
        mods += importlib.import_module("icerik." + f).MODULLER
for m in mods:
    json.dump(iskelet(m), open(f"{KOK}/i18n/tr_kaynak/{m['id']}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(mods), "modül çıkarıldı:", " ".join(m["id"] for m in mods))
