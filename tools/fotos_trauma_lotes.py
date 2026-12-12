"""Búsqueda por lotes en la API de Wikimedia Commons con pocas peticiones (la API limita mucho a los clientes anónimos):
 - líneas «T|clave|Archivo 1.jpg|Archivo 2.jpg...»: comprueba nombres de archivo concretos, 50 por petición;
 - líneas «S|clave1,clave2|consulta»: una búsqueda (hasta 48 resultados) que se reparte entre esas claves.
Lee tools/fotos_trauma_lotes.txt y añade a tools/fotos_trauma_pool.json y tools/fotos_trauma_cand.json.
Espera 25 s entre peticiones y respeta el retry-after. Se puede reanudar."""
import json, os, time, urllib.parse, urllib.request, urllib.error, importlib.util
T = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(T, "fotos_trauma_buscar_lib.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
PO, CO = os.path.join(T, "fotos_trauma_pool.json"), os.path.join(T, "fotos_trauma_cand.json")
pool = json.load(open(PO)) if os.path.exists(PO) else {}
cand = json.load(open(CO)) if os.path.exists(CO) else {}
hechas = set(cand.get("_hechas", []))

def get(url):
    while True:
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": b.UA}), timeout=60).read()
            time.sleep(float(os.environ.get("ESPERA", "25"))); return json.loads(d)
        except urllib.error.HTTPError as e:
            ra = int(e.headers.get("retry-after") or 30) if e.code == 429 else 30
            print(e.code, time.strftime("%H:%M:%S"), ra, flush=True); time.sleep(ra + 10)
        except Exception as e:
            print("error", e, flush=True); time.sleep(30)

def guarda(keys, d, q):
    fs = []
    for c in b.parse(d):
        pool.setdefault(c["file"], dict(c, q=q)); fs.append(c["file"])
    for k in keys:
        cand.setdefault(k, []); cand[k] += [f for f in fs if f not in cand[k]]
    hechas.add(q); cand["_hechas"] = sorted(hechas)
    json.dump(cand, open(CO, "w"), ensure_ascii=False, indent=0); json.dump(pool, open(PO, "w"), ensure_ascii=False, indent=0)
    return fs

T_, S_ = [], []
for l in open(os.path.join(T, "fotos_trauma_lotes.txt"), encoding="utf-8"):
    l = l.strip()
    if not l or l.startswith("#"): continue
    t, k, *rest = l.split("|")
    if t == "T": T_ += [(k, f) for f in rest if "T:" + f not in hechas]
    elif t == "S" and rest[0] not in hechas: S_.append((k.split(","), rest[0]))
for i in range(0, len(T_), 50):
    lote = T_[i:i + 50]
    d = get(b.API + urllib.parse.urlencode(dict(b.II, action="query", titles="|".join("File:" + f for _, f in lote))))
    ok = {c["file"]: c for c in b.parse(d)}
    for k, f in lote:
        f2 = f.replace("_", " ")
        if f2 in ok:
            pool.setdefault(f2, dict(ok[f2], q="T")); cand.setdefault(k, []); cand[k] += [f2] if f2 not in cand[k] else []
        hechas.add("T:" + f)
    cand["_hechas"] = sorted(hechas)
    json.dump(cand, open(CO, "w"), ensure_ascii=False, indent=0); json.dump(pool, open(PO, "w"), ensure_ascii=False, indent=0)
    print("titulos", i, len(lote), "encontrados", len(ok), flush=True)
for keys, q in S_:
    d = get(b.API + urllib.parse.urlencode(dict(b.II, action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=48)))
    print(",".join(keys), "|", q, "->", len(guarda(keys, d, q)), flush=True)
