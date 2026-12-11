"""Arayüz sözlüğünü üretir: i18n/ui/ui_en.json (+ ek_en.json) → web/i18n_en.js"""
import json, re, os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = json.load(open(os.path.join(KOK, "i18n/ui/ui_en.json"), encoding="utf-8"))
ek = json.load(open(os.path.join(KOK, "i18n/ui/ek_en.json"), encoding="utf-8"))
tam, kalip = {}, []
for tr, en in m.items():
    if tr == en and not re.search(r"[ğşıİçöüĞŞÇÖÜ]", tr): continue
    if "#" not in tr: tam[re.sub(r"\s+", " ", tr).strip()] = en; continue
    parcalar = tr.split("#")
    rx = "^" + "([^·]+?)".join(re.escape(p) for p in parcalar) + "$"
    sayac = [0]
    def sirali(_):
        sayac[0] += 1; return "$" + str(sayac[0])
    hedef = re.sub(r"\{(\d+)\}", lambda x: "$" + x.group(1), en)
    if "#" in hedef: hedef = re.sub("#", sirali, hedef)
    kalip.append((len(tr.replace("#", "")), rx, hedef))
kalip.sort(key=lambda x: -x[0])
tam.update(ek["tam"])
desen = [(9999, rx, h) for rx, h in ek["desen"]] + kalip
js = "/* Strategum arayüz sözlüğü (TR → EN). Üretildi: araclar/sozluk_yap.py */\nwindow.I18N_EN = " + json.dumps(tam, ensure_ascii=False, indent=0) + ";\n"
js += "window.I18N_EN_KALIP = [" + ",\n".join(f"[new RegExp({json.dumps(rx, ensure_ascii=False)}), {json.dumps(h, ensure_ascii=False)}]" for _, rx, h in desen) + "];\n"
open(os.path.join(KOK, "web/i18n_en.js"), "w", encoding="utf-8").write(js)
print(len(tam), "tam", len(desen), "kalıp")
