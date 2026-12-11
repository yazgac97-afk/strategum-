# Strategum

Eray'ın kişisel öğrenme platformu: 28 kitap, 600 modül; dersler, testler, görsel sorular, kartlar, okuyucu, arama ve AI asistan. Masaüstü (Python, `main.py`) ve Android (APK).

## İndirmek
Sağdaki **Releases** bölümünde en üstteki sürüm:
- **Strategum.apk** – telefona. Aynı imzayla güncellendiği için eski sürümün üstüne kurulur, ilerlemen korunur.
- **Strategum_Masaustu_X.zip** – bilgisayara. Çıkar, `baslat.bat`'a çift tıkla.

## Yapı
- `main.py`, `web/`, `sayfalar/`, `icerik/`, `kitap/`, `gorseller/`, `i18n/` – uygulama
- `veri/` – ilerleme dosyaları burada oluşur; repoda tutulmaz
- `android/` – APK yapım araçları (imza anahtarı repoda değildir)
- `dist/` – yayınlanan APK'nın parçaları; `dist/SURUM` değişince Release akışı çalışır

Repo gizli tutulmalıdır: kitap içerikleri kişisel çalışma içindir.
