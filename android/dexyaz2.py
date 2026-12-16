"""DEX (Dalvik) üretici, 2. sürüm: WebView Activity + dosya seçici (fotoğraf ekleme).

Kullanım: python3 dexyaz2.py <paket.adi> <cikti/classes.dex>

Sınıflar:
  <paket>.MainActivity extends android.app.Activity
    - onCreate: WebView (JS, DOM storage, dosya erişimi), WebChromeClient olarak Kromcu, index.html
    - onBackPressed: WebView geçmişinde geri, yoksa çıkış
    - onActivityResult: dosya seçicinin sonucunu WebView'a geri verir (iptalde null)
  <paket>.Kromcu extends android.webkit.WebChromeClient
    - onShowFileChooser: <input type=file> için sistemin dosya/galeri seçicisini açar

dexyaz.py ile aynı kurallar: tüm tablolar dex 035 biçiminde sıralanır, sağlama toplamları yazılır.
"""
import hashlib
import struct
import sys
import zlib

paket = sys.argv[1]
cikti = sys.argv[2]
P = "L" + paket.replace(".", "/") + "/"
MA = P + "MainActivity;"
KR = P + "Kromcu;"
ACT, CTX, BND, VIEW = "Landroid/app/Activity;", "Landroid/content/Context;", "Landroid/os/Bundle;", "Landroid/view/View;"
WS, WV, STR, OBJ = "Landroid/webkit/WebSettings;", "Landroid/webkit/WebView;", "Ljava/lang/String;", "Ljava/lang/Object;"
WCC, FCP, VCB = "Landroid/webkit/WebChromeClient;", "Landroid/webkit/WebChromeClient$FileChooserParams;", "Landroid/webkit/ValueCallback;"
INT, URIA = "Landroid/content/Intent;", "[Landroid/net/Uri;"
URL = "file:///android_asset/www/index.html"
ISTEK = 7  # startActivityForResult istek kodu

P_V = ("V", ())
P_Z = ("Z", ())
P_WS = (WS, ())
P_INT = (INT, ())
P_V_CTX = ("V", (CTX,))
P_V_BND = ("V", (BND,))
P_V_VIEW = ("V", (VIEW,))
P_V_STR = ("V", (STR,))
P_V_Z = ("V", ("Z",))
P_V_I = ("V", ("I",))
P_V_OBJ = ("V", (OBJ,))
P_V_WCC = ("V", (WCC,))
P_V_MA = ("V", (MA,))
P_V_INT_I = ("V", (INT, "I"))
P_V_IIINT = ("V", ("I", "I", INT))
P_URIA_IINT = (URIA, ("I", INT))
P_Z_SHOW = ("Z", (WV, VCB, FCP))

METOTLAR = [
    (ACT, "<init>", P_V), (ACT, "onBackPressed", P_V), (ACT, "onCreate", P_V_BND), (ACT, "setContentView", P_V_VIEW),
    (ACT, "startActivityForResult", P_V_INT_I),
    (WS, "setAllowFileAccess", P_V_Z), (WS, "setAllowFileAccessFromFileURLs", P_V_Z),
    (WS, "setDomStorageEnabled", P_V_Z), (WS, "setJavaScriptEnabled", P_V_Z), (WS, "setTextZoom", P_V_I),
    (WV, "<init>", P_V_CTX), (WV, "canGoBack", P_Z), (WV, "getSettings", P_WS), (WV, "goBack", P_V),
    (WV, "loadUrl", P_V_STR), (WV, "setWebChromeClient", P_V_WCC),
    (WCC, "<init>", P_V),
    (FCP, "createIntent", P_INT), (FCP, "parseResult", P_URIA_IINT),
    (VCB, "onReceiveValue", P_V_OBJ),
    (MA, "<init>", P_V), (MA, "onBackPressed", P_V), (MA, "onCreate", P_V_BND), (MA, "onActivityResult", P_V_IIINT),
    (KR, "<init>", P_V_MA), (KR, "onShowFileChooser", P_Z_SHOW),
]
ALANLAR = [(MA, "w", WV), (MA, "cb", VCB), (KR, "a", MA)]


