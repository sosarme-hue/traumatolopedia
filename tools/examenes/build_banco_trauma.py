"""Genera los bancos de medpedia.net de Traumatología y cirugía ortopédica (lotes 1-5) desde tools/exam/out/loteN.
Niveles: est = Medicina y traumatología, fis = Fisioterapia y enfermería.
Uso: python3 build_banco_trauma.py <dist> <salida_dir> [cats-traumatologia.json]
Si se da el tercer argumento, escribe ahí también las categorías (formato de medpedia: {"clave": ["ES", "EN"]})."""
import json, os, re, sys, html, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import load
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIST, OUT = sys.argv[1], sys.argv[2]
DOM = "https://traumatolopedia.com"
cfg = json.load(open(os.path.join(ROOT, "tools", "examenes", "traumatolopedia-5.json"), encoding="utf-8"))
L = {l["code"]: l for l in cfg["langs"]}
cats = {k: [v, L["en"]["cats"][k]] for k, v in L["es"]["cats"].items()}
if len(sys.argv) > 3:
    json.dump(cats, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
LEVELS = set(L["es"]["levels"])  # {"est", "fis"}
cache = {}
def info(rel):
    if rel not in cache:
        s = open(os.path.join(DIST, rel, "index.html"), encoding="utf-8").read()
        t = re.sub(r"<[^>]+>", "", html.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))).strip()
        en = re.search(r'hreflang="en" href="' + re.escape(DOM) + r'/([^"]*)"', s)
        cache[rel] = (t, en.group(1) if en else None)
    return cache[rel]
# Enunciados repetidos entre lotes: se reformulan aquí para que cada pregunta sea única en el banco ((lote, ref, enunciado ES) -> (ES, EN)).
REWORD = {}
seen = set()
for n in range(1, 6):
    qs = load(os.path.join(ROOT, "tools", "exam", "out", f"lote{n}"))
    out = []
    for q in qs:
        rw = REWORD.get((n, q["ref"], q["es"]["q"]))
        if rw: q["es"]["q"], q["en"]["q"] = rw
        assert q["cat"] in cats, q["cat"]; assert q["lvl"] in LEVELS, q["lvl"]
        t_es, en = info(q["ref"]); t_en = info(en)[0] if en else t_es
        qid = hashlib.sha1((q["ref"] + q["es"]["q"]).encode()).hexdigest()[:10]
        assert qid not in seen and q["es"]["q"] not in seen, q["es"]["q"]; seen.add(qid); seen.add(q["es"]["q"])
        out.append({"id": qid, "cat": q["cat"], "lvl": q["lvl"],
                    "es": {"q": q["es"]["q"], "o": q["es"]["o"], "x": q["es"]["x"], "url": f"{DOM}/{q['ref']}", "t": t_es},
                    "en": {"q": q["en"]["q"], "o": q["en"]["o"], "x": q["en"]["x"], "url": f"{DOM}/{en or q['ref']}", "t": t_en}})
    bid = "traumatologia" if n == 1 else f"traumatologia-l{n}"
    d = {"id": bid, "spec": "traumatologia", "lot": n, "version": "2026-12-12", "reviewer": "Alejandro Rosàs Navarro",
         "name": ["Traumatología y cirugía ortopédica", "Orthopaedics and trauma surgery"], "site": DOM, "cats": cats, "questions": out}
    if n == 1: d.pop("spec"); d.pop("lot")
    json.dump(d, open(os.path.join(OUT, bid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(bid, len(out))
