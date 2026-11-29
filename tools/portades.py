"""Fa un Word amb vuit propostes de portada, una per pàgina i numerades.

Les dades (títol, autora, tutora...) surten de treball/preliminars.md. El
fons de cada portada és una imatge que es dibuixa aquí mateix; el text va a
sobre i es pot retocar al Word.

Ús:  python tools/portades.py          les vuit, a treball/entrega/
     python tools/portades.py 3        només la proposta 3, sense l'etiqueta
"""

import copy
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_ROW_HEIGHT_RULE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ARREL = Path(__file__).resolve().parent.parent
TREBALL = ARREL / "treball"
SORTIDA = TREBALL / "entrega"
FONS = SORTIDA / "portades-fons"
W, H = 1240, 1754  # A4 a 150 punts per polzada

FOSC, PANELL, LILA, TURQUESA = "#0e1116", "#171d27", "#bb6ce4", "#2fd6b5"


def dades():
    text = (TREBALL / "preliminars.md").read_text(encoding="utf-8")
    d = dict(re.findall(r"\*\*(.+?):\*\* (.+)", text))
    return {k: v.replace("*", "").strip() for k, v in d.items()}


def colors_expansions():
    """Els colors de les expansions, tal com els té la web."""
    text = (ARREL / "app" / "js" / "temes.js").read_text(encoding="utf-8")
    return re.findall(r'accent: "(#[0-9a-fA-F]{6})"', text)[1:]


def hexa(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def barreja(a, b, t):
    a, b = hexa(a), hexa(b)
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def lletra(nom, mida):
    return ImageFont.truetype(f"C:/Windows/Fonts/{nom}", mida)


# ---------- Els vuit fons ----------

def fons_1(cols):
    """Graella de cartes sobre fons fosc, com la web."""
    im = Image.new("RGB", (W, H), FOSC)
    d = ImageDraw.Draw(im)
    n, marge, sep = 6, 110, 26
    cw = (W - 2 * marge - (n - 1) * sep) // n
    ch = round(cw * 1.4)
    y0 = 1010
    tinc = {0, 1, 3, 4, 6, 8, 9, 13, 14, 16, 19, 21}
    k = 0
    for f in range(4):
        for c in range(n):
            x, y = marge + c * (cw + sep), y0 + f * (ch + sep)
            if y + ch > H - 40:
                continue
            if k % 24 in tinc:
                col = cols[k % len(cols)]
                d.rounded_rectangle([x, y, x + cw, y + ch], 14, fill=barreja(col, FOSC, 0.15))
                d.rounded_rectangle([x + 14, y + 14, x + cw - 14, y + ch * 0.52], 8,
                                    fill=barreja(col, "#ffffff", 0.35))
            else:
                d.rounded_rectangle([x, y, x + cw, y + ch], 14, fill=PANELL, outline="#2a3342", width=2)
            k += 1
    d.rectangle([marge, 150, marge + 90, 160], fill=LILA)
    return im


def fons_2(cols):
    """Blanc, amb una franja lila a l'esquerra."""
    im = Image.new("RGB", (W, H), "#ffffff")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 70, H], fill=LILA)
    d.rectangle([70, 0, 84, H], fill=TURQUESA)
    d.rectangle([248, 1010, 388, 1018], fill=FOSC)
    return im


def fons_3(cols):
    """La web de debò a dalt: la capçalera, les estadístiques i les primeres cartes."""
    # Es dibuixa a l'amplada de la captura (1920) perquè no perdi nitidesa en imprimir
    e = 1920 / W
    w, h = 1920, round(H * e)
    im = Image.new("RGB", (w, h), FOSC)
    cap = Image.open(TREBALL / "figures" / "fig-portada.jpg").convert("RGB")
    alt = round(1010 * e)
    im.paste(cap.crop((0, 0, w, alt)), (0, 0))
    vel = Image.new("L", (w, alt), 0)
    dv = ImageDraw.Draw(vel)
    for y in range(alt):
        t = max(0, (y - alt * 0.86) / (alt * 0.14))
        dv.line([(0, y), (w, y)], fill=round(255 * min(1, t) ** 1.2))
    im.paste(Image.new("RGB", (w, alt), FOSC), (0, 0), vel)
    d = ImageDraw.Draw(im)
    d.rectangle([round(118 * e), round(1040 * e), round(208 * e), round(1050 * e)], fill=LILA)
    return im


