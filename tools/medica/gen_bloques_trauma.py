# Genera bloques.json para el instalador de Medicapedia (_traumatolopedia): recuadro «Hoy · Traumatolopedia» en enf/ (es, en, ca).
import runpy, json, sys, html, os
from collections import defaultdict
R = os.path.dirname(os.path.abspath(__file__)); U = os.path.join(R, "..", "..")
d = runpy.run_path(os.path.join(U, "src/enlaces.py"))
T = {}
for l in open(os.path.join(U, "CATALOGO.txt"), encoding="utf-8"):
    if l.startswith("#") or "|" not in l: continue
    p = [x.strip() for x in l.split("|")]
    T[p[0] + "/" + p[3]] = (p[5], p[6], p[5], p[1] + "/" + p[4])
C = "#176b70"; C2 = "#16323d"
STY = ('<style>.tra{background:var(--papel);border:1px solid var(--linea);border-left:5px solid %s;border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}'
 '.tra p.tra-ey{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:%s}'
 '.tra h2{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}'
 '.tra p{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}'
 '.tra-btn{display:inline-block;background:%s;color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}'
 '.tra-btn:hover{background:%s}@media(prefers-color-scheme:dark){.tra p.tra-ey{color:#a6d9cd}}</style>') % (C, C, C, C2)
TX = {
 "es": dict(ey="Hoy · Traumatolopedia", h="{t}: diagnóstico y tratamiento hoy",
   p="Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes y guías actualizadas, en Traumatolopedia, nuestra enciclopedia hermana de traumatología, cirugía ortopédica y fisioterapia.",
   btn="Ver la ficha en Traumatolopedia ↗"),
 "en": dict(ey="Today · Traumatolopedia", h="{t}: diagnosis and treatment today",
   p="Symptoms, tests, current treatments and what to ask your doctor, with up-to-date sources and guidelines, in Traumatolopedia, our sister encyclopedia of orthopaedics, trauma surgery and physiotherapy.",
   btn="Read it on Traumatolopedia ↗"),
 "ca": dict(ey="Avui · Traumatolopedia", h="{t}: diagnòstic i tractament avui",
   p="Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts i guies actualitzades, a Traumatolopedia, la nostra enciclopèdia germana de traumatologia, cirurgia ortopèdica i fisioteràpia (en castellà).",
   btn="Veure la fitxa a Traumatolopedia (en castellà) ↗"),
}
I = {"es": 0, "en": 1, "ca": 2}; PRE = {"es": "", "en": "en/", "ca": "ca/"}
e = html.escape
def url(k, lang): return f"https://traumatolopedia.com/en/{T[k][3]}/" if lang == "en" else f"https://traumatolopedia.com/{k}/"
rev = defaultdict(list)
for k, v in d["MEDICA"].items():
    for m in v: rev[m].append(k)
P = {}
for lang, x in TX.items():
    for m, ks in rev.items():
        t = T[ks[0]][I[lang]] if len(ks) == 1 else (d["MEDICA_EN"][m] if lang == "en" else d["MEDICA_T"][m])
        btns = "".join(f'<a class="tra-btn" href="{url(k, lang)}" target="_blank" rel="noopener">{e(x["btn"]) if len(ks)==1 else e(T[k][I[lang]]) + " ↗"}</a>' for k in ks)
        P[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="tra" aria-label="Traumatolopedia">{STY}<p class="tra-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["h"].format(t=t))}</h2><p>{e(x["p"])}</p>{btns}</section>')
json.dump({"paginas": P}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(P), "páginas;", len(rev), "enf")
