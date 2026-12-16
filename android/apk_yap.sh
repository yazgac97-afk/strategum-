#!/bin/bash
# Strategum APK: mevcut imzalı paketin derlenmiş manifest/kaynaklarını yerinde günceller, yeni www'yi ekler, aynı anahtarla imzalar.
set -e
cd /home/claude/apkarac
VC=${1:-7}; VN=${2:-2.0}
rm -rf bd && mkdir -p bd/taban
python3 hazirla.py /home/claude/strategum bd/www bedendili
python3 axml.py eski/AndroidManifest.xml bd/taban/AndroidManifest.xml $VC $VN
python3 - <<'P'
import struct, shutil, os
b = bytearray(open("eski/resources.arsc", "rb").read())
for eski, yeni in ((0xFF10242B, 0xFF0B0D10), (0xFFF0B44C, 0xFFC7AC82)):
    p, q = struct.pack("<I", eski), struct.pack("<I", yeni); n = b.count(p); assert n >= 1; b = b.replace(p, q); print(hex(eski), "→", hex(yeni), n)
open("bd/taban/resources.arsc", "wb").write(b)
for d, n in (("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)):
    os.makedirs(f"bd/taban/res/mipmap-{d}-v4", exist_ok=True)
    shutil.copy(f"/home/claude/strategum/marka/png/android-mipmap-{n}.png", f"bd/taban/res/mipmap-{d}-v4/ic_launcher.png")
P
(cd bd/taban && python3 -c "
import zipfile,os
with zipfile.ZipFile('../base.apk','w') as z:
    for k,_,fs in os.walk('.'):
        for f in fs:
            y=os.path.join(k,f)[2:]; z.write(y, y, compress_type=zipfile.ZIP_STORED if y.endswith(('.png','.arsc')) else zipfile.ZIP_DEFLATED)
")
python3 dexyaz2.py com.eray.bedendili bd/classes.dex   # WebView + dosya seçici (fotoğraf ekleme)
python3 apkpaketle.py bd/base.apk bd/classes.dex bd/www imza_bedendili.jks Strategum.apk
rm -f Strategum.apk.ham.apk Strategum.apk.imzali.apk
python3 axml.py --oku <(unzip -p Strategum.apk AndroidManifest.xml) | grep -E "version|SdkVersion|label|package"
jarsigner -verify -certs Strategum.apk 2>/dev/null | grep -E "verified|SHA-256" | head -3
unzip -p Strategum.apk META-INF/ERAY.RSA | openssl pkcs7 -inform DER -print_certs | openssl x509 -noout -fingerprint -sha256
ls -la Strategum.apk; sha256sum Strategum.apk
