# -*- coding: utf-8 -*-
"""İçerik kaydı.

Bu klasördeki her .py dosyası (adı _ ile başlamayan) içinde MODULLER = [...] listesi varsa otomatik yüklenir.
Yani yeni bir kitap/modül eklemek için dosyayı buraya koymak yeterli.

Modül biçimi:
{
 "id": "eb05", "kitap": "etkili", "bolum": "Pease'ten Seçmeler", "baslik": str, "alt": str, "ozet": str,
 "sayfalar": [int, ...],                        # (isteğe bağlı) kitaptaki PDF sayfaları
 "dersler": [ {"baslik": str, "metin": str, "noktalar": [str], "sayfalar": [int], "gorseller": [id]} ],
 "puf": [str],
 "senaryolar": [ {"durum", "soru", "secenekler": [str], "dogru": int, "aciklama"} ],
 "sorular":    [ {"soru", "secenekler": [str], "dogru": int, "aciklama", "zorluk": 1|2|3} ],
 "kartlar":    [ {"on", "arka"} ],
 "gorsel_sorular": [ {"gorsel": id, "kirp": [x0,y0,x1,y1], "soru", "secenekler", "dogru", "aciklama"} ],
}
Görsel id'leri  gorseller/<kitap>/<id>.jpg  (veya .png) dosyasına, sayfa numaraları
sayfalar/<kitap>/s<NNN>.jpg dosyasına karşılık gelir.
"""
import importlib
import os
import pkgutil

KLASOR = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(KLASOR)

