# Codo derecho (OpenStax 915 Elbow Joint): (a) corte sagital, (b) vista lateral, (c) vista medial.
# Espacio de diseño: 960 px de ancho.
CFG = {"ref_w": 960, "font": 11.5, "margin": (34, 0, 36, 0), "erase_pad": 1.5, "line_w": 0.8, "labels": [
    # (a)
    {"erase": [[0, 2, 70, 24]], "align": "r", "es": "Húmero", "en": "Humerus"},
    {"erase": [[0, 42, 60, 64]], "align": "r", "es": "Cuerpo\nadiposo", "en": "Fat pad"},
    {"erase": [[0, 102, 58, 158], [0, 125, 69, 140]], "align": "r", "es": "Tendón\ndel tríceps", "en": "Tendon\nof triceps\nmuscle"},
    {"erase": [[0, 178, 48, 198]], "align": "r", "es": "Bolsa", "en": "Bursa"},
    {"erase": [[0, 222, 66, 244]], "align": "r", "es": "Tróclea", "en": "Trochlea"},
    {"erase": [[0, 256, 112, 312]], "align": "l", "valign": "t", "es": "Cartílago articular\nde la escotadura\ntroclear", "en": "Articular\ncartilage of the\ntrochlear notch"},
    {"erase": [[4, 316, 126, 338]], "align": "r", "es": "Bolsa olecraniana", "en": "Olecranon bursa"},
    {"erase": [[384, 2, 444, 42]], "align": "l", "es": "Cápsula\narticular", "en": "Joint\ncapsule"},
    {"erase": [[384, 52, 464, 92]], "align": "l", "es": "Membrana\nsinovial", "en": "Synovial\nmembrane"},
    {"erase": [[384, 102, 448, 142]], "align": "l", "es": "Cavidad\nsinovial", "en": "Synovial\ncavity"},
    {"erase": [[384, 142, 462, 196]], "align": "l", "es": "Cartílago\narticular\nde la tróclea", "en": "Articular\ncartilage\nof trochlea"},
    {"erase": [[384, 200, 462, 256]], "align": "l", "es": "Tendón del\nbraquial", "en": "Tendon of\nbrachialis\nmuscle"},
    {"erase": [[384, 268, 422, 288]], "align": "l", "es": "Cúbito", "en": "Ulna"},
    {"erase": [[384, 300, 472, 340]], "align": "l", "es": "Apófisis\ncoronoides", "en": "Coronoid\nprocess"},
    {"erase": [[20, 368, 444, 390]], "align": "c", "es": "(a) Corte sagital medial del codo derecho (visto desde lateral)", "en": "(a) Medial sagittal section through the right elbow (lateral view)"},
    # (b)
    {"erase": [[500, 44, 570, 66]], "align": "r", "es": "Húmero", "en": "Humerus"},
    {"erase": [[748, 88, 884, 110]], "align": "l", "es": "Epicóndilo lateral", "en": "Lateral epicondyle"},
    {"erase": [[890, 118, 928, 140]], "align": "l", "es": "Cúbito", "en": "Ulna"},
    {"erase": [[500, 168, 564, 206]], "align": "r", "es": "Cápsula\narticular", "en": "Joint\ncapsule"},
    {"erase": [[892, 156, 956, 194]], "align": "l", "es": "Ligamento\nanular", "en": "Annular\nligament"},
    {"erase": [[892, 196, 960, 252]], "align": "l", "es": "Ligamento\ncolateral\nradial", "en": "Radial\ncollateral\nligament"},
    {"erase": [[890, 282, 946, 302]], "align": "l", "es": "Radio", "en": "Radius"},
    {"erase": [[500, 300, 580, 340]], "align": "r", "es": "Olécranon", "en": "Olecranon"},
    {"erase": [[588, 368, 836, 390]], "align": "c", "es": "(b) Vista lateral del codo derecho", "en": "(b) Lateral view of the right elbow"},
    # (c)
    {"erase": [[298, 454, 422, 476]], "align": "l", "es": "Cápsula articular", "en": "Joint capsule"},
    {"erase": [[298, 486, 414, 508]], "align": "l", "es": "Ligamento anular", "en": "Annular ligament"},
    {"erase": [[412, 562, 466, 582]], "align": "l", "es": "Radio", "en": "Radius"},
    {"erase": [[0, 576, 47, 594], [0, 594, 68, 632]], "at": [46, 578], "align": "r", "valign": "t",
     "es": "Ligamento\ncolateral\ncubital", "en": "Ulnar\ncollateral\nligament"},
    {"erase": [[412, 634, 448, 654]], "align": "l", "es": "Cúbito", "en": "Ulna"},
    {"erase": [[304, 694, 434, 716]], "align": "l", "es": "Apófisis coronoides", "en": "Coronoid process"},
    {"erase": [[100, 746, 356, 768]], "align": "c", "es": "(c) Vista medial del codo derecho", "en": "(c) Medial view of the right elbow"},
]}