def shorty(t):
    return "L" if t[0] in "L[" else t


protolar = sorted({m[2] for m in METOTLAR})
tipler = {m[0] for m in METOTLAR} | {f[0] for f in ALANLAR} | {f[2] for f in ALANLAR}
for r, ps in protolar:
    tipler.add(r)
    tipler.update(ps)
tipler |= {ACT, WCC}
dizgiler = set(tipler) | {m[1] for m in METOTLAR} | {f[1] for f in ALANLAR} | {URL}
for r, ps in protolar:
    dizgiler.add(shorty(r) + "".join(shorty(p) for p in ps))

assert all(ord(c) < 128 for s in dizgiler for c in s)
S = sorted(dizgiler, key=lambda s: [ord(c) for c in s])
si = {s: i for i, s in enumerate(S)}
T = sorted(tipler, key=lambda t: si[t])
ti = {t: i for i, t in enumerate(T)}
PR = sorted(protolar, key=lambda p: (ti[p[0]], [ti[x] for x in p[1]]))
pi = {p: i for i, p in enumerate(PR)}
F = sorted(ALANLAR, key=lambda f: (ti[f[0]], si[f[1]], ti[f[2]]))
fi = {f: i for i, f in enumerate(F)}
M = sorted(METOTLAR, key=lambda m: (ti[m[0]], si[m[1]], pi[m[2]]))
mi = {m: i for i, m in enumerate(M)}


def met(sinif, ad, proto):
    return mi[(sinif, ad, proto)]


# ---- bayt kodu ---------------------------------------------------------------
def invoke(op, regs, midx):
    a = len(regs)
    r = list(regs) + [0] * (5 - len(regs))
    c, d, e, f, g = r
    assert all(x < 16 for x in regs)
    return [(a << 12) | (g << 8) | op, midx, (f << 12) | (e << 8) | (d << 4) | c]


def i22c(op, a, b, idx):  # iget/iput: vA, vB, alan
    return [(b << 12) | (a << 8) | op, idx]


def i21(op, aa, idx):
    return [(aa << 8) | op, idx & 0xFFFF]


def const4(a, n):
    return [((n & 0xF) << 12) | (a << 8) | 0x12]


def mro(a):  # move-result-object
    return [(a << 8) | 0x0C]


def if_eqz(a, ofs):
    return [(a << 8) | 0x38, ofs & 0xFFFF]


RET = [0x000E]
F_W, F_CB, F_A = fi[(MA, "w", WV)], fi[(MA, "cb", VCB)], fi[(KR, "a", MA)]

# MainActivity.<init>: regs 1 (p0=v0)
kod_ma_init = invoke(0x70, [0], met(ACT, "<init>", P_V)) + RET

# MainActivity.onCreate: regs 5, ins 2 -> p0=v3, p1=v4
kod_oncreate = (
    invoke(0x6F, [3, 4], met(ACT, "onCreate", P_V_BND))
    + i21(0x22, 0, ti[WV])                                   # new-instance v0, WebView
    + invoke(0x70, [0, 3], met(WV, "<init>", P_V_CTX))       # WebView(this)
    + i22c(0x5B, 0, 3, F_W)                                   # this.w = v0
    + invoke(0x6E, [0], met(WV, "getSettings", P_WS))
    + mro(1)
    + const4(2, 1)
    + invoke(0x6E, [1, 2], met(WS, "setJavaScriptEnabled", P_V_Z))
    + invoke(0x6E, [1, 2], met(WS, "setDomStorageEnabled", P_V_Z))
    + invoke(0x6E, [1, 2], met(WS, "setAllowFileAccess", P_V_Z))
    + invoke(0x6E, [1, 2], met(WS, "setAllowFileAccessFromFileURLs", P_V_Z))
    + i21(0x13, 2, 100)                                       # const/16 v2, 100
    + invoke(0x6E, [1, 2], met(WS, "setTextZoom", P_V_I))
    + i21(0x22, 1, ti[KR])                                   # new-instance v1, Kromcu
    + invoke(0x70, [1, 3], met(KR, "<init>", P_V_MA))        # Kromcu(this)
    + invoke(0x6E, [0, 1], met(WV, "setWebChromeClient", P_V_WCC))
    + invoke(0x6E, [3, 0], met(ACT, "setContentView", P_V_VIEW))
    + i21(0x1A, 1, si[URL])                                   # const-string v1, URL
    + invoke(0x6E, [0, 1], met(WV, "loadUrl", P_V_STR))
    + RET
)

