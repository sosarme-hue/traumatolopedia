# Columna lumbar: segmento con disco (vista lateral) y vértebra con disco vista desde arriba
# (Commons «716 Intervertebral Disk.svg»: Jmarchn a partir de OpenStax Anatomy & Physiology; CC BY-SA 3.0).
# Se han quitado los rótulos y flechas originales; se añaden guías propias y, en la vista superior, el saco dural
# con la cola de caballo, las raíces en los recesos laterales y el ligamento amarillo (dibujo esquemático propio).
SRC = "716_Intervertebral_Disk.svg"
U = 7.824          # px de la vista previa de 1400 px por unidad del viewBox original


def P(x, y):
    return [round(x / U, 2), round(y / U, 2)]


def L(*pts):
    return [P(*p) for p in pts]


EXTRA = (  # saco dural, cola de caballo, raíces y ligamento amarillo (en unidades del viewBox)
    '<g id="anadidos-traumatolopedia">'
    '<path d="M{a} L{b} L{c}" fill="none" stroke="#e2b42c" stroke-width="1.15" stroke-linejoin="round" stroke-linecap="round"/>'
    '<ellipse cx="{sx}" cy="{sy}" rx="5.2" ry="2.35" fill="#f6e7b0" stroke="#a8842c" stroke-width="0.3"/>'
    '{dots}'
    '<circle cx="{r1x}" cy="{r1y}" r="0.95" fill="#f2d36b" stroke="#a8842c" stroke-width="0.25"/>'
    '<circle cx="{r2x}" cy="{r2y}" r="0.95" fill="#f2d36b" stroke="#a8842c" stroke-width="0.25"/>'
    '</g>')


def extra_svg():
    a, b, c = P(1022, 330), P(1082, 284), P(1143, 330)
    sx, sy = P(1082, 318)
    dots = ""
    import math
    for i in range(12):
        ang = 2 * math.pi * i / 12
        rr = 0.62 if i % 2 else 0.85
        dots += f'<circle cx="{sx + 3.2 * rr * math.cos(ang):.2f}" cy="{sy + 1.35 * rr * math.sin(ang):.2f}" r="0.42" fill="#e8c14f" stroke="#a8842c" stroke-width="0.12"/>'
    dots += f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="0.42" fill="#e8c14f" stroke="#a8842c" stroke-width="0.12"/>'
    r1, r2 = P(1028, 336), P(1137, 336)
    return EXTRA.format(a=f"{a[0]},{a[1]}", b=f"{b[0]},{b[1]}", c=f"{c[0]},{c[1]}", sx=sx, sy=sy, dots=dots,
                        r1x=r1[0], r1y=r1[1], r2x=r2[0], r2y=r2[1])


CFG = {
    "width": 2000, "font": 4.1, "line_w": 0.32, "background": "#ffffff",
    "viewBox": "-46 -1 253 88",
    "drop_layers": ["Text to path", "Text", "Arrows"],
    "titulo_es": "Columna lumbar: segmento vertebral con disco (vista lateral) y vértebra con disco, saco dural y raíces (vista superior)",
    "titulo_en": "Lumbar spine: vertebral segment with disc (lateral view) and vertebra with disc, dural sac and nerve roots (superior view)",
    "credito_comentario": "Derivado de «716 Intervertebral Disk.svg» (Wikimedia Commons), de Jmarchn a partir de OpenStax College, "
                          "Anatomy & Physiology (CC BY 3.0). Licencia CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). "
                          "Rótulos, guías, saco dural, cola de caballo, raíces y ligamento amarillo añadidos por Traumatolopedia; "
                          "esta versión se distribuye con la misma licencia.",
    "extra": extra_svg(),
    "labels": [
        # vista lateral
        {"at": P(25, 176), "align": "r", "es": "Cuerpo vertebral", "en": "Vertebral body", "line": L((32, 170), (150, 170))},
        {"at": P(25, 291), "align": "r", "es": "Disco intervertebral", "en": "Intervertebral disc", "line": L((32, 285), (110, 285))},
        {"at": P(25, 410), "align": "r", "es": "Platillo vertebral", "en": "Vertebral endplate", "line": L((32, 404), (120, 318))},
        {"at": P(330, 42), "es": "Apófisis articular superior", "en": "Superior articular process", "line": L((420, 54), (420, 118))},
        {"at": P(572, 205), "es": "Agujero de\nconjunción", "en": "Intervertebral\nforamen", "line": L((566, 214), (308, 252))},
        {"at": P(572, 318), "es": "Articulación\nfacetaria", "en": "Facet (zygapophyseal)\njoint", "line": L((566, 327), (398, 330))},
        {"at": P(572, 455), "es": "Apófisis\nespinosa", "en": "Spinous\nprocess", "line": L((566, 462), (518, 392))},
        {"at": P(290, 650), "align": "c", "es": "Vista lateral", "en": "Lateral view", "w": "b"},
        # vista superior
        {"at": P(1140, 64), "es": "Apófisis espinosa", "en": "Spinous process", "line": L((1134, 58), (1096, 72))},
        {"at": P(1268, 140), "es": "Apófisis transversa", "en": "Transverse process", "line": L((1300, 150), (1325, 228))},
        {"at": P(1268, 300), "es": "Ligamento amarillo", "en": "Ligamentum flavum", "line": L((1262, 295), (1128, 312))},
        {"at": P(1268, 385), "es": "Saco dural con la\ncola de caballo", "en": "Dural sac with the\ncauda equina", "line": L((1262, 380), (1098, 322))},
        {"at": P(1268, 482), "es": "Núcleo pulposo", "en": "Nucleus pulposus", "line": L((1262, 476), (1085, 460))},
        {"at": P(892, 420), "align": "r", "es": "Anillo fibroso", "en": "Annulus fibrosus", "line": L((898, 414), (948, 430))},
        {"at": P(892, 560), "align": "r", "es": "Raíz nerviosa\n(receso lateral)", "en": "Nerve root\n(lateral recess)", "line": L((898, 556), (1026, 340))},
        {"at": P(1085, 650), "align": "c", "es": "Vista superior (a la altura del disco)", "en": "Superior view (at disc level)", "w": "b"},
    ]}
