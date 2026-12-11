# -*- coding: utf-8 -*-
"""Strategum (Beden Dili Akademi) — yerel sunucu.

Çalıştırma:  python main.py   (ya da baslat.bat'a çift tıkla)
Ek kütüphane gerekmez; yalnızca Python 3.8+.
Tarayıcıda http://127.0.0.1:<port>/ adresinde açılır. Pencereyi kapatmak için bu siyah konsolu kapat.
"""
import json
import os
import sys
import threading
import time
import webbrowser
import subprocess
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, unquote

KOK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KOK)
VERI = os.path.join(KOK, "veri")
ILERLEME = os.path.join(VERI, "ilerleme.json")
os.makedirs(VERI, exist_ok=True)
if sys.stdout is None or sys.stderr is None or os.path.basename(sys.executable).lower().startswith("pythonw"):
    # pythonw ile (konsolsuz) çalışırken çıktıyı dosyaya yaz
    _log = open(os.path.join(VERI, "akademi.log"), "a", encoding="utf-8", buffering=1)
    sys.stdout = sys.stderr = _log
    print("\n---", time.strftime("%Y-%m-%d %H:%M:%S"), sys.executable)

import icerik  # noqa: E402

_kilit = threading.Lock()
SURUM = "6.2"
_icerik_json = None
_icerik_damga = None


def _damga():
    """İçerik ve görsel klasörlerinin son değişiklik damgası (yeni kitap eklenince otomatik yenilemek için)."""
    d = []
    for alt in ("icerik", "gorseller", "sayfalar", "kitap", "i18n", os.path.join("i18n", "en")):
        yol = os.path.join(KOK, alt)
        if os.path.isdir(yol):
            for ad in os.listdir(yol):
                try:
                    d.append((ad, os.path.getmtime(os.path.join(yol, ad))))
                except OSError:
                    pass
    return tuple(sorted(d))


def icerik_json():
    global _icerik_json, _icerik_damga
    with _kilit:
        dm = _damga()
        if _icerik_json is None or dm != _icerik_damga:
            if _icerik_json is not None:
                icerik.yeniden_yukle()
            _icerik_json = json.dumps(icerik.paket(), ensure_ascii=False).encode("utf-8")
            _icerik_damga = dm
        return _icerik_json


_en_json = None
_en_damga = None


def icerik_en_json():
    global _en_json, _en_damga
    with _kilit:
        dm = _damga()
        if _en_json is None or dm != _en_damga:
            _en_json = json.dumps(icerik.icerik_en(), ensure_ascii=False).encode("utf-8")
            _en_damga = dm
        return _en_json


class Isleyici(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=KOK, **kw)

    def log_message(self, fmt, *args):  # konsolu sessiz tut
        pass

    def end_headers(self):
        statik_resim = self.path.startswith(("/gorseller/", "/sayfalar/", "/web/fonts/"))
        self.send_header("Cache-Control", "max-age=86400" if statik_resim else "no-cache")
        super().end_headers()

    def _json(self, veri, kod=200):
        b = veri if isinstance(veri, bytes) else json.dumps(veri, ensure_ascii=False).encode("utf-8")
        self.send_response(kod)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        yol = urlparse(self.path).path
        if yol == "/" or yol == "/index.html":
            with open(os.path.join(KOK, "web", "index.html"), encoding="utf-8") as f:
                b = f.read().replace("{{v}}", SURUM).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)
            return
        if yol == "/api/saglik":
            return self._json({"uygulama": "akademi", "surum": SURUM})
        if yol == "/api/icerik":
            return self._json(icerik_json())
        if yol == "/api/icerik_en":
            return self._json(icerik_en_json())
        if yol == "/api/ilerleme":
            with _kilit:
                if os.path.exists(ILERLEME):
                    with open(ILERLEME, "rb") as f:
                        return self._json(f.read())
            return self._json({})
        # yalnızca izin verilen klasörlerden statik dosya
        ilk = unquote(yol).lstrip("/").split("/")[0]
        if ilk not in ("web", "gorseller", "sayfalar", "kitap", "veri"):
            self.send_error(404)
            return
        return super().do_GET()

    def do_POST(self):
        yol = urlparse(self.path).path
        if yol == "/api/kapat":
            self._json({"tamam": True})
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return
        if yol != "/api/ilerleme":
            self.send_error(404)
            return
        n = int(self.headers.get("Content-Length", "0"))
        govde = self.rfile.read(n)
        try:
            json.loads(govde.decode("utf-8"))
        except Exception:
            return self._json({"hata": "geçersiz json"}, 400)
        with _kilit:
            gecici = ILERLEME + ".tmp"
            with open(gecici, "wb") as f:
                f.write(govde)
            os.replace(gecici, ILERLEME)
            # günlük yedek
            yedek = os.path.join(VERI, "yedek_" + time.strftime("%Y%m%d") + ".json")
            if not os.path.exists(yedek):
                with open(yedek, "wb") as f:
                    f.write(govde)
        return self._json({"tamam": True})


