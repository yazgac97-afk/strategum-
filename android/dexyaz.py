"""Küçük bir DEX (Dalvik) dosyası üretir: tek sınıf, WebView açan bir Activity.

Kullanım: python3 dexyaz.py <paket.adi> <cikti/classes.dex>
Sınıf:  <paket>.MainActivity extends android.app.Activity
  - onCreate: WebView oluşturur (JS, DOM storage, dosya erişimi açık), file:///android_asset/www/index.html yükler
  - onBackPressed: WebView geçmişinde geri gider, yoksa uygulamadan çıkar
"""
import hashlib
import struct
import sys
import zlib

paket = sys.argv[1]
cikti = sys.argv[2]
SINIF = "L" + paket.replace(".", "/") + "/MainActivity;"
ACT, CTX, BND, VIEW = "Landroid/app/Activity;", "Landroid/content/Context;", "Landroid/os/Bundle;", "Landroid/view/View;"
WS, WV, STR = "Landroid/webkit/WebSettings;", "Landroid/webkit/WebView;", "Ljava/lang/String;"
URL = "file:///android_asset/www/index.html"

# ---- tanımlar -------------------------------------------------------------
# protolar: (dönüş, (parametreler...))
P_V = ("V", ())
P_Z = ("Z", ())
P_WS = (WS, ())
P_V_CTX = ("V", (CTX,))
P_V_BND = ("V", (BND,))
P_V_VIEW = ("V", (VIEW,))
P_V_STR = ("V", (STR,))
P_V_Z = ("V", ("Z",))
METOTLAR = [
    (ACT, "<init>", P_V), (ACT, "onBackPressed", P_V), (ACT, "onCreate", P_V_BND), (ACT, "setContentView", P_V_VIEW),
    (WS, "setAllowFileAccess", P_V_Z), (WS, "setAllowFileAccessFromFileURLs", P_V_Z),
    (WS, "setDomStorageEnabled", P_V_Z), (WS, "setJavaScriptEnabled", P_V_Z),
    (WS, "setTextZoom", ("V", ("I",))),
    (WV, "<init>", P_V_CTX), (WV, "canGoBack", P_Z), (WV, "getSettings", P_WS), (WV, "goBack", P_V),
    (WV, "loadUrl", P_V_STR),
    (SINIF, "<init>", P_V), (SINIF, "onBackPressed", P_V), (SINIF, "onCreate", P_V_BND),
]
ALANLAR = [(SINIF, "w", WV)]


def shorty(t):
    return "L" if t[0] in "L[" else t


protolar = sorted({m[2] for m in METOTLAR})
tipler = set([ACT, CTX, BND, VIEW, WS, WV, STR, SINIF, "V", "Z", "I"])
dizgiler = set(tipler) | {m[1] for m in METOTLAR} | {f[1] for f in ALANLAR} | {URL}
for r, ps in protolar:
    dizgiler.add(shorty(r) + "".join(shorty(p) for p in ps))


def u16anahtar(s):  # dizgiler UTF-16 kod birimi sırasına göre sıralanır (hepsi ASCII)
    return [ord(c) for c in s]


S = sorted(dizgiler, key=u16anahtar)
si = {s: i for i, s in enumerate(S)}
T = sorted(tipler, key=lambda t: si[t])
ti = {t: i for i, t in enumerate(T)}


def proto_anahtar(p):
    return (ti[p[0]], [ti[x] for x in p[1]])


PR = sorted(protolar, key=proto_anahtar)
pi = {p: i for i, p in enumerate(PR)}
F = sorted(ALANLAR, key=lambda f: (ti[f[0]], si[f[1]], ti[f[2]]))
fi = {f: i for i, f in enumerate(F)}
M = sorted(METOTLAR, key=lambda m: (ti[m[0]], si[m[1]], pi[m[2]]))
mi = {m: i for i, m in enumerate(M)}


def met(sinif, ad, proto):
    return mi[(sinif, ad, proto)]


# ---- bayt kodu --------------------------------------------------------------
def invoke(op, regs, midx):
    a = len(regs)
    r = list(regs) + [0] * (5 - len(regs))
    c, d, e, f, g = r
    return [(a << 12) | (g << 8) | op, midx, (f << 12) | (e << 8) | (d << 4) | c]


