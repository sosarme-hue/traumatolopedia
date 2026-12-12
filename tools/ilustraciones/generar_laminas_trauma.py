#!/usr/bin/env python3
"""Genera las láminas anatómicas bilingües de Traumatolopedia en assets/img/lamina-<region>[2]-{es,en}.{jpg,svg}.

Fuentes (Wikimedia Commons; descargar en FUENTES antes de ejecutar; ver LEEME.md):
  OpenStax 914/915/917/919 y 806 (miniaturas de Commons de 1280-1920 px u original); para la cadera, las tres vistas
  de DBCLS que lista cfg_cadera.FUENTES_CADERA (se montan antes de rotular); y los SVG
  «ACDF oblique annotated spanish.svg», «716 Intervertebral Disk.svg», «Carpal-Tunnel.svg», «Shoulder joint.svg» y «Knee diagram.svg».
Uso: python3 tools/ilustraciones/generar_laminas_trauma.py [carpeta_fuentes]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rotular, svg_rotular
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "assets", "img")
FUENTES = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fuentes")

RASTER = [  # (región, módulo de configuración, archivo fuente, lado mayor de salida)
    ("rodilla", "cfg_rodilla", "1920_917_Knee_Joint.jpg", 2000),
    ("hombro", "cfg_hombro", "1280_914_Shoulder_Joint.jpg", 1900),
    ("codo", "cfg_codo", "1920_915_Elbow_Joint.jpg", 2000),
    ("cadera", "cfg_cadera", "cadera_dbcls_montaje.png", 2000),   # montaje de cfg_cadera.componer()
    ("tobillo", "cfg_tobillo", "1280_919_Ankle_Feet_Joints.jpg", 2000),
    ("carpo", "cfg_carpo", "806_Hand_and_Wrist.jpg", 2000),
]
VECTOR = [("cervical", "cfg_cervical"), ("lumbar", "cfg_lumbar"), ("carpo2", "cfg_carpo2"),
          ("hombro2", "cfg_hombro2"), ("rodilla2", "cfg_rodilla2")]

if __name__ == "__main__":
    import importlib
    for reg, mod, src, side in RASTER:
        m = importlib.import_module(mod)
        cfg = m.CFG
        if hasattr(m, "componer"):
            m.componer(FUENTES)
        for lang in ("es", "en"):
            out = os.path.join(OUT, f"lamina-{reg}-{lang}.jpg")
            print(out, rotular.render(cfg, lang, os.path.join(FUENTES, src), out, out_long=side, quality=84))
    for reg, mod in VECTOR:
        m = importlib.import_module(mod)
        for lang in ("es", "en"):
            out = os.path.join(OUT, f"lamina-{reg}-{lang}.svg")
            print(out, svg_rotular.build(os.path.join(FUENTES, m.SRC), out, m.CFG, lang))
