# Tobillo y pie derechos (OpenStax 919 Ankle Feet Joints): vista medial y vista lateral.
# Espacio de diseño: 1280 px de ancho (miniatura de 1280 x 1449 px).
CFG = {"ref_w": 1280, "font": 29, "margin": (60, 0, 80, 0), "erase_pad": 3, "line_w": 3, "labels": [
    # vista medial
    {"erase": [[96, 26, 186, 66]], "align": "r", "es": "Tibia", "en": "Tibia"},
    {"erase": [[1046, 26, 1154, 66]], "align": "l", "es": "Peroné", "en": "Fibula"},
    {"erase": [[96, 92, 376, 132]], "align": "r", "es": "Maléolo medial", "en": "Medial malleolus"},
    {"erase": [[96, 182, 366, 230]], "align": "r", "es": "Ligamento deltoideo", "en": "Deltoid ligament"},
    {"erase": [[1046, 236, 1266, 276]], "align": "l", "es": "Articulación\nsubastragalina", "en": "Subtalar joint"},
    {"es": "Calcáneo", "en": "Calcaneus", "at": [1150, 432], "align": "l", "line": [[1142, 432], [1045, 432]]},
    {"erase": [[530, 530, 740, 574]], "align": "c", "es": "Vista medial", "en": "Medial view", "w": "b"},
    # vista lateral
    {"erase": [[0, 740, 108, 782]], "align": "r", "es": "Peroné", "en": "Fibula"},
    {"erase": [[638, 746, 726, 786]], "align": "l", "es": "Tibia", "en": "Tibia"},
    {"erase": [[640, 816, 1116, 908]], "align": "l",
     "es": "Ligamentos tibioperoneos inferiores\nanterior y posterior (sindesmosis)", "en": "Anterior and posterior inferior tibiofibular\nligaments (syndesmosis)"},
    {"erase": [[0, 886, 220, 974]], "align": "l", "valign": "t", "es": "Membrana\ninterósea", "en": "Interosseous\nmembrane"},
    {"erase": [[640, 936, 1086, 979]], "align": "l", "es": "Ligamento peroneoastragalino anterior", "en": "Anterior talofibular ligament"},
    {"es": "Maléolo\nlateral", "en": "Lateral\nmalleolus", "at": [150, 1040], "align": "r", "line": [[158, 1040], [368, 1040]]},
    {"es": "Calcáneo", "en": "Calcaneus", "at": [150, 1180], "align": "r", "line": [[158, 1180], [240, 1180]]},
    {"erase": [[0, 1306, 406, 1349]], "align": "l", "es": "Ligamento peroneocalcáneo", "en": "Calcaneofibular ligament"},
    {"erase": [[490, 1306, 706, 1349]], "align": "l", "es": "Articulación subastragalina", "en": "Subtalar joint"},
    {"erase": [[430, 1400, 646, 1446]], "align": "c", "es": "Vista lateral", "en": "Lateral view", "w": "b"},
]}