def i22c(op, a, b, idx):
    return [(b << 12) | (a << 8) | op, idx]


def i21(op, aa, idx):
    return [(aa << 8) | op, idx & 0xFFFF]


RET = [0x000E]
FW = fi[(SINIF, "w", WV)]

# <init>: registers 1 (p0=v0)
kod_init = invoke(0x70, [0], met(ACT, "<init>", P_V)) + RET

# onCreate: registers 5, ins 2 -> p0=v3, p1=v4
kod_oncreate = (
    invoke(0x6F, [3, 4], met(ACT, "onCreate", P_V_BND))
    + i21(0x22, 0, ti[WV])                                   # new-instance v0, WebView
    + invoke(0x70, [0, 3], met(WV, "<init>", P_V_CTX))       # WebView(this)
    + i22c(0x5B, 0, 3, FW)                                    # iput-object v0, p0, w
    + invoke(0x6E, [0], met(WV, "getSettings", P_WS))
    + [(1 << 8) | 0x0C]                                       # move-result-object v1
    + [(1 << 12) | (2 << 8) | 0x12]                           # const/4 v2, 1
    + invoke(0x6E, [1, 2], met(WS, "setJavaScriptEnabled", P_V_Z))
    + invoke(0x6E, [1, 2], met(WS, "setDomStorageEnabled", P_V_Z))
    + invoke(0x6E, [1, 2], met(WS, "setAllowFileAccess", P_V_Z))
    + invoke(0x6E, [1, 2], met(WS, "setAllowFileAccessFromFileURLs", P_V_Z))
    + i21(0x13, 2, 100)                                       # const/16 v2, 100 (yazı ölçeği sabit %100)
    + invoke(0x6E, [1, 2], met(WS, "setTextZoom", ("V", ("I",))))
    + invoke(0x6E, [3, 0], met(ACT, "setContentView", P_V_VIEW))
    + i21(0x1A, 1, si[URL])                                   # const-string v1, URL
    + invoke(0x6E, [0, 1], met(WV, "loadUrl", P_V_STR))
    + RET
)

# onBackPressed: registers 2, ins 1 -> p0=v1
k = []
k += i22c(0x54, 0, 1, FW)                                     # 0: iget-object v0, p0, w
k += invoke(0x6E, [0], met(WV, "canGoBack", P_Z))             # 2
k += [(0 << 8) | 0x0A]                                        # 5: move-result v0
k += [0x0038, 8]                                              # 6: if-eqz v0, +8 -> 14
k += i22c(0x54, 0, 1, FW)                                     # 8
k += invoke(0x6E, [0], met(WV, "goBack", P_V))                # 10
k += RET                                                      # 13
k += invoke(0x6F, [1], met(ACT, "onBackPressed", P_V))        # 14
k += RET                                                      # 17
kod_back = k

KODLAR = {  # metot -> (registers, ins, outs, insns)
    (SINIF, "<init>", P_V): (1, 1, 1, kod_init),
    (SINIF, "onCreate", P_V_BND): (5, 2, 2, kod_oncreate),
    (SINIF, "onBackPressed", P_V): (2, 1, 1, kod_back),
}


