"""Muestra en texto las candidatas de Commons (tools/fotos_trauma_cand.json) de las claves indicadas (prefijos) o de todas,
para elegir a mano y apuntar la elección en tools/fotos_trauma_eleccion.json. Omite escaneos de libros de Internet Archive
y las ya elegidas. Uso: python3 tools/fotos_trauma_ver.py [prefijo ...]"""
import json, os, sys
T = os.path.dirname(os.path.abspath(__file__))
cand = json.load(open(os.path.join(T, "fotos_trauma_cand.json"))); pool = json.load(open(os.path.join(T, "fotos_trauma_pool.json")))
el = json.load(open(os.path.join(T, "fotos_trauma_eleccion.json"))) if os.path.exists(os.path.join(T, "fotos_trauma_eleccion.json")) else {}
usadas = set(el.values())
tit = {}
for l in open(os.path.join(os.path.dirname(T), "CATALOGO.txt"), encoding="utf-8"):
    p = l.rstrip("\n").split("|")
    if not l.startswith("#") and len(p) > 9: tit.setdefault(p[9], []).append(p[5])
grupos = {}
for k, fs in cand.items():
    if k == "_hechas" or k in el or (sys.argv[1:] and not any(k.startswith(a) for a in sys.argv[1:])): continue
    grupos.setdefault(tuple(fs), []).append(k)
for fs, ks in grupos.items():
    print("== " + " ; ".join(f"{k} ({' / '.join(tit.get(k, []))})" for k in ks))
    n = 0
    for i, f in enumerate(fs):
        v = pool[f]
        if "Identifier:" in v["desc"] or f in usadas or n >= int(os.environ.get("MAX", "18")): continue
        n += 1
        print(f"  {f[:80]} | {v['license']} | {v['artist'][:18]} | {v['w']}x{v['h']} | {v['desc'][:50]}")
