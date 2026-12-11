"""Strategum marka varlıkları: işaret (S monogram), kelime markası, yatay/dikey logolar, tek renk, açık/koyu."""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

BRONZ, OBS, FILDISI, MAVI = "#C7AC82", "#0B0D10", "#F2F1EE", "#7198F5"
os.makedirs("svg", exist_ok=True)

# --- İşaret: iki yaydan oluşan geometrik S + gözlem noktası + ince çerçeve (eşkenar dörtgen) ---
def isaret(renk=BRONZ, nokta=None, cerceve=True, kalinlik=44):
    nokta = nokta or renk
    g = []
    if cerceve:
        g.append(f'<path d="M256 40 L472 256 L256 472 L40 256 Z" fill="none" stroke="{renk}" stroke-width="10" stroke-linejoin="miter" opacity=".55"/>')
    # S: üst yay (sağ üstten başlayıp sola dönerek merkeze), alt yay (merkezden sağa dönerek sol alta)
    g.append(f'<path d="M313 146 A70 70 0 1 0 256 256 A70 70 0 1 1 199 366" fill="none" stroke="{renk}" stroke-width="{kalinlik}" stroke-linecap="butt"/>')
    # gözlem noktası: S'nin sağ üst ucunun karşısında küçük daire
    g.append(f'<circle cx="384" cy="256" r="16" fill="{nokta}"/>')
    return "\n".join(g)

def svg(icerik, w=512, h=512, bg=None, rx=0):
    arka = f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{arka}{icerik}</svg>\n'

# --- yazı -> yol ---
f = TTFont("../web/fonts/Manrope.ttf")
f700 = instantiateVariableFont(TTFont("../web/fonts/Manrope.ttf"), {"wght": 700})
f500 = instantiateVariableFont(TTFont("../web/fonts/Manrope.ttf"), {"wght": 500})
def yazi(font, metin, boy, harf_araligi=0.0):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm; s = boy / upm
    x = 0; yollar = []
    for ch in metin:
        gn = cmap.get(ord(ch))
        if gn is None: x += boy * 0.3; continue
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (s, 0, 0, -s, x, 0))
        gs[gn].draw(tp)
        d = pen.getCommands()
        if d: yollar.append(d)
        x += gs[gn].width * s + harf_araligi * boy
    return " ".join(yollar), x - harf_araligi * boy

def kelime(renk, alt_renk, boy=120):
    d1, w1 = yazi(f700, "STRATEGUM", boy, 0.18)
    d2, w2 = yazi(f500, "HUMAN INTELLIGENCE ACADEMY", boy * 0.24, 0.32)
    return d1, w1, d2, w2

def yatay(renk=FILDISI, isaret_renk=BRONZ, alt=None, bg=None, ad="yatay"):
    alt = alt or "#A9B1BE"
    d1, w1, d2, w2 = kelime(renk, alt)
    H = 200; boy = 120
    sc = H / 512
    w = int(H + 40 + max(w1, w2) + 20)
    ic = f'<g transform="scale({sc})">{isaret(isaret_renk)}</g>'
    ic += f'<path d="{d1}" fill="{renk}" transform="translate({H+40},{H/2+boy*0.36-14})"/>'
    ic += f'<path d="{d2}" fill="{alt}" transform="translate({H+44},{H/2+boy*0.36+40})"/>'
    open(f"svg/strategum-{ad}.svg", "w").write(svg(ic, w, H, bg))

def dikey(renk=FILDISI, isaret_renk=BRONZ, alt="#A9B1BE", bg=None, ad="dikey"):
    d1, w1, d2, w2 = kelime(renk, alt, 96)
    W = int(max(w1, w2) + 60); I = 300
    ic = f'<g transform="translate({(W-I)/2},20) scale({I/512})">{isaret(isaret_renk)}</g>'
    ic += f'<path d="{d1}" fill="{renk}" transform="translate({(W-w1)/2},{I+120})"/>'
    ic += f'<path d="{d2}" fill="{alt}" transform="translate({(W-w2)/2},{I+170})"/>'
    open(f"svg/strategum-{ad}.svg", "w").write(svg(ic, W, I + 200, bg))

# işaret varyantları
open("svg/strategum-isaret.svg", "w").write(svg(isaret()))                                   # şeffaf, bronz
open("svg/strategum-isaret-tekrenk.svg", "w").write(svg(isaret("#000000")))                   # tek renk (siyah)
open("svg/strategum-isaret-beyaz.svg", "w").write(svg(isaret("#FFFFFF")))
open("svg/strategum-ikon-koyu.svg", "w").write(svg(isaret(BRONZ, MAVI), bg=OBS, rx=112))       # uygulama ikonu (koyu)
open("svg/strategum-ikon-acik.svg", "w").write(svg(isaret("#2A2116", "#3E62C9"), bg=FILDISI, rx=112))
# Android uyarlanabilir ikon ön planı: 108dp tuvalin ortadaki 66dp'si güvenli alan -> işareti %58 ölçekle
on = f'<g transform="translate(256,256) scale(.70) translate(-256,-256)">{isaret(BRONZ, MAVI, cerceve=True)}</g>'
open("svg/android-on-plan.svg", "w").write(svg(on))
mono = f'<g transform="translate(256,256) scale(.70) translate(-256,-256)">{isaret("#FFFFFF", "#FFFFFF", cerceve=True)}</g>'
open("svg/android-tekrenk.svg", "w").write(svg(mono))
# logolar
yatay(); yatay(renk="#16130F", isaret_renk="#8A6D3B", alt="#5A5F68", ad="yatay-acik")
yatay(renk="#000000", isaret_renk="#000000", alt="#000000", ad="yatay-tekrenk")
dikey(); dikey(renk="#16130F", isaret_renk="#8A6D3B", alt="#5A5F68", ad="dikey-acik")
d1, w1, _, _ = kelime(FILDISI, FILDISI, 120)
open("svg/strategum-kelime.svg", "w").write(svg(f'<path d="{d1}" fill="{FILDISI}" transform="translate(10,110)"/>', int(w1 + 20), 140))
print(sorted(os.listdir("svg")))
