"""Strategum.exe — Windows başlatıcısı (PyInstaller ile Python gömülü olarak derlenir; bilgisayarda Python gerekmez).

Uygulamanın kendisi (main.py, icerik/, web/ ...) exe'nin yanındaki klasörden çalışır; böylece güncelleme ZIP'i
bu dosyaların üstüne açıldığında exe yeni sürümü kullanır. İlerleme her zamanki gibi veri/ klasöründe kalır.
"""
import os
import runpy
import sys

# main.py ve içerik modüllerinin kullandığı standart kütüphane modülleri: PyInstaller bunları exe'ye koysun diye
# burada açıkça içe aktarılır (main.py diskteki dosyadan çalıştırıldığı için derleyici onları kendisi göremez).
import hashlib, importlib, json, pkgutil, subprocess, threading, time, webbrowser  # noqa: E401,F401
import http.server, socketserver, urllib.parse, urllib.request, mimetypes, email.utils, html  # noqa: E401,F401


def kok_klasor():
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    kok = kok_klasor()
    ana = os.path.join(kok, "main.py")
    if not os.path.exists(ana):
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, "Strategum.exe, Strategum klasörünün içinde (main.py ile aynı yerde) olmalı.", "Strategum", 0x30)
        return
    os.chdir(kok)
    sys.path.insert(0, kok)
    sys.argv = [ana] + sys.argv[1:]
    runpy.run_path(ana, run_name="__main__")


if __name__ == "__main__":
    main()
