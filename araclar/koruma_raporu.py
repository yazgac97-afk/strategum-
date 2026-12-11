"""5.0 tabanına göre içerik koruma denetimi: kitap/modül kimlikleri, sayılar ve soru/kart içerik özetleri."""
import sys, os, json, hashlib
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, KOK)
import icerik
t = json.load(open(os.path.join(KOK, "araclar", "taban_5.0.json")))
p = icerik.paket(); M = p["moduller"]
sorun = []
if sorted(p["kitaplar"]) != t["kitaplar"]: sorun.append("kitap kimlikleri farklı")
say = {k: sum(len(m[k]) for m in M) for k in t["sayilar"]}
for k, v in t["sayilar"].items():
    if say[k] != v: sorun.append(f"{k}: {v} → {say[k]}")
ids = {m["id"]: m for m in M}
for mid, b in t["moduller"].items():
    m = ids.get(mid)
    if not m: sorun.append(f"modül eksik: {mid}"); continue
    h = hashlib.sha1(json.dumps({k: m[k] for k in ("sorular", "senaryolar", "kartlar", "gorsel_sorular")}, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()[:12]
    gs = [{k: v for k, v in q.items() if k != "_i"} for q in m["gorsel_sorular"]]
    h2 = hashlib.sha1(json.dumps({"sorular": m["sorular"], "senaryolar": m["senaryolar"], "kartlar": m["kartlar"], "gorsel_sorular": gs}, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]
    if b["hash"] not in (h, h2): sorun.append(f"{mid}: soru/kart içeriği değişmiş")
yeni = set(ids) - set(t["moduller"])
okuma = [o["id"] for o in p["okuma"]]
if okuma != t["okuma_idler"]: sorun.append("okuma soru kimlikleri farklı")
print(json.dumps({"kitap": len(p["kitaplar"]), "modul": len(M), **say, "okuma": len(okuma), "yeni_modul": sorted(yeni), "en_modul": len(icerik.icerik_en()), "sorun": sorun}, ensure_ascii=False, indent=1))
