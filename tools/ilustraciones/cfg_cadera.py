# Cadera derecha (OpenStax 916 Hip Joint): (a) corte frontal, (b) vista anterior con cápsula, (c) vista posterior.
# Espacio de diseño: 960 px de ancho (miniatura de 960 x 1764 px).
CFG = {"ref_w": 960, "font": 26, "margin": (40, 0, 60, 0), "erase_pad": 3, "line_w": 4.6, "labels": [
    # (a)
    {"erase": [[0, 0, 270, 38]], "align": "r", "es": "Cartílago articular", "en": "Articular cartilage"},
    {"erase": [[0, 76, 280, 114]], "align": "r", "es": "Labrum acetabular", "en": "Acetabular labrum"},
    {"es": "Trocánter mayor", "en": "Greater trochanter", "at": [250, 196], "align": "r", "line": [[258, 196], [338, 214]]},
    {"erase": [[0, 282, 110, 320]], "align": "r", "es": "Cabeza\ndel fémur", "en": "Femoral\nhead"},
    {"erase": [[0, 372, 232, 412]], "align": "r", "es": "Cavidad sinovial", "en": "Synovial cavity"},
    {"erase": [[664, 0, 912, 40]], "align": "l", "es": "Hueso coxal", "en": "Hip bone"},
    {"erase": [[694, 144, 960, 218]], "align": "l", "es": "Ligamento de la\ncabeza del fémur", "en": "Ligament of the\nhead of the femur"},
    {"erase": [[664, 428, 914, 466]], "align": "l", "es": "Cápsula articular", "en": "Joint capsule"},
    {"erase": [[160, 500, 806, 540]], "align": "c", "es": "(a) Corte frontal de la cadera derecha", "en": "(a) Frontal section through the right hip"},
    # (b)
    {"erase": [[0, 664, 287, 702], [0, 702, 168, 746]], "align": "l", "valign": "t", "es": "Espina ilíaca\nanteroinferior", "en": "Anterior inferior\niliac spine"},
    {"line": [[200, 686], [300, 686]], "dot": False},
    {"erase": [[772, 684, 940, 758]], "align": "l", "es": "Ligamento\niliofemoral", "en": "Iliofemoral\nligament"},
    {"erase": [[0, 852, 128, 890], [0, 890, 184, 928]], "align": "l", "valign": "t", "es": "Trocánter\nmayor", "en": "Greater\ntrochanter"},
    {"erase": [[0, 988, 210, 1026], [0, 1026, 140, 1064]], "align": "l", "valign": "t", "es": "Ligamento\npubofemoral", "en": "Pubofemoral\nligament"},
    {"erase": [[110, 1116, 850, 1158]], "align": "c", "es": "(b) Vista anterior de la cadera derecha, con la cápsula", "en": "(b) Anterior view of the right hip, capsule in place"},
    # (c)
    {"erase": [[50, 1272, 172, 1308]], "align": "r", "es": "Isquion", "en": "Ischium"},
    {"erase": [[738, 1302, 900, 1378]], "align": "l", "es": "Ligamento\niliofemoral", "en": "Iliofemoral\nligament"},
    {"erase": [[738, 1408, 886, 1518]], "align": "l", "es": "Trocánter\nmayor", "en": "Greater\ntrochanter"},
    {"erase": [[738, 1538, 944, 1624]], "align": "l", "es": "Ligamento\nisquiofemoral", "en": "Ischiofemoral\nligament"},
    {"erase": [[110, 1712, 856, 1758]], "align": "c", "es": "(c) Vista posterior de la cadera derecha, con la cápsula", "en": "(c) Posterior view of the right hip, capsule in place"},
]}
