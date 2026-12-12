# Cadera derecha, tres vistas sin rótulos de DBCLS (TogoTV / Togo Picture Gallery, CC BY 4.0) montadas en una lámina:
# (a) corte frontal, (b) vista anterior con los ligamentos, (c) vista posterior con los ligamentos.
# Fuentes de Commons: «202109 frontal section through hip joint.svg» (original SVG) y las miniaturas de 1920 px de
# «202109 anterior view of hip joint ligament.svg» y «202109 posterior view of hip joint ligament.svg».
# componer() monta las tres en un lienzo de 2000 px de ancho, que es el espacio de diseño de los rótulos.
import io, os, re

FUENTES_CADERA = {
    "a": "202109_frontal_section_through_hip_joint.svg",
    "b": "1920px-202109_anterior_view_of_hip_joint_ligament.svg.png",
    "c": "1920px-202109_posterior_view_of_hip_joint_ligament.svg.png",
}
SRC = "cadera_dbcls_montaje.png"    # montaje intermedio que lee rotular.py
LIENZO = (2000, 1950)
# panel: (centro x, arriba y, alto) en el espacio de diseño
PANELES = {"a": (1000, 20, 1000), "b": (470, 1130, 720), "c": (1490, 1130, 720)}


def _abrir(path):
    from PIL import Image
    if path.endswith(".svg"):
        import cairosvg
        s = open(path, encoding="utf-8").read()
        ents = dict(re.findall(r'<!ENTITY (\w+) "([^"]*)">', s))      # SVG de Illustrator: entidades en el DOCTYPE
        s = re.sub(r"<!DOCTYPE.*?\]>", "", s, flags=re.S)
        for k, v in ents.items():
            s = s.replace("&%s;" % k, v)
        s = re.sub(r"<foreignObject.*?</foreignObject>", "", s, flags=re.S)
        s = re.sub(r"<i:pgf.*?</i:pgf>", "", s, flags=re.S)
        png = cairosvg.svg2png(bytestring=s.encode("utf-8"), output_width=1920)
        im = Image.open(io.BytesIO(png))
    else:
        im = Image.open(path)
    im = im.convert("RGBA")
    return im.crop(im.getchannel("A").getbbox())


def componer(fuentes, out=None):
    from PIL import Image
    out = out or os.path.join(fuentes, SRC)
    canvas = Image.new("RGBA", LIENZO, (255, 255, 255, 255))
    for k, (cx, top, h) in PANELES.items():
        im = _abrir(os.path.join(fuentes, FUENTES_CADERA[k]))
        w = round(im.width * h / im.height)
        im = im.resize((w, h), Image.LANCZOS)
        canvas.alpha_composite(im, (round(cx - w / 2), top))
    canvas.convert("RGB").save(out)
    return out


# Rótulos: texto a la izquierda alineado a la derecha (align "r") y a la derecha alineado a la izquierda ("l");
# cada guía va del borde del texto a la estructura. Sin punto final, como en las láminas de OpenStax.
L, R = 640, 1360          # columnas de texto del panel (a)
BL, BR = 205, 745         # panel (b)
CL, CR = 1135, 1845       # panel (c)


def _r(x, y, es, en, to, **kw):     # rótulo a la izquierda del dibujo
    return dict(at=[x, y], align="r", es=es, en=en, line=[[x + 10, y], to], dot=False, **kw)


def _l(x, y, es, en, to, **kw):     # rótulo a la derecha del dibujo
    return dict(at=[x, y], align="l", es=es, en=en, line=[[x - 10, y], to], dot=False, **kw)


CFG = {"ref_w": 2000, "font": 23, "margin": (0, 0, 0, 0), "line_w": 2.8, "labels": [
    # (a) corte frontal
    _r(L, 250, "Labrum acetabular", "Acetabular labrum", [955, 322]),
    _r(L, 340, "Cápsula articular", "Joint capsule", [912, 348]),
    _r(L, 430, "Zona orbicular", "Zona orbicularis", [910, 415]),
    _r(L, 530, "Trocánter mayor", "Greater trochanter", [760, 560]),
    _r(L, 640, "Cuello del fémur", "Femoral neck", [950, 545]),
    _r(L, 900, "Fémur", "Femur", [880, 900]),
    _l(R, 110, "Hueso coxal (ilion)", "Hip bone (ilium)", [1030, 180]),
    _l(R, 205, "Acetábulo", "Acetabulum", [1105, 262]),
    _l(R, 275, "Cartílago articular", "Articular cartilage", [1055, 291]),
    _l(R, 345, "Cavidad sinovial", "Synovial cavity", [1160, 327]),
    _l(R, 420, "Ligamento de la\ncabeza del fémur", "Ligament of the\nhead of the femur", [1167, 368]),
    _l(R, 505, "Grasa de la fosa\nacetabular", "Fat pad of the\nacetabular fossa", [1222, 410]),
    _l(R, 590, "Cabeza del fémur", "Femoral head", [1060, 440]),
    _l(R, 770, "Trocánter menor", "Lesser trochanter", [1030, 780]),
    {"at": [1000, 1060], "align": "c", "es": "(a) Corte frontal de la cadera derecha", "en": "(a) Frontal section through the right hip"},
    # (b) vista anterior
    _r(BL, 1330, "Espina ilíaca\nanteroinferior", "Anterior inferior\niliac spine", [445, 1398]),
    _r(BL, 1450, "Ligamento\niliofemoral", "Iliofemoral\nligament", [395, 1500]),
    _r(BL, 1560, "Trocánter\nmayor", "Greater\ntrochanter", [262, 1545]),
    _r(BL, 1680, "Trocánter\nmenor", "Lesser\ntrochanter", [358, 1690]),
    _r(BL, 1790, "Fémur", "Femur", [290, 1790]),
    _l(BR, 1250, "Ilion", "Ilium", [530, 1260]),
    _l(BR, 1480, "Ligamento\npubofemoral", "Pubofemoral\nligament", [480, 1545]),
    _l(BR, 1590, "Pubis", "Pubis", [690, 1595]),
    _l(BR, 1700, "Agujero\nobturador", "Obturator\nforamen", [575, 1625]),
    _l(BR, 1800, "Isquion", "Ischium", [500, 1700]),
    {"at": [470, 1895], "align": "c", "es": "(b) Vista anterior de la cadera derecha", "en": "(b) Anterior view of the right hip"},
    # (c) vista posterior
    _r(CL, 1220, "Ilion", "Ilium", [1330, 1210]),
    _r(CL, 1330, "Ligamento\niliofemoral", "Iliofemoral\nligament", [1490, 1300]),
    _r(CL, 1450, "Ligamento\nisquiofemoral", "Ischiofemoral\nligament", [1440, 1440]),
    _r(CL, 1620, "Tuberosidad\nisquiática", "Ischial\ntuberosity", [1330, 1620]),
    _l(CR, 1370, "Trocánter\nmayor", "Greater\ntrochanter", [1745, 1375]),
    _l(CR, 1480, "Cuello\ndel fémur", "Femoral\nneck", [1590, 1500]),
    _l(CR, 1650, "Trocánter\nmenor", "Lesser\ntrochanter", [1625, 1665]),
    _l(CR, 1800, "Fémur", "Femur", [1720, 1800]),
    {"at": [1490, 1895], "align": "c", "es": "(c) Vista posterior de la cadera derecha", "en": "(c) Posterior view of the right hip"},
]}
