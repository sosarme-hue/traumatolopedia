"""Busca candidatas en la API de Wikimedia Commons para cada clave de tools/fotos_trauma_consultas.txt (líneas C:).
Escribe tools/fotos_trauma_pool.json (archivo -> metadatos: autor, licencia, miniatura) y tools/fotos_trauma_cand.json
(clave -> archivos candidatos). No descarga imágenes. Guarda tras cada consulta y se puede reanudar.
Uso: python3 tools/fotos_trauma_buscar.py [clave ...]   (LIM=nº de resultados por consulta, 12 por defecto)"""
import json, os, sys, urllib.parse, importlib.util
T = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(T, "fotos_trauma_buscar_lib.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
b.DELAY[0] = 3.0
PO, CO = os.path.join(T, "fotos_trauma_pool.json"), os.path.join(T, "fotos_trauma_cand.json")
pool = json.load(open(PO)) if os.path.exists(PO) else {}
cand = json.load(open(CO)) if os.path.exists(CO) else {}
hechas = set(cand.get("_hechas", []))
Q = {}
for l in open(os.path.join(T, "fotos_trauma_consultas.txt"), encoding="utf-8"):
    l = l.strip()
    if not l or l.startswith("#"): continue
    k, *qs = l.split("|")
    Q[k] = [q[2:] for q in qs if q.startswith("C:")]
for k in sys.argv[1:] or list(Q):
    if k in cand and not os.environ.get("TODAS"): continue
    qs = Q.get(k, [])
    for q in (["(" + ") OR (".join(qs) + ")" if len(qs) > 1 else qs[0]] if qs else []):
        if q.startswith("File:"):
            d = b.get(b.API + urllib.parse.urlencode(dict(b.II, action="query", titles=q, redirects=1)))
        else:
            d = b.get(b.API + urllib.parse.urlencode(dict(b.II, action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=int(os.environ.get("LIM", "16")))))
        fs = []
        for c in b.parse(d):
            pool.setdefault(c["file"], dict(c, q=q)); fs.append(c["file"])
        cand.setdefault(k, []); cand[k] += [f for f in fs if f not in cand[k]]
        if d: hechas.add(q)
        cand["_hechas"] = sorted(hechas)
        print(k, "|", q, "->", len(fs), flush=True)
        json.dump(cand, open(CO, "w"), ensure_ascii=False, indent=0)
        json.dump(pool, open(PO, "w"), ensure_ascii=False, indent=0)
