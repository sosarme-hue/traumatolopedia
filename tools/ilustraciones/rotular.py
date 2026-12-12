#!/usr/bin/env python3
"""Motor de rotulado bilingüe para las láminas anatómicas de Traumatolopedia (imágenes rasterizadas).

Toma una ilustración con rótulos en inglés sobre fondo blanco (p. ej. OpenStax Anatomy & Physiology),
borra cada rótulo original (solo los píxeles del texto; las líneas guía originales se conservan, así que
siguen señalando exactamente la misma estructura) y escribe el rótulo nuevo en castellano o en inglés
con la misma tipografía en todas las láminas (Inter). También permite añadir rótulos nuevos con su propia
línea guía y ampliar el lienzo cuando el texto en castellano es más largo.

Las coordenadas de la configuración están en el «espacio de diseño» de cada lámina (ancho de referencia
`ref_w`, normalmente la miniatura de 960 px de Commons); se escalan solas a la resolución de la fuente.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/opentype/inter/"
FONTS = {"r": FONT_DIR + "Inter-Regular.otf", "m": FONT_DIR + "Inter-Medium.otf", "b": FONT_DIR + "Inter-SemiBold.otf",
         "i": FONT_DIR + "Inter-Italic.otf"}
INK = (23, 46, 55)          # tinta de la casa (#172e37)
LEADER = (30, 30, 30)


def font(kind, px):
    return ImageFont.truetype(FONTS[kind], int(round(px)))


def tighten(a, box, thr=150):
    """Ajusta la caja a los píxeles oscuros que contiene (el texto)."""
    x0, y0, x1, y1 = box
    sub = a[y0:y1, x0:x1]
    dark = sub.max(axis=2) < thr
    if not dark.any():
        return box
    ys, xs = np.where(dark)
    return [x0 + xs.min(), y0 + ys.min(), x0 + xs.max() + 1, y0 + ys.max() + 1]


def bg_color(a, b, pad):
    """Color de fondo alrededor de la caja (mediana del anillo exterior), para que el borrado no deje marcas."""
    H, W = a.shape[:2]
    x0, y0, x1, y1 = max(0, b[0] - pad - 3), max(0, b[1] - pad - 3), min(W, b[2] + pad + 3), min(H, b[3] + pad + 3)
    ring = np.concatenate([a[y0:y0 + 2, x0:x1].reshape(-1, 3), a[y1 - 2:y1, x0:x1].reshape(-1, 3),
                           a[y0:y1, x0:x0 + 2].reshape(-1, 3), a[y0:y1, x1 - 2:x1].reshape(-1, 3)])
    light = ring[ring.min(axis=1) > 200]
    if len(light) < 5:
        return (255, 255, 255)
    return tuple(int(v) for v in np.median(light, axis=0))


def render(cfg, lang, src_path, out_path, out_long=2000, quality=84, debug=False):
    im = Image.open(src_path).convert("RGB")
    k = im.width / cfg["ref_w"]                       # factor diseño -> fuente
    a = np.asarray(im)
    d = ImageDraw.Draw(im)
    S = lambda v: int(round(v * k))
    # 1) borrar rótulos originales (y cualquier zona extra indicada)
    for lab in cfg["labels"]:
        for box in lab.get("erase", []):
            b = [S(v) for v in box]
            if lab.get("tight", True):
                b = tighten(a, b)
            pad = S(cfg.get("erase_pad", 2))
            d.rectangle([b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad], fill=bg_color(a, b, pad))
    for box in cfg.get("erase_extra", []):
        d.rectangle([S(v) for v in box], fill=(255, 255, 255))
    # 2) ampliar lienzo si hace falta (márgenes en espacio de diseño)
    ml, mt, mr, mb = [S(v) for v in cfg.get("margin", (0, 0, 0, 0))]
    if any((ml, mt, mr, mb)):
        big = Image.new("RGB", (im.width + ml + mr, im.height + mt + mb), (255, 255, 255))
        big.paste(im, (ml, mt))
        im = big
    # 3) escalar a la resolución de salida antes de escribir (texto nítido)
    f2 = out_long / max(im.size)
    im = im.resize((round(im.width * f2), round(im.height * f2)), Image.LANCZOS)
    if cfg.get("sharpen"):
        from PIL import ImageFilter
        im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=2))
    d = ImageDraw.Draw(im)
    T = lambda x, y: ((x * k + ml) * f2, (y * k + mt) * f2)    # diseño -> salida
    fs_base = cfg.get("font", 23) * k * f2
    lw = max(2, round(cfg.get("line_w", 1.6) * k * f2))
    for lab in cfg["labels"]:
        # línea guía nueva (rótulos añadidos o tramos de guía que hay que prolongar)
        if "line" in lab:
            pts = [T(*p) for p in lab["line"]]
            d.line(pts, fill=LEADER, width=lw)
            ex, ey = pts[-1]
            r = lw * 1.6
            if lab.get("dot", True):
                d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=LEADER)
        txt = lab.get(lang)
        if txt is None:
            continue
        lines = txt.split("\n")
        fs = fs_base * lab.get("scale", 1.0)
        fnt = font(lab.get("w", "r"), fs)
        lh = fs * 1.2
        # posición del texto: ancla = punto de diseño (x, y) del borde de la caja original
        if "at" in lab:
            x, y = T(*lab["at"])
        else:
            b = lab["erase"][0]
            side = lab.get("align", "l")
            x = b[0] if side == "l" else (b[2] if side == "r" else (b[0] + b[2]) / 2)
            x, y = T(x, (b[1] + b[3]) / 2 if lab.get("valign", "c") == "c" else b[1])
            if lab.get("valign", "c") == "t":
                y += (lh * 0.5)
        x += lab.get("dx", 0) * k * f2
        y += lab.get("dy", 0) * k * f2
        side = lab.get("align", "l")
        anchor = {"l": "lm", "r": "rm", "c": "mm"}[side]
        y0 = y if lab.get("valign", "c") == "t" else y - (len(lines) - 1) * lh / 2
        for i, ln in enumerate(lines):
            # permitir negrita parcial con prefijo '**'
            f_i = font("b", fs) if ln.startswith("**") else fnt
            ln = ln[2:] if ln.startswith("**") else ln
            d.text((x, y0 + i * lh), ln, font=f_i, fill=INK, anchor=anchor)
    if debug:
        return im
    if out_path.endswith(".jpg"):
        im.save(out_path, "JPEG", quality=quality, optimize=True, progressive=True, subsampling="4:2:0")
    elif out_path.endswith(".webp"):
        im.save(out_path, "WEBP", quality=quality, method=6)
    else:
        im.save(out_path, optimize=True)
    return im.size