KITAPLAR = {
    "beden": {
        "ad": "Beden Dili — The Definitive Book", "yazar": "Allan & Barbara Pease", "sira": 1, "renk": "#3b82f6", "simge": "✋",
        "aciklama": "Beden dilinin ana kitabı: avuçlar ve tokalaşma, gülümseme, kollar, eller, gözler, bacaklar, "
                    "bölgeler, kur sinyalleri, taklit ve ofis düzeni — bölge bölge, küme küme okumak.",
    },
    "etkili": {
        "ad": "Etkili Beden Dili", "yazar": "Sessiz Güç — derleme (Pease, Navarro, Keklik ve diğerleri)", "sira": 2,
        "renk": "#14b8a6", "simge": "👁",
        "aciklama": "Resimli derleme: eller, tokalaşma, gülümseme, gözler, bacaklar, mikro ifadeler, Navarro fotoğrafları, "
                    "aşkın ve flörtün beden dili, yalan, imaj ve görgü kuralları.",
    },
    "pandora": {
        "ad": "Pandora'nın Kutusu", "yazar": "Vin DiCarlo", "sira": 3, "renk": "#a855f7", "simge": "🗝",
        "aciklama": "Tam sistem: kadın zihninin 3 çatışması, 8 kadın tipi, reddedilmeden yaklaşma, soğuk okuma, sohbet, buluşma ve bağ kurma.",
    },
    "kaygi": {
        "ad": "Yaklaşma Kaygısını Yok Et", "yazar": "Charlie Valentino", "sira": 10, "renk": "#f97316", "simge": "🚶",
        "aciklama": "Yaklaşma kaygısının belirtileri ve kökleri, 13 strateji ve Direct Day Game yöntemi.",
    },
    "antiaa": {
        "ad": "The Anti-AA", "yazar": "Jack N. Raven", "sira": 11, "renk": "#fb7185", "simge": "🛡",
        "aciklama": "Yaklaşma kaygısını söküp atma sistemi.",
    },
    "jeffers": {
        "ad": "Korkuyu Hisset, Yine de Yap", "yazar": "Susan Jeffers", "sira": 12, "renk": "#eab308", "simge": "🔥",
        "aciklama": "Korkunun beş gerçeği, ‘halledebilirim’ zihniyeti, acıdan güce geçiş.",
    },
    "cues": {
        "ad": "Cues — Karizmanın Gizli Dili", "yazar": "Vanessa Van Edwards", "sira": 4, "renk": "#38bdf8", "simge": "✨",
        "aciklama": "Sözsüz, ses, sözel ve görsel ipuçlarıyla karizma: sıcaklık ve yetkinlik sinyalleri.",
    },
    "xray": {
        "ad": "Six-Minute X-Ray", "yazar": "Chase Hughes", "sira": 5, "renk": "#818cf8", "simge": "🔍",
        "aciklama": "Hızlı davranış profili: sözsüz sinyaller, ihtiyaç haritası, karar biçimleri.",
    },
    "usx": {
        "ad": "Undercover Sex Signals", "yazar": "Leil Lowndes", "sira": 6, "renk": "#f472b6", "simge": "💬",
        "aciklama": "Kadınların gizli ilgi sinyallerini okumak ve doğru karşılık vermek.",
    },
    "ses": {
        "ad": "Sesini Değiştir, Hayatını Değiştir", "yazar": "Morton Cooper", "sira": 7, "renk": "#22c55e", "simge": "🎙",
        "aciklama": "Doğru ses tonu ve rezonans; günlük ses egzersizleriyle etkili konuşma.",
    },
    "casanova": {
        "ad": "Conversation Casanova", "yazar": "Dave Perrotta", "sira": 8, "renk": "#c084fc", "simge": "🗣",
        "aciklama": "Sohbeti zahmetsizce başlatmak, sürdürmek ve flörtöz hale getirmek.",
    },
    "mesaj": {
        "ad": "The Message Game", "yazar": "White Ice", "sira": 9, "renk": "#2dd4bf", "simge": "📱",
        "aciklama": "Mesajlaşmayla tanışma ve buluşmaya geçiş.",
    },
    "noble": {
        "ad": "The Noble Art of Seducing Women", "yazar": "Noble Kezia", "sira": 13, "renk": "#f59e0b", "simge": "🎩",
        "aciklama": "Kadınlarla tanışma, çekim ve ilişki üzerine yazarın rehberi.",
    },
    "konus": {
        "ad": "Herkesle Konuşabilmek — 92 Küçük Taktik", "yazar": "Leil Lowndes", "sira": 14, "renk": "#06b6d4", "simge": "🤝",
        "aciklama": "İlk izlenim, sohbet başlatma, VIP gibi konuşma, ortak dil, iltifat, telefon, partiler ve üst düzey ilişkiler — 92 teknik.",
    },
    "karizma": {
        "ad": "Karizma Efsanesi", "yazar": "Olivia Fox Cabane", "sira": 15, "renk": "#fbbf24", "simge": "🌟",
        "aciklama": "Karizma öğrenilir: varlık, güç ve sıcaklık; zihinsel engeller, karizma stilleri, beden dili ve zor durumlar.",
    },
    "models": {
        "ad": "Models — Dürüstlükle Çekim", "yazar": "Mark Manson", "sira": 16, "renk": "#10b981", "simge": "🧭",
        "aciklama": "İhtiyaçsızlık, kırılganlığın gücü, dürüstlük, kutuplaşma, kaygıyı aşmak ve sağlıklı flört.",
    },
    "greene": {
        "ad": "Baştan Çıkarma Sanatı", "yazar": "Robert Greene", "sira": 17, "renk": "#e11d48", "simge": "🌹",
        "aciklama": "Baştan çıkarıcı karakter tipleri ve 24 adımlık süreç — tarihsel örnekler, manipülasyonu tanıma ve etik çerçeve.",
    },
    "voss": {
        "ad": "Never Split the Difference", "yazar": "Chris Voss", "sira": 18, "renk": "#0ea5e9", "simge": "⚖",
        "aciklama": "FBI müzakerecisinden taktik empati: aynalama, etiketleme, kalibre sorular, Ackerman pazarlığı ve kara kuğular.",
    },
    "cialdini": {
        "ad": "Influence — İknanın Psikolojisi", "yazar": "Robert B. Cialdini", "sira": 19, "renk": "#8b5cf6", "simge": "🧲",
        "aciklama": "Altı ikna silahı: karşılıklılık, tutarlılık, sosyal kanıt, sevme, otorite, kıtlık — ve nasıl hayır denir.",
    },
    "yes": {
        "ad": "Yes! — İknanın 50 Bilimsel Yolu", "yazar": "Goldstein, Martin & Cialdini", "sira": 20, "renk": "#84cc16", "simge": "✅",
        "aciklama": "Deneylerle kanıtlanmış 50 küçük ikna değişikliği.",
    },
    "kahneman": {
        "ad": "Hızlı ve Yavaş Düşünme", "yazar": "Daniel Kahneman", "sira": 21, "renk": "#a5b4fc", "simge": "🧠",
        "aciklama": "Sistem 1 ve Sistem 2, sezgisel yanılgılar, aşırı güven, beklenti teorisi ve iki benlik.",
    },
    "ekmanyuz": {
        "ad": "Unmasking the Face — Yüz İfadeleri", "yazar": "Paul Ekman & Wallace V. Friesen", "sira": 22, "renk": "#f43f5e", "simge": "🎭",
        "aciklama": "Altı temel duygunun yüzdeki haritası: şaşkınlık, korku, tiksinti, öfke, mutluluk, üzüntü; karışımlar ve yüzdeki aldatma.",
    },
    "ekmanduygu": {
        "ad": "Emotions Revealed — Duyguları Okumak", "yazar": "Paul Ekman", "sira": 23, "renk": "#fb923c", "simge": "😮",
        "aciklama": "Duyguların tetikleyicileri, duygusal davranışı yönetmek ve yüzdeki ince işaretleri tanımak.",
    },
    "simdi": {
        "ad": "Şimdinin Gücü", "yazar": "Eckhart Tolle", "sira": 26, "renk": "#a3e635", "simge": "🕯",
        "aciklama": "Zihinle özdeşleşmeden çıkmak, acı bedeni, şimdide olmak, iç beden, aydınlanmış ilişkiler ve teslimiyet.",
    },
    "nlp": {
        "ad": "NLP Göz Hareketleri", "yazar": "Bandler & Grinder modeli · Chase Hughes · bilimsel araştırmalar", "sira": 25, "renk": "#2dd4bf", "simge": "👀",
        "aciklama": "Göz erişim ipuçları haritası, duyusal dil (VAK), Six-Minute X-Ray ile göz okuma ve bilimin söyledikleri.",
    },
    "karanlik": {
        "ad": "Karanlık Psikoloji ve Manipülasyon", "yazar": "William Cooper", "sira": 24, "renk": "#64748b", "simge": "🕳",
        "aciklama": "Gizli duygusal manipülasyon teknikleri — tanımak, işaretlerini görmek ve korunmak.",
    },
    "natural": {
        "ad": "The Natural", "yazar": "Richard La Ruina", "sira": 27, "renk": "#f472b6", "simge": "🌿",
        "aciklama": "Yazarın ‘doğal’ yöntemi: içsel oyun, kaygı, yaklaşma, sohbet, çekim, rapor, mesajlaşma, buluşma ve ilişki — "
                    "rıza ve saygı odaklı eleştirel notlarla.",
    },
    "daygame": {
        "ad": "Daygame Mastery", "yazar": "Nick Krauser", "sira": 28, "renk": "#94a3b8", "simge": "🏙",
        "aciklama": "Gündüz tanışma modeli: zihniyet, hedefleme, durdurma, açılış, sohbet, mesajlaşma, uzun oyun ve buluşma — "
                    "kitabın baskı ve manipülasyon önerileri rıza ilkeleriyle eleştirilerek.",
    },
}

