"""APK'yı birleştirir, imzalar (jarsigner, v1) ve hizalar.
Kullanım: python3 apkpaketle.py <base.apk> <classes.dex> <www_klasoru> <keystore> <cikti.apk>
"""
import os, subprocess, sys, zipfile

base, dex, www, ks, cikti = sys.argv[1:6]
SIFRE = "bedendili-imza"
ham = cikti + ".ham.apk"
imzali = cikti + ".imzali.apk"
SIKISTIRMA = (".png", ".jpg", ".jpeg", ".ttf", ".ico")

with zipfile.ZipFile(ham, "w") as z:
    with zipfile.ZipFile(base) as b:
        for i in b.infolist():
            veri = b.read(i.filename)
            z.writestr(zipfile.ZipInfo(i.filename, (1981, 1, 1, 0, 0, 0)), veri,
                       compress_type=zipfile.ZIP_STORED if i.filename == "resources.arsc" or i.filename.endswith(".png") else zipfile.ZIP_DEFLATED)
    z.write(dex, "classes.dex", compress_type=zipfile.ZIP_DEFLATED)
    for kok, _, dosyalar in os.walk(www):
        for f in sorted(dosyalar):
            yol = os.path.join(kok, f)
            ad = "assets/www/" + os.path.relpath(yol, www).replace(os.sep, "/")
            z.write(yol, ad, compress_type=zipfile.ZIP_STORED if f.lower().endswith(SIKISTIRMA) else zipfile.ZIP_DEFLATED)

if not os.path.exists(ks):
    subprocess.run(["keytool", "-genkeypair", "-keystore", ks, "-alias", "eray", "-keyalg", "RSA", "-keysize", "2048",
                    "-validity", "12000", "-storepass", SIFRE, "-keypass", SIFRE, "-dname", "CN=Eray Yazgac, O=Kisisel, C=TR"],
                   check=True, capture_output=True)
subprocess.run(["jarsigner", "-keystore", ks, "-storepass", SIFRE, "-keypass", SIFRE, "-sigalg", "SHA256withRSA",
                "-digestalg", "SHA-256", "-signedjar", imzali, ham, "eray"], check=True, capture_output=True)

# hizalama: sıkıştırılmamış girdilerin verisi 4 bayt sınırında başlasın
with zipfile.ZipFile(imzali) as g, open(cikti, "wb") as fh:
    with zipfile.ZipFile(fh, "w") as z:
        for i in g.infolist():
            veri = g.read(i.filename)
            yeni = zipfile.ZipInfo(i.filename, i.date_time)
            yeni.compress_type = i.compress_type
            yeni.external_attr = i.external_attr
            if i.compress_type == zipfile.ZIP_STORED:
                bas = fh.tell() + 30 + len(i.filename.encode("utf-8"))
                dolgu = (4 - bas % 4) % 4
                yeni.extra = b"\x00" * dolgu if dolgu == 0 else (b"\xff\xff" + (dolgu - 4 if dolgu >= 4 else 0).to_bytes(2, "little") if False else b"")
                # basit dolgu: boş extra alanı (kimlik 0xD935 Android hizalama) — en az 4 bayt gerekir
                if dolgu:
                    dolgu += 4
                    yeni.extra = (0xD935).to_bytes(2, "little") + (dolgu - 4).to_bytes(2, "little") + b"\x00" * (dolgu - 4)
            z.writestr(yeni, veri)
os.remove(ham); os.remove(imzali)
dog = subprocess.run(["jarsigner", "-verify", cikti], capture_output=True, text=True)
print("APK:", cikti, round(os.path.getsize(cikti) / 1e6, 1), "MB |", (dog.stdout.strip().splitlines() or ["?"])[-1])