def fons_4(cols):
    """Degradat en diagonal, del lila al turquesa."""
    petit = Image.new("RGB", (124, 176))
    px = petit.load()
    for y in range(176):
        for x in range(124):
            t = (x / 124 * 0.45 + y / 176 * 0.55)
            px[x, y] = barreja("#7a3fc0", "#1c2a6b", t / 0.5) if t < 0.5 else barreja("#1c2a6b", "#1fae96", (t - 0.5) / 0.5)
    im = petit.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse([W - 520, -260, W + 260, 520], fill=(255, 255, 255, 22))
    d.ellipse([-300, H - 620, 480, H + 160], fill=(255, 255, 255, 16))
    return im


def fons_5(cols):
    """Una finestra amb la petició escrita en paraules normals."""
    im = Image.new("RGB", (W, H), FOSC)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 110, 190, W - 110, 720
    d.rounded_rectangle([x0, y0, x1, y1], 22, fill=PANELL, outline="#2a3342", width=2)
    d.rounded_rectangle([x0, y0, x1, y0 + 62], 22, fill="#1f2733")
    d.rectangle([x0, y0 + 40, x1, y0 + 62], fill="#1f2733")
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        d.ellipse([x0 + 30 + i * 34, y0 + 22, x0 + 50 + i * 34, y0 + 42], fill=c)
    mono, monob = lletra("consola.ttf", 31), lletra("consolab.ttf", 31)
    linies = [
        (TURQUESA, monob, "> Vull una web per apuntar les cartes"),
        (TURQUESA, monob, "  Pokémon que tinc i saber quant valen."),
        ("#8b98a9", mono, ""),
        ("#8b98a9", mono, "  Fent un pla..."),
        ("#8b98a9", mono, "  Escrivint el codi..."),
        ("#8b98a9", mono, "  Revisant-lo..."),
        ("#e6edf3", mono, ""),
        ("#e6edf3", mono, "  Línies de codi escrites a mà: 0"),
    ]
    y = y0 + 100
    for color, f, t in linies:
        d.text((x0 + 44, y), t, font=f, fill=color)
        y += 50
    d.rectangle([x0 + 44, y + 6, x0 + 62, y + 38], fill=LILA)
    return im


def fons_6(cols):
    """Les 22 expansions, cadascuna amb el seu color."""
    im = Image.new("RGB", (W, H), "#fbfaf8")
    d = ImageDraw.Draw(im)
    n = len(cols)
    marge, sep = 110, 10
    bw = (W - 2 * marge - (n - 1) * sep) / n
    for i, c in enumerate(cols):
        x = marge + i * (bw + sep)
        alt = 300 + 190 * abs(((i * 7) % 11) - 5) / 5
        d.rounded_rectangle([x, 760 - alt, x + bw, 760], 9, fill=c)
    d.rectangle([marge, 800, W - marge, 803], fill="#1b1f27")
    return im


def fons_7(cols):
    """Clàssic: fons crema i un marc doble."""
    im = Image.new("RGB", (W, H), "#f7f2e8")
    d = ImageDraw.Draw(im)
    d.rectangle([70, 70, W - 70, H - 70], outline="#2b2a33", width=4)
    d.rectangle([88, 88, W - 88, H - 88], outline="#2b2a33", width=1)
    cx = W // 2
    d.line([cx - 150, 905, cx - 22, 905], fill="#7a4fb0", width=3)
    d.line([cx + 22, 905, cx + 150, 905], fill="#7a4fb0", width=3)
    d.regular_polygon((cx, 905, 11), 4, rotation=45, fill="#7a4fb0")
    return im