VARSAYILAN_BOLUM = {
    "beden": "Beden Dili", "pandora": "Pandora'nın Kutusu", "kaygi": "Yaklaşma Kaygısı", "jeffers": "Korku ve Cesaret",
}

MODULLER = []
OKUMA = []   # beden dili okuma testleri (okuma_*.py içindeki OKUMA listeleri)
_yuklendi = False


def _yukle():
    global _yuklendi
    if _yuklendi:
        return
    dosyalar = sorted(n for _, n, _ in pkgutil.iter_modules([KLASOR]) if not n.startswith("_"))

    def anahtar(ad):  # beden_2 < beden_10
        kok, _, num = ad.rpartition("_")
        return (kok, int(num)) if num.isdigit() else (ad, 0)

    for ad in sorted(dosyalar, key=anahtar):
        try:
            m = importlib.import_module(f"{__name__}.{ad}")
        except Exception as e:  # bozuk bir dosya bütün uygulamayı düşürmesin
            print(f"[içerik] {ad}.py yüklenemedi: {e}")
            continue
        for mod in getattr(m, "MODULLER", []) or []:
            mod.setdefault("bolum", VARSAYILAN_BOLUM.get(mod.get("kitap"), "Genel"))
            for k in ("dersler", "puf", "senaryolar", "sorular", "kartlar", "gorsel_sorular", "sayfalar"):
                mod.setdefault(k, [])
            MODULLER.append(mod)
        OKUMA.extend(getattr(m, "OKUMA", []) or [])
    _yuklendi = True


def yeniden_yukle():
    """İçerik dosyaları değişince (yeni kitap eklenince) modülleri baştan yükle."""
    global _yuklendi
    import sys
    for ad in [a for a in list(sys.modules) if a.startswith(__name__ + ".")]:
        del sys.modules[ad]
    importlib.invalidate_caches()
    MODULLER.clear()
    OKUMA.clear()
    _yuklendi = False
    _yukle()


def _gorsel_yolu(kitap, gid):
    if "/" in gid:  # zaten yol verilmiş
        return gid
    for uz in (".jpg", ".png", ".jpeg"):
        if os.path.exists(os.path.join(KOK, "gorseller", kitap, gid + uz)):
            return f"gorseller/{kitap}/{gid}{uz}"
    return None


def _sayfa_yolu(kitap, no):
    for uz in (".jpg", ".png"):
        yol = f"sayfalar/{kitap}/s{int(no):03d}{uz}"
        if os.path.exists(os.path.join(KOK, yol)):
            return yol
    return None


def _kaynaklar():
    """icerik/_kaynak.json: her dersin kitaptaki yeri (EPUB parça kimliği ya da PDF sayfası) ve ek görseller."""
    yol = os.path.join(KLASOR, "_kaynak.json")
    if not os.path.exists(yol):
        return {}
    try:
        import json
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"[içerik] _kaynak.json okunamadı: {e}")
        return {}