def pencere_ac(adres):
    """Windows'ta Edge/Chrome'u uygulama penceresi olarak açmayı dener; olmazsa varsayılan tarayıcı."""
    if sys.platform.startswith("win"):
        adaylar = []
        for kok in (os.environ.get("PROGRAMFILES(X86)", ""), os.environ.get("PROGRAMFILES", ""), os.environ.get("LOCALAPPDATA", "")):
            if kok:
                adaylar += [os.path.join(kok, "Microsoft", "Edge", "Application", "msedge.exe"),
                            os.path.join(kok, "Google", "Chrome", "Application", "chrome.exe")]
        for exe in adaylar:
            if os.path.exists(exe):
                try:
                    subprocess.Popen([exe, "--app=" + adres, "--start-maximized"])
                    return
                except OSError:
                    pass
    webbrowser.open(adres)


def zaten_calisiyor():
    """Çalışan bir Akademi sunucusu varsa adresini döndürür. Eski sürümse kapatır ve None döndürür."""
    for p in range(8765, 8800):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{p}/api/saglik", timeout=0.4) as r:
                bilgi = json.loads(r.read().decode("utf-8"))
        except Exception:
            continue
        if bilgi.get("uygulama") != "akademi":
            continue
        if bilgi.get("surum") == SURUM:
            return f"http://127.0.0.1:{p}/"
        try:  # eski sürüm: kapat, yenisini başlatacağız
            urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{p}/api/kapat", data=b"{}", method="POST"), timeout=2)
        except Exception:
            pass
        time.sleep(1.5)
    return None


def main():
    acik = zaten_calisiyor()
    if acik:  # ikinci kez tıklanınca yeni sunucu açma, pencereyi aç
        if "--tarayicisiz" not in sys.argv:
            pencere_ac(acik + "?v=" + SURUM)
        return
    hatalar = icerik.dogrula()
    if hatalar:
        print("İçerik uyarıları:")
        for h in hatalar[:20]:
            print("  -", h)
    port = 8765
    sunucu = None
    for p in range(8765, 8800):
        try:
            sunucu = ThreadingHTTPServer(("127.0.0.1", p), Isleyici)
            port = p
            break
        except OSError:
            continue
    if sunucu is None:
        print("Boş port bulunamadı.")
        sys.exit(1)
    adres = f"http://127.0.0.1:{port}/"
    k = icerik.paket()
    print("=" * 60)
    print("  BEDEN DİLİ AKADEMİ 3")
    print("=" * 60)
    for kid, kb in k["kitaplar"].items():
        n = sum(1 for m in k["moduller"] if m["kitap"] == kid)
        if n:
            print(f"  {kb['ad']:<34} {n:>3} modül")
    print("-" * 60)
    print("  Uygulama tarayıcıda açılıyor:", adres)
    print("  Açılmazsa bu adresi tarayıcına yapıştır.")
    print("  Kapatmak için bu pencereyi kapat (ya da Ctrl+C).")
    print("=" * 60)
    if "--tarayicisiz" not in sys.argv:
        threading.Timer(0.6, lambda: pencere_ac(adres + "?v=" + SURUM)).start()
    try:
        sunucu.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