def fons_8(cols):
    """Un full d'àlbum de nou butxaques, amb cartes que hi són i que falten."""
    im = Image.new("RGB", (W, H), "#eef1f6")
    d = ImageDraw.Draw(im)
    cw, ch, sep = 190, 266, 30
    tw, th = 3 * cw + 2 * sep, 3 * ch + 2 * sep
    x0, y0 = (W - tw) // 2, 150
    d.rounded_rectangle([x0 - 44, y0 - 44, x0 + tw + 44, y0 + th + 44], 26, fill="#ffffff",
                        outline="#d5dbe6", width=2)
    falten = {2, 4, 6}
    tria = [cols[i] for i in (8, 3, 12, 0, 16, 10, 4, 20, 14)]
    for i in range(9):
        x, y = x0 + (i % 3) * (cw + sep), y0 + (i // 3) * (ch + sep)
        if i in falten:
            d.rounded_rectangle([x, y, x + cw, y + ch], 14, fill="#f3f5f9", outline="#c3cbd9", width=3)
            d.text((x + cw / 2, y + ch / 2), "?", font=lletra("georgiab.ttf", 70), fill="#c3cbd9", anchor="mm")
        else:
            c = tria[i]
            d.rounded_rectangle([x, y, x + cw, y + ch], 14, fill=c)
            d.rounded_rectangle([x + 16, y + 16, x + cw - 16, y + ch * 0.55], 8, fill=barreja(c, "#ffffff", 0.55))
            for j in range(3):
                d.rounded_rectangle([x + 16, y + ch * 0.64 + j * 26, x + cw - 16 - j * 30, y + ch * 0.64 + j * 26 + 10],
                                    5, fill=barreja(c, "#000000", 0.25))
    return im


# ---------- El text de cada portada ----------
# Cada portada és una taula de quatre files d'alçada fixa: l'etiqueta,
# un espai, el títol i les dades. (alçades en cm; sumen 26)

BLANC, NEGRE, GRIS, GRISCLAR = "FFFFFF", "1B1F27", "5B6472", "AEB8C6"

PORTADES = [
    dict(nom="Graella de cartes", fons=fons_1, files=(1.0, 1.6, 7.6, 15.8), tit="Segoe UI Semibold", cos="Segoe UI",
         c_tit=BLANC, c_sub=GRISCLAR, c_dades=GRISCLAR, c_accent="BB6CE4", alin="e", v_dades="top"),
    dict(nom="Franja lila", fons=fons_2, files=(1.0, 6.0, 10.0, 9.0), tit="Georgia", cos="Segoe UI",
         c_tit=NEGRE, c_sub=GRIS, c_dades=NEGRE, c_accent="8A45C4", alin="e", v_dades="bottom", sagnat=2.2),
    dict(nom="La web a la portada", fons=fons_3, files=(1.0, 15.4, 6.7, 2.9), tit="Segoe UI Semibold", cos="Segoe UI",
         c_tit=BLANC, c_sub=GRISCLAR, c_dades=BLANC, c_accent="BB6CE4", alin="e", v_dades="bottom", mida_tit=38,
         dades_en_linia=True),
    dict(nom="Degradat", fons=fons_4, files=(1.0, 7.0, 9.0, 9.0), tit="Segoe UI Light", cos="Segoe UI",
         c_tit=BLANC, c_sub="E8E4F7", c_dades=BLANC, c_accent=BLANC, alin="c", v_dades="bottom"),
    dict(nom="La petició", fons=fons_5, files=(1.0, 10.6, 7.4, 7.0), tit="Segoe UI Semibold", cos="Segoe UI",
         c_tit=BLANC, c_sub=GRISCLAR, c_dades=GRISCLAR, c_accent="2FD6B5", alin="e", v_dades="bottom"),
    dict(nom="Vint-i-dos colors", fons=fons_6, files=(1.0, 11.8, 7.2, 6.0), tit="Georgia", cos="Segoe UI",
         c_tit=NEGRE, c_sub=GRIS, c_dades=NEGRE, c_accent="8A45C4", alin="e", v_dades="bottom"),
    dict(nom="Clàssica", fons=fons_7, files=(1.0, 3.6, 9.4, 12.0), tit="Garamond", cos="Garamond",
         c_tit="2B2A33", c_sub="5A5866", c_dades="2B2A33", c_accent="7A4FB0", alin="c", v_dades="bottom",
         mida_tit=50, sagnat=1.2),
    dict(nom="Full d'àlbum", fons=fons_8, files=(1.0, 15.4, 6.6, 3.0), tit="Segoe UI Semibold", cos="Segoe UI",
         c_tit=NEGRE, c_sub=GRIS, c_dades=NEGRE, c_accent="8A45C4", alin="c", v_dades="bottom", mida_tit=36,
         dades_en_linia=True),
]


def fons_al_darrere(par, ruta):
    """Posa la imatge a tota la pàgina, darrere del text."""
    run = par.add_run()
    run.add_picture(str(ruta), width=Cm(21), height=Cm(29.7))
    inline = run._r.xpath(".//wp:inline")[0]
    anchor = parse_xml(
        f'<wp:anchor {nsdecls("wp")} distT="0" distB="0" distL="0" distR="0" simplePos="0" '
        'relativeHeight="0" behindDoc="1" locked="0" layoutInCell="0" allowOverlap="1">'
        '<wp:simplePos x="0" y="0"/>'
        '<wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH>'
        '<wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV>'
        "</wp:anchor>")
    for fill in inline:
        anchor.append(copy.deepcopy(fill))
        if fill.tag == qn("wp:effectExtent") or (fill.tag == qn("wp:extent") and inline.find(qn("wp:effectExtent")) is None):
            anchor.append(OxmlElement("wp:wrapNone"))
    inline.getparent().replace(inline, anchor)


def linia(cel, text, font, mida, color, alin, negreta=False, cursiva=False, abans=0, despres=0, primer=False, sagnat=0):
    par = cel.paragraphs[0] if primer else cel.add_paragraph()
    par.alignment = {"e": WD_ALIGN_PARAGRAPH.LEFT, "c": WD_ALIGN_PARAGRAPH.CENTER, "d": WD_ALIGN_PARAGRAPH.RIGHT}[alin]
    f = par.paragraph_format
    f.space_before, f.space_after, f.line_spacing = Pt(abans), Pt(despres), 1.05
    if sagnat and alin == "e":
        f.left_indent = Cm(sagnat)
    r = par.add_run(text)
    r.font.name, r.font.size, r.font.bold, r.font.italic = font, Pt(mida), negreta, cursiva
    r.font.color.rgb = RGBColor.from_string(color)
    r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), font)
    return par