def _kitaplar_en():
    import json
    yol = os.path.join(KOK, "i18n", "kitaplar_en.json")
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


KITAPLAR_EN = _kitaplar_en()


def icerik_en():
    """i18n/en/<modül>.json çevirilerini tek sözlükte toplar (yalnızca yapısı uyan dosyalar)."""
    import json, glob
    _yukle()
    var = {m["id"]: m for m in MODULLER}
    cikti = {}
    for yol in sorted(glob.glob(os.path.join(KOK, "i18n", "en", "*.json"))):
        try:
            with open(yol, encoding="utf-8") as f:
                e = json.load(f)
        except Exception as ex:
            print(f"[içerik] {os.path.basename(yol)} okunamadı: {ex}")
            continue
        m = var.get(e.get("id"))
        if not m:
            continue
        uygun = all(len(e.get(k) or []) == len(m[k]) for k in ("dersler", "puf", "senaryolar", "sorular", "kartlar", "gorsel_sorular"))
        if not uygun:
            print(f"[içerik] {m['id']}: EN yapısı TR ile uyuşmuyor, atlandı")
            continue
        e.pop("kitap", None)
        cikti[m["id"]] = e
    return cikti


def paket():
    """Arayüze gönderilecek tüm içerik (görsel yolları çözülmüş)."""
    _yukle()
    KY = _kaynaklar()
    cikti = []
    for m in MODULLER:
        k = m["kitap"]
        mm = dict(m)
        kd = (KY.get(k) or {}).get("dersler", {}).get(m["id"], {})
        ke = (KY.get(k) or {}).get("ek_gorseller", {}).get(m["id"], {})
        dersler = []
        for i, d in enumerate(m["dersler"]):
            dd = dict(d)
            kay = kd.get(str(i), [])
            ids = list(d.get("gorseller", [])) + [g for g in ke.get(str(i), []) if g not in d.get("gorseller", [])]
            dd["gorseller"] = [g for g in (_gorsel_yolu(k, x) for x in ids) if g]
            sayfalar = list(d.get("sayfalar", [])) + [n for n in kay if isinstance(n, int) and n not in d.get("sayfalar", [])]
            dd["sayfa_yollari"] = [(n, s) for n, s in ((n, _sayfa_yolu(k, n)) for n in sayfalar) if s]
            dd["kaynak"] = [x for x in kay if isinstance(x, str)]
            dersler.append(dd)
        mm["dersler"] = dersler
        gs = []
        for gi, q in enumerate(m["gorsel_sorular"]):
            y = _gorsel_yolu(k, q.get("gorsel", ""))
            if y:
                qq = dict(q)
                qq["_i"] = gi
                qq["yol"] = y
                qq.setdefault("kirp", [0, 0, 1, 1])
                gs.append(qq)
        mm["gorsel_sorular"] = gs
        cikti.append(mm)
    kullanilan = {m["kitap"] for m in cikti}
    kitaplar = {kid: kb for kid, kb in KITAPLAR.items() if kid in kullanilan}
    # bilinmeyen kitap kimliği olan modüller için otomatik kayıt
    for kid in kullanilan - set(kitaplar):
        kitaplar[kid] = {"ad": kid.title(), "yazar": "", "sira": 99, "renk": "#64748b", "simge": "📘", "aciklama": ""}
    for kid, kb in kitaplar.items():
        d = os.path.join(KOK, "sayfalar", kid)
        kb = kitaplar[kid] = dict(kb)
        kb["sayfalar"] = sorted(f"sayfalar/{kid}/{f}" for f in os.listdir(d) if f.endswith((".jpg", ".png"))) if os.path.isdir(d) else []
        kb["okuyucu"] = os.path.exists(os.path.join(KOK, "kitap", kid + ".json"))
        if kid in KITAPLAR_EN:
            kb["en"] = KITAPLAR_EN[kid]
    okuma = []
    for q in OKUMA:
        y = _gorsel_yolu(q.get("kitap", ""), q.get("gorsel", ""))
        if y:
            qq = dict(q)
            qq["yol"] = y
            qq.setdefault("kirp", [0, 0, 1, 1])
            okuma.append(qq)
    return {"kitaplar": kitaplar, "moduller": cikti, "okuma": okuma}


def dogrula():
    _yukle()
    h = []
    gor = set()
    for m in MODULLER:
        if m.get("id") in gor:
            h.append(f"tekrar eden modül id: {m.get('id')}")
        gor.add(m.get("id"))
        for i, q in enumerate(m["sorular"] + m["senaryolar"] + m["gorsel_sorular"]):
            s = q.get("secenekler", [])
            if not isinstance(q.get("dogru"), int) or not (0 <= q["dogru"] < len(s)):
                h.append(f"{m['id']}: soru {i} doğru indeksi geçersiz")
    return h