# ---- yazım yardımcıları -----------------------------------------------------
def uleb(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def hizala(buf, n=4):
    while len(buf) % n:
        buf.append(0)


HEADER = 0x70
n_s, n_t, n_p, n_f, n_m, n_c = len(S), len(T), len(PR), len(F), len(M), 1
off_s = HEADER
off_t = off_s + 4 * n_s
off_p = off_t + 4 * n_t
off_f = off_p + 12 * n_p
off_m = off_f + 8 * n_f
off_c = off_m + 8 * n_m
data_off = off_c + 32 * n_c

data = bytearray()


def dofs():
    return data_off + len(data)


# code_item'lar
kod_ofs = {}
for m in [x for x in M if x in KODLAR]:
    hizala(data)
    reg, ins, outs, insns = KODLAR[m]
    kod_ofs[m] = dofs()
    data += struct.pack("<HHHHII", reg, ins, outs, 0, 0, len(insns))
    for u in insns:
        data += struct.pack("<H", u)
kod_say = len(kod_ofs)
kod_bas = min(kod_ofs.values())

# type_list'ler
hizala(data)
tl_bas = dofs()
tl_ofs = {}
for p in PR:
    if p[1] and p[1] not in tl_ofs:
        hizala(data)
        tl_ofs[p[1]] = dofs()
        data += struct.pack("<I", len(p[1]))
        for t in p[1]:
            data += struct.pack("<H", ti[t])
tl_say = len(tl_ofs)

# string_data
sd_bas = dofs()
sd_ofs = []
for s in S:
    sd_ofs.append(dofs())
    data += uleb(len(s)) + s.encode("ascii") + b"\x00"

# class_data
cd_ofs = dofs()
dogrudan = [m for m in M if m[0] == SINIF and m[1] == "<init>"]
sanal = [m for m in M if m[0] == SINIF and m[1] != "<init>"]
erisim = {"<init>": 0x10001, "onCreate": 0x4, "onBackPressed": 0x1}
cd = bytearray()
cd += uleb(0) + uleb(1) + uleb(len(dogrudan)) + uleb(len(sanal))
cd += uleb(fi[(SINIF, "w", WV)]) + uleb(0x2)
for grup in (dogrudan, sanal):
    onceki = 0
    for m in grup:
        cd += uleb(mi[m] - onceki) + uleb(erisim[m[1]]) + uleb(kod_ofs[m])
        onceki = mi[m]
data += cd

# map_list
hizala(data)
map_ofs = dofs()
girdiler = [
    (0x0000, 1, 0), (0x0001, n_s, off_s), (0x0002, n_t, off_t), (0x0003, n_p, off_p), (0x0004, n_f, off_f),
    (0x0005, n_m, off_m), (0x0006, n_c, off_c), (0x2001, kod_say, kod_bas), (0x1001, tl_say, tl_bas),
    (0x2002, n_s, sd_bas), (0x2000, 1, cd_ofs), (0x1000, 1, map_ofs),
]
girdiler.sort(key=lambda g: g[2])
data += struct.pack("<I", len(girdiler))
for tip, say, ofs in girdiler:
    data += struct.pack("<HHII", tip, 0, say, ofs)

# ---- tablolar --------------------------------------------------------------
tab = bytearray()
for o in sd_ofs:
    tab += struct.pack("<I", o)
for t in T:
    tab += struct.pack("<I", si[t])
for r, ps in PR:
    sh = shorty(r) + "".join(shorty(p) for p in ps)
    tab += struct.pack("<III", si[sh], ti[r], tl_ofs.get(ps, 0) if ps else 0)
for c, ad, tip in F:
    tab += struct.pack("<HHI", ti[c], ti[tip], si[ad])
for c, ad, p in M:
    tab += struct.pack("<HHI", ti[c], pi[p], si[ad])
tab += struct.pack("<IIIIIIII", ti[SINIF], 0x1, ti[ACT], 0, 0xFFFFFFFF, 0, cd_ofs, 0)
assert HEADER + len(tab) == data_off

dosya_boyu = data_off + len(data)
govde = bytes(tab) + bytes(data)
bas = bytearray(b"dex\n035\x00") + bytes(4) + bytes(20)
bas += struct.pack("<IIIIII", dosya_boyu, HEADER, 0x12345678, 0, 0, map_ofs)
bas += struct.pack("<II", n_s, off_s) + struct.pack("<II", n_t, off_t) + struct.pack("<II", n_p, off_p)
bas += struct.pack("<II", n_f, off_f) + struct.pack("<II", n_m, off_m) + struct.pack("<II", n_c, off_c)
bas += struct.pack("<II", len(data), data_off)
assert len(bas) == HEADER
tum = bytearray(bas) + govde
tum[12:32] = hashlib.sha1(bytes(tum[32:])).digest()
tum[8:12] = struct.pack("<I", zlib.adler32(bytes(tum[12:])) & 0xFFFFFFFF)
open(cikti, "wb").write(tum)
print("dex yazıldı:", cikti, len(tum), "bayt;", n_s, "dizgi,", n_t, "tip,", n_m, "metot")