# MainActivity.onBackPressed: regs 2, ins 1 -> p0=v1
k = []
k += i22c(0x54, 0, 1, F_W)                                    # 0
k += invoke(0x6E, [0], met(WV, "canGoBack", P_Z))             # 2
k += [(0 << 8) | 0x0A]                                        # 5: move-result v0
k += if_eqz(0, 8)                                             # 6 -> 14
k += i22c(0x54, 0, 1, F_W)                                    # 8
k += invoke(0x6E, [0], met(WV, "goBack", P_V))                # 10
k += RET                                                      # 13
k += invoke(0x6F, [1], met(ACT, "onBackPressed", P_V))        # 14
k += RET                                                      # 17
kod_back = k

# MainActivity.onActivityResult(int istek, int sonuc, Intent veri): regs 6, ins 4 -> p0=v2, p1=v3, p2=v4, p3=v5
k = []
k += i22c(0x54, 0, 2, F_CB)                                   # 0: v0 = this.cb
k += if_eqz(0, 0)                                             # 2: (sonra doldurulur) -> son
k += invoke(0x71, [4, 5], met(FCP, "parseResult", P_URIA_IINT))  # 4
k += mro(1)                                                   # 7
k += invoke(0x72, [0, 1], met(VCB, "onReceiveValue", P_V_OBJ))   # 8
k += const4(0, 0)                                             # 11
k += i22c(0x5B, 0, 2, F_CB)                                   # 12: this.cb = null
son = len(k)                                                  # 14
k += RET
k[3] = son - 2                                                # if-eqz göreli atlama
kod_result = k

# Kromcu.<init>(MainActivity): regs 2, ins 2 -> p0=v0, p1=v1
kod_kr_init = invoke(0x70, [0], met(WCC, "<init>", P_V)) + i22c(0x5B, 1, 0, F_A) + RET

# Kromcu.onShowFileChooser(WebView, ValueCallback, FileChooserParams): regs 7, ins 4 -> p0=v3, p1=v4, p2=v5, p3=v6
k = []
k += i22c(0x54, 0, 3, F_A)                                    # 0: v0 = this.a (MainActivity)
k += i22c(0x54, 1, 0, F_CB)                                   # 2: v1 = a.cb (önceki bekleyen istek)
k += if_eqz(1, 0)                                             # 4: -> atla
k += const4(2, 0)                                             # 6
k += invoke(0x72, [1, 2], met(VCB, "onReceiveValue", P_V_OBJ))   # 7: önceki isteği iptal et
atla = len(k)                                                 # 10
k[5] = atla - 4
k += i22c(0x5B, 5, 0, F_CB)                                   # a.cb = p2
k += invoke(0x6E, [6], met(FCP, "createIntent", P_INT))       # p3.createIntent()
k += mro(1)
k += i21(0x13, 2, ISTEK)                                      # const/16 v2, 7
k += invoke(0x6E, [0, 1, 2], met(ACT, "startActivityForResult", P_V_INT_I))
k += const4(0, 1)
k += [(0 << 8) | 0x0F]                                        # return v0 (true)
kod_show = k

