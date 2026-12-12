# Túnel carpiano: corte transversal de la muñeca derecha a la altura de la segunda fila del carpo
# (Commons «Carpal-Tunnel.svg», DoPhotoShop, basado en Gray's Anatomy fig. 422; CC BY-SA 3.0).
# Se quitan los textos convertidos en trazados y se conservan todas las líneas guía originales.
SRC = "Carpal-Tunnel.svg"
K = 1400 / 661.074


def P(x, y):  # px de la vista previa de 1400 px -> unidades del viewBox original
    return [round(x / K + 92.444, 2), round(y / K + 95.138, 2)]


CFG = {
    "width": 2000, "font": 7.0, "decimals": 1, "background": "#ffffff",
    "drop_top_groups_fill": "#1f1a17", "drop_hatch_fill": ["#b7dcb2"],
    "titulo_es": "Túnel carpiano: corte transversal de la muñeca con el nervio mediano y los tendones flexores",
    "titulo_en": "Carpal tunnel: transverse section of the wrist with the median nerve and flexor tendons",
    "credito_comentario": "Derivado de «Carpal-Tunnel.svg» (Wikimedia Commons), de DoPhotoShop, basado en la figura 422 de "
                          "Gray's Anatomy (H. V. Carter, dominio público). Licencia CC BY-SA 3.0 "
                          "(https://creativecommons.org/licenses/by-sa/3.0/). Rótulos rehechos en castellano e inglés por "
                          "Traumatolopedia; esta versión se distribuye con la misma licencia.",
    "labels": [
        {"at": P(316, 232), "align": "r", "es": "Abductor largo del pulgar", "en": "Abductor pollicis longus"},
        {"at": P(258, 286), "align": "r", "es": "Extensor corto del pulgar", "en": "Extensor pollicis brevis"},
        {"at": P(428, 188), "align": "r", "es": "Músculos tenares", "en": "Thenar muscles"},
        {"at": P(493, 148), "align": "r", "es": "Flexor radial del carpo", "en": "Flexor carpi radialis"},
        {"at": P(545, 118), "align": "r", "es": "Flexor largo del pulgar", "en": "Flexor pollicis longus"},
        {"at": P(576, 70), "align": "r", "es": "Nervio mediano", "en": "Median nerve", "w": "b"},
        {"at": P(626, 72), "es": "Retináculo flexor (ligamento transverso del carpo)", "en": "Flexor retinaculum (transverse carpal ligament)"},
        {"at": P(670, 136), "es": "Palmar largo", "en": "Palmaris longus"},
        {"at": P(806, 134), "es": "Flexor superficial de los dedos", "en": "Flexor digitorum superficialis"},
        {"at": P(890, 168), "es": "Arteria y nervio cubitales", "en": "Ulnar artery and nerve"},
        {"at": P(1040, 210), "es": "Músculos hipotenares", "en": "Hypothenar muscles"},
        {"at": P(1092, 493), "es": "Flexor profundo\nde los dedos", "en": "Flexor digitorum\nprofundus"},
        {"at": P(1011, 596), "es": "Extensor cubital del carpo", "en": "Extensor carpi ulnaris"},
        {"at": P(942, 658), "es": "Extensor del meñique", "en": "Extensor digiti minimi"},
        {"at": P(718, 774), "align": "c", "es": "Extensor de los dedos", "en": "Extensor digitorum"},
        {"at": P(616, 806), "align": "c", "es": "Extensor del índice", "en": "Extensor indicis"},
        {"at": P(461, 718), "align": "r", "es": "Extensor largo del pulgar", "en": "Extensor pollicis longus"},
        {"at": P(356, 656), "align": "r", "es": "Extensor radial corto del carpo", "en": "Extensor carpi radialis brevis"},
        {"at": P(323, 592), "align": "r", "es": "Arteria radial", "en": "Radial artery"},
        {"at": P(296, 544), "align": "r", "es": "Extensor radial largo del carpo", "en": "Extensor carpi radialis longus"},
        {"at": P(452, 392), "align": "c", "es": "Trapecio", "en": "Trapezium", "w": "b"},
        {"at": P(494, 514), "align": "c", "es": "Trapezoide", "en": "Trapezoid", "w": "b"},
        {"at": P(645, 540), "align": "c", "es": "Grande", "en": "Capitate", "w": "b"},
        {"at": P(830, 505), "align": "c", "es": "Ganchoso", "en": "Hamate", "w": "b"},
        {"at": P(700, 846), "align": "c", "es": "Palmar arriba · dorsal abajo · radial a la izquierda", "en": "Palmar at top · dorsal at bottom · radial on the left", "scale": 0.85},
    ]}
