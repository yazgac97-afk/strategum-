"""Derlenmiş (ikili) AndroidManifest.xml içinde versionCode / versionName'i yerinde değiştirir ve okur.
Kullanım: python3 axml.py <giris> <cikis> <versionCode> <versionName>   |   python3 axml.py --oku <dosya>"""
import struct, sys

def oku_pool(b, off):
    typ, hsz, size, n, sn, flags, s_start, st_start = struct.unpack_from("<HHIIIIII", b, off)
    utf8 = bool(flags & 0x100)
    offs = struct.unpack_from(f"<{n}I", b, off + hsz)
    dizgi = []
    for o in offs:
        p = off + s_start + o
        if utf8:
            l1 = b[p]; p += 2 if l1 & 0x80 else 1
            l2 = b[p]; ln = ((l2 & 0x7f) << 8 | b[p + 1]) if l2 & 0x80 else l2; p += 2 if l2 & 0x80 else 1
            dizgi.append((b[p:p + ln].decode("utf-8"), p, ln, "u8"))
        else:
            ln = struct.unpack_from("<H", b, p)[0]; p += 2
            dizgi.append((b[p:p + ln * 2].decode("utf-16le"), p, ln, "u16"))
    return dizgi, size

def coz(b):
    assert struct.unpack_from("<H", b, 0)[0] == 0x0003
    off = struct.unpack_from("<H", b, 2)[0]
    dizgi, resmap, oznitelikler = None, [], []
    while off < len(b):
        typ, hsz, size = struct.unpack_from("<HHI", b, off)
        if typ == 0x0001: dizgi, _ = oku_pool(b, off)
        elif typ == 0x0180: resmap = list(struct.unpack_from(f"<{(size - hsz) // 4}I", b, off + hsz))
        elif typ == 0x0102:
            ext = off + hsz
            ns, name, a_start, a_size, a_count = struct.unpack_from("<IIHHH", b, ext)
            for i in range(a_count):
                ao = ext + a_start + i * a_size
                ans, aname, raw, vsize, _, dtype, data = struct.unpack_from("<IIIHBBI", b, ao)
                oznitelikler.append({"ad": dizgi[aname][0], "res": resmap[aname] if aname < len(resmap) else None, "raw": raw, "tip": dtype, "veri": data, "off": ao, "eleman": dizgi[name][0]})
        off += size
    return dizgi, oznitelikler

if __name__ == "__main__":
    if sys.argv[1] == "--oku":
        b = open(sys.argv[2], "rb").read(); d, oz = coz(b)
        for a in oz:
            if a["eleman"] in ("manifest", "uses-sdk", "application"):
                v = d[a["raw"]][0] if a["raw"] != 0xFFFFFFFF else a["veri"]
                print(a["eleman"], a["ad"], hex(a["res"] or 0), v)
        sys.exit()
    giris, cikis, vc, vn = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    b = bytearray(open(giris, "rb").read()); d, oz = coz(b)
    for a in oz:
        if a["res"] == 0x0101021B:  # versionCode
            struct.pack_into("<I", b, a["off"] + 16, vc)
        if a["res"] == 0x0101021C:  # versionName
            s, p, ln, kod = d[a["raw"]]
            assert len(vn) == ln, f"versionName aynı uzunlukta olmalı ({s!r} → {vn!r})"
            b[p:p + (ln if kod == "u8" else ln * 2)] = vn.encode("utf-8" if kod == "u8" else "utf-16le")
    open(cikis, "wb").write(b)
    print("tamam")