KODLAR = {  # metot -> (registers, ins, outs, insns)
    (MA, "<init>", P_V): (1, 1, 1, kod_ma_init),
    (MA, "onCreate", P_V_BND): (5, 2, 2, kod_oncreate),
    (MA, "onBackPressed", P_V): (2, 1, 1, kod_back),
    (MA, "onActivityResult", P_V_IIINT): (6, 4, 2, kod_result),
    (KR, "<init>", P_V_MA): (2, 2, 1, kod_kr_init),
    (KR, "onShowFileChooser", P_Z_SHOW): (7, 4, 3, kod_show),
}
ERISIM = {"<init>": 0x10001, "onCreate": 0x4, "onBackPressed": 0x1, "onActivityResult": 0x4, "onShowFileChooser": 0x1}
SINIFLAR = [  # (sınıf, üst sınıf, alanlar: [(alan, erişim)])
    (MA, ACT, [((MA, "w", WV), 0x2), ((MA, "cb", VCB), 0x1)]),
    (KR, WCC, [((KR, "a", MA), 0x2)]),
]
SINIFLAR.sort(key=lambda c: ti[c[0]])


# ---- yazım yardımcıları --------------------------------------------------------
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
n_s, n_t, n_p, n_f, n_m, n_c = len(S), len(T), len(PR), len(F), len(M), len(SINIFLAR)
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
    assert reg >= ins
    kod_ofs[m] = dofs()
    data += struct.pack("<HHHHII", reg, ins, outs, 0, 0, len(insns))
    for u in insns:
        data += struct.pack("<H", u & 0xFFFF)
kod_say, kod_bas = len(kod_ofs), min(kod_ofs.values())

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
cd_bas = dofs()
cd_ofs = {}
for sinif, _ust, alanlar in SINIFLAR:
    cd_ofs[sinif] = dofs()
    dogrudan = [m for m in M if m[0] == sinif and m[1] == "<init>"]
    sanal = [m for m in M if m[0] == sinif and m[1] != "<init>"]
    alan_sira = sorted(alanlar, key=lambda a: fi[a[0]])
    cd = bytearray(uleb(0) + uleb(len(alan_sira)) + uleb(len(dogrudan)) + uleb(len(sanal)))
    onceki = 0
    for a, eris in alan_sira:
        cd += uleb(fi[a] - onceki) + uleb(eris)
        onceki = fi[a]
    for grup in (dogrudan, sanal):
        onceki = 0
        for m in grup:
            cd += uleb(mi[m] - onceki) + uleb(ERISIM[m[1]]) + uleb(kod_ofs[m])
            onceki = mi[m]
    data += cd

# map_list
hizala(data)
map_ofs = dofs()
girdiler = [
    (0x0000, 1, 0), (0x0001, n_s, off_s), (0x0002, n_t, off_t), (0x0003, n_p, off_p), (0x0004, n_f, off_f),
    (0x0005, n_m, off_m), (0x0006, n_c, off_c), (0x2001, kod_say, kod_bas), (0x1001, tl_say, tl_bas),
    (0x2002, n_s, sd_bas), (0x2000, n_c, cd_bas), (0x1000, 1, map_ofs),
]
girdiler.sort(key=lambda g: g[2])
data += struct.pack("<I", len(girdiler))
for tip, say, ofs in girdiler:
    data += struct.pack("<HHII", tip, 0, say, ofs)

# ---- tablolar ------------------------------------------------------------------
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
for sinif, ust, _ in SINIFLAR:
    tab += struct.pack("<IIIIIIII", ti[sinif], 0x1, ti[ust], 0, 0xFFFFFFFF, 0, cd_ofs[sinif], 0)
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
print("dex yazıldı:", cikti, len(tum), "bayt;", n_s, "dizgi,", n_t, "tip,", n_m, "metot,", n_c, "sınıf")