def portada(doc, num, p, d, etiqueta=True):
    FONS.mkdir(parents=True, exist_ok=True)
    ruta = FONS / f"fons-{num}.png"
    p["fons"](colors_expansions()).save(ruta)

    taula = doc.add_table(rows=4, cols=1)
    taula.autofit = False
    for fila, alt in zip(taula.rows, p["files"]):
        fila.height, fila.height_rule = Cm(alt), WD_ROW_HEIGHT_RULE.EXACTLY
        fila.cells[0].width = Cm(17)
    a, s = p["alin"], p.get("sagnat", 0)
    c0, _, c2, c3 = (f.cells[0] for f in taula.rows)

    par = linia(c0, f"PROPOSTA {num} · {p['nom']}" if etiqueta else "", "Segoe UI", 9, p["c_sub"], "d", primer=True)
    fons_al_darrere(par, ruta)

    c2.vertical_alignment = WD_ALIGN_VERTICAL.TOP
    mida = p.get("mida_tit", 44)
    titol, _, resta = d["Títol"].partition(": ")
    linia(c2, "TREBALL DE RECERCA", p["cos"], 11, p["c_accent"], a, negreta=True, despres=14, primer=True, sagnat=s)
    linia(c2, titol, p["tit"], mida * 1.35, p["c_tit"], a, cursiva=True, sagnat=s)
    linia(c2, resta[:1].upper() + resta[1:], p["tit"], mida * 0.62, p["c_tit"], a, abans=4, despres=16, sagnat=s)
    linia(c2, d["Subtítol"], p["cos"], 15, p["c_sub"], a, sagnat=s)

    c3.vertical_alignment = {"top": WD_ALIGN_VERTICAL.TOP, "bottom": WD_ALIGN_VERTICAL.BOTTOM}[p["v_dades"]]
    if p.get("dades_en_linia"):
        linia(c3, d["Autora"], p["cos"], 16, p["c_dades"], a, negreta=True, primer=True, despres=4)
        linia(c3, f"{d['Grup classe']} · Tutora: {d['Tutora']}", p["cos"], 11.5, p["c_sub"], a, despres=2)
        linia(c3, f"{d['Centre']} · {d['Data']}", p["cos"], 11.5, p["c_sub"], a)
    else:
        linia(c3, d["Autora"], p["cos"], 18, p["c_dades"], a, negreta=True, primer=True, despres=6, sagnat=s)
        for t in (d["Grup classe"], f"Tutora: {d['Tutora']}", d["Centre"], d["Data"]):
            linia(c3, t, p["cos"], 12.5, p["c_sub"] if p["c_dades"] != NEGRE else GRIS, a, despres=2, sagnat=s)


def main():
    nomes = int(sys.argv[1]) if len(sys.argv) > 1 else None
    d = dades()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2)
    sec.top_margin = sec.bottom_margin = Cm(1.5)
    doc.styles["Normal"].paragraph_format.space_after = Pt(0)
    tria = [(i + 1, p) for i, p in enumerate(PORTADES) if nomes in (None, i + 1)]
    for k, (num, p) in enumerate(tria):
        portada(doc, num, p, d, etiqueta=nomes is None)
        cua = doc.add_paragraph()
        cua.paragraph_format.line_spacing = Pt(1)
        r = cua.add_run()
        r.font.size = Pt(1)
        if k < len(tria) - 1:
            r.add_break(WD_BREAK.PAGE)
    cp = doc.core_properties
    cp.author = cp.last_modified_by = d.get("Autora", "")
    cp.title = d.get("Títol", "")
    SORTIDA.mkdir(exist_ok=True)
    desti = SORTIDA / ("Pokedanex-portades.docx" if nomes is None else f"Pokedanex-portada-{nomes}.docx")
    doc.save(desti)
    print(desti.relative_to(ARREL))


if __name__ == "__main__":
    main()
