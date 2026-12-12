"""Búsquedas sueltas en la API de Commons que se guardan aparte (tools/fotos_trauma_pool2.json y fotos_trauma_cand2.json)
para no pisar los ficheros que escribe fotos_trauma_lotes.py. Uso: python3 tools/fotos_trauma_extra.py 'clave|consulta' ...
(consulta que empieza por «T:» = lista de títulos separados por «;»)."""
import json, os, sys, time, urllib.parse, importlib.util
T = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(T, "fotos_trauma_buscar_lib.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
b.DELAY[0] = float(os.environ.get("ESPERA", "5"))
PO, CO = os.path.join(T, "fotos_trauma_pool2.json"), os.path.join(T, "fotos_trauma_cand2.json")
pool = json.load(open(PO)) if os.path.exists(PO) else {}
cand = json.load(open(CO)) if os.path.exists(CO) else {}
for a in sys.argv[1:]:
    k, q = a.split("|", 1)
    if q.startswith("T:"):
        d = b.get(b.API + urllib.parse.urlencode(dict(b.II, action="query", titles="|".join("File:" + t for t in q[2:].split(";")), redirects=1)))
    else:
        d = b.get(b.API + urllib.parse.urlencode(dict(b.II, action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=int(os.environ.get("LIM", "10")))))
    fs = []
    for c in b.parse(d):
        pool.setdefault(c["file"], dict(c, q=q)); fs.append(c["file"])
    cand.setdefault(k, []); cand[k] += [f for f in fs if f not in cand[k]]
    json.dump(cand, open(CO, "w"), ensure_ascii=False, indent=0); json.dump(pool, open(PO, "w"), ensure_ascii=False, indent=0)
    print("==", k, "|", q, "->", len(fs))
    for f in fs:
        v = pool[f]; print(f"  {f[:85]} | {v['license']} | {v['artist'][:20]} | {v['w']}x{v['h']} | {v['desc'][:60]}")
