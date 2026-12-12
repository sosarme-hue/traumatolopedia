"""Traumatolopedia · páginas especiales: portada, páginas del proyecto, buscador, blog y 404."""
import html, json, os, re, unicodedata

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    """Filas de CATALOGO.txt: sección ES | sección EN | nº | slug ES | slug EN | título ES | título EN | grupo ES | grupo EN | img."""
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["pages_dir"](lang), slug + ".md")):
            g["simple_page"](lang, slug, search)
    blog(lang, g, search)
    es_ = lang == "es"
    sp = "buscar/index.html" if es_ else "en/search/index.html"
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Traumatolopedia" if es_ else "Search Traumatolopedia") + '</h1>'
            '<p class="lead">' + ("Escribe un síntoma, una lesión, una enfermedad, una prueba, un tratamiento o una sigla (LCA, RM, AINE, TC…). Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a symptom, an injury, a condition, a test, a treatment or an abbreviation (ACL, MRI, NSAID, CT…). It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Traumatolopedia" if es_ else "Search Traumatolopedia", body, alt=("en/search/index.html" if es_ else "buscar/index.html")))
    home(lang, g, allsec)
    if lang == "es":
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


# ---------- Portada (sobre el diseño de Alex: /home/user/ref/trauma-home.html, con las ampliaciones pedidas) ----------
# Criterio de portada aligerada (el de la red): tres accesos junto al buscador, bloques de pocas fichas destacadas
# con enlace a la sección completa, recuentos explicados y la red de webs solo una vez (en la portada, no en el pie).

# Las 6 regiones anatómicas: (id, título ES, título EN, fichas de anatomía, grupos de lesiones, grupos/sección de enfermedades,
# fichas de lesiones destacadas, fichas de enfermedades destacadas, síntomas)
REGIONS = [
    ("hombro", "Hombro y brazo", "Shoulder and upper arm", ["anatomia/anatomia-del-hombro"],
     [("lesiones", "Hombro y brazo")], [("enfermedades", "Hombro")],
     ["lesiones/luxacion-de-hombro", "lesiones/rotura-del-manguito-rotador", "lesiones/fractura-del-humero-proximal"],
     ["enfermedades/tendinopatia-del-manguito-rotador-y-sindrome-subacromial", "enfermedades/hombro-congelado", "enfermedades/artrosis-de-hombro"],
     ["sintomas/dolor-de-hombro"]),
    ("mano", "Codo, muñeca y mano", "Elbow, wrist and hand", ["anatomia/anatomia-del-codo", "anatomia/anatomia-de-la-muneca-y-el-carpo", "anatomia/anatomia-de-la-mano"],
     [("lesiones", "Codo, antebrazo, muñeca y mano")], [("enfermedades", "Codo, muñeca y mano")],
     ["lesiones/fractura-de-la-extremidad-distal-del-radio", "lesiones/fractura-de-escafoides", "lesiones/lesiones-de-los-tendones-de-la-mano"],
     ["enfermedades/epicondilitis", "enfermedades/sindrome-del-tunel-carpiano", "enfermedades/rizartrosis"],
     ["sintomas/dolor-de-codo", "sintomas/dolor-de-muneca-y-mano"]),
    ("columna", "Columna vertebral", "Spine", ["anatomia/anatomia-de-la-columna-cervical", "anatomia/anatomia-de-la-columna-lumbar"],
     [("lesiones", "Columna y pelvis")], [("columna", None)],
     ["lesiones/esguince-cervical-y-latigazo-cervical", "lesiones/fracturas-vertebrales", "lesiones/lesion-medular-traumatica"],
     ["columna/lumbalgia-inespecifica", "columna/hernia-discal-lumbar", "columna/cervicalgia"],
     ["sintomas/dolor-de-cuello", "sintomas/dolor-lumbar"]),
    ("cadera", "Cadera y pelvis", "Hip and pelvis", ["anatomia/anatomia-de-la-pelvis-y-la-cadera"],
     [("lesiones", "Cadera y muslo")], [("enfermedades", "Cadera")],
     ["lesiones/fractura-de-cadera-en-la-persona-mayor", "lesiones/fracturas-de-pelvis-y-acetabulo", "lesiones/luxacion-de-cadera"],
     ["enfermedades/artrosis-de-cadera", "enfermedades/sindrome-doloroso-del-trocanter-mayor", "enfermedades/choque-femoroacetabular-y-lesiones-del-labrum"],
     ["sintomas/dolor-de-cadera-e-ingle"]),
    ("rodilla", "Rodilla", "Knee", ["anatomia/anatomia-de-la-rodilla"],
     [("lesiones", "Rodilla y pierna")], [("enfermedades", "Rodilla")],
     ["lesiones/rotura-del-ligamento-cruzado-anterior", "lesiones/rotura-de-menisco", "lesiones/luxacion-de-rotula"],
     ["enfermedades/artrosis-de-rodilla", "enfermedades/dolor-femororrotuliano", "enfermedades/tendinopatia-rotuliana"],
     ["sintomas/dolor-de-rodilla"]),
    ("pie", "Tobillo y pie", "Ankle and foot", ["anatomia/anatomia-del-tobillo-y-el-pie"],
     [("lesiones", "Tobillo y pie")], [("enfermedades", "Tobillo y pie")],
     ["lesiones/esguince-de-tobillo", "lesiones/fracturas-de-tobillo", "lesiones/rotura-del-tendon-de-aquiles"],
     ["enfermedades/fascitis-plantar", "enfermedades/hallux-valgus", "enfermedades/tendinopatia-aquilea"],
     ["sintomas/dolor-de-tobillo", "sintomas/dolor-en-el-talon"]),
]
# Láminas anatómicas (tools/ilustraciones/laminas.json): orden en la galería, título corto y lesiones o enfermedades frecuentes de cada región
PLATE_ORDER = ["rodilla", "hombro", "lumbar", "cervical", "codo", "cadera", "tobillo", "carpo", "mano"]
PLATE_INFO = {
    "rodilla": ("Rodilla", "Knee", ["lesiones/rotura-del-ligamento-cruzado-anterior", "lesiones/rotura-de-menisco", "enfermedades/artrosis-de-rodilla"]),
    "hombro": ("Hombro", "Shoulder", ["enfermedades/tendinopatia-del-manguito-rotador-y-sindrome-subacromial", "lesiones/luxacion-de-hombro", "enfermedades/hombro-congelado"]),
    "lumbar": ("Columna lumbar", "Lumbar spine", ["columna/lumbalgia-inespecifica", "columna/hernia-discal-lumbar", "columna/estenosis-de-canal-lumbar"]),
    "cervical": ("Columna cervical", "Cervical spine", ["columna/cervicalgia", "columna/hernia-discal-cervical-y-radiculopatia-cervical", "lesiones/esguince-cervical-y-latigazo-cervical"]),
    "codo": ("Codo", "Elbow", ["enfermedades/epicondilitis", "enfermedades/atrapamiento-del-nervio-cubital-en-el-codo", "lesiones/fractura-de-la-cabeza-del-radio"]),
    "cadera": ("Cadera", "Hip", ["lesiones/fractura-de-cadera-en-la-persona-mayor", "enfermedades/artrosis-de-cadera", "enfermedades/sindrome-doloroso-del-trocanter-mayor"]),
    "tobillo": ("Tobillo y pie", "Ankle and foot", ["lesiones/esguince-de-tobillo", "lesiones/rotura-del-tendon-de-aquiles", "enfermedades/fascitis-plantar"]),
    "carpo": ("Muñeca y carpo", "Wrist and carpus", ["lesiones/fractura-de-escafoides", "lesiones/fractura-de-la-extremidad-distal-del-radio", "enfermedades/sindrome-del-tunel-carpiano"]),
    "mano": ("Mano", "Hand", ["enfermedades/dedo-en-resorte", "enfermedades/rizartrosis", "lesiones/lesiones-de-los-tendones-de-la-mano"]),
}
SOURCES = [("SECOT", "Sociedad Española de Cirugía Ortopédica y Traumatología.", "Spanish Society of Orthopaedic Surgery and Traumatology.", "https://www.secot.es/"),
           ("AAOS · OrthoInfo", "Información para pacientes de la Academia Americana de Cirujanos Ortopédicos.", "Patient information from the American Academy of Orthopaedic Surgeons.", "https://orthoinfo.aaos.org/"),
           ("NICE", "Guías del Reino Unido: lumbalgia y ciática, artrosis, fractura de cadera, osteoporosis, fracturas…", "UK guidance: low back pain and sciatica, osteoarthritis, hip fracture, osteoporosis, fractures…", "https://www.nice.org.uk/"),
           ("AO Surgery Reference", "Referencia de la Fundación AO sobre el tratamiento de las fracturas.", "The AO Foundation's reference on fracture management.", "https://surgeryreference.aofoundation.org/"),
           ("Cochrane Library", "Revisiones sistemáticas de las pruebas sobre tratamientos.", "Systematic reviews of the evidence on treatments.", "https://www.cochranelibrary.com/")]
HERO_SVG = '''<svg viewBox="0 0 460 430" role="img" aria-labelledby="ofig-t"><title id="ofig-t">@@T@@</title><defs><linearGradient id="ofig-g" x2="1" y2="1"><stop stop-color="#b5d8ce"/><stop offset="1" stop-color="#e4eeea"/></linearGradient></defs><circle cx="235" cy="215" r="175" fill="url(#ofig-g)"/><g fill="none" stroke="#b6c8c3" stroke-width="1"><circle cx="235" cy="215" r="140"/><path d="M30 215h410M235 20v390"/><path d="M90 90l290 260M80 350L390 90" stroke-dasharray="4 8"/></g><g stroke="#204f5a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M231 112l-10 94 31 71M231 128l-66 47-53 53M232 129l59 38 57-40M221 205l-54 76-28 92M251 277l67 28 39 61"/></g><circle cx="239" cy="68" r="29" fill="#204f5a"/><g fill="#f8faf5" stroke="#217c79" stroke-width="4"><circle cx="231" cy="128" r="11"/><circle cx="165" cy="175" r="10"/><circle cx="291" cy="167" r="10"/><circle cx="221" cy="205" r="13"/><circle cx="167" cy="281" r="11"/><circle cx="252" cy="277" r="11"/><circle cx="318" cy="305" r="10"/></g><g fill="#b4793c"><circle cx="90" cy="130" r="5"/><circle cx="375" cy="220" r="5"/><circle cx="85" cy="310" r="5"/></g><g stroke="#b4793c" fill="none"><path d="M90 130h45l70 2M375 220h-57l-75-15M85 310h35l34-26"/></g><text x="33" y="410" fill="#51736f" font-size="11" letter-spacing="3">@@L@@</text></svg>'''


def img_file(base):
    """Archivo real de assets/img/<base>.<ext> (svg, png, jpg o webp) o None: el build no falla si aún no está."""
    for ext in ("svg", "png", "jpg", "webp"):
        if os.path.exists(os.path.join(ROOT, "assets", "img", f"{base}.{ext}")):
            return f"{base}.{ext}"
    return None


def img_wh(fn, default=None):
    if not fn:
        return default
    fp = os.path.join(ROOT, "assets", "img", fn)
    try:
        if fn.endswith(".svg"):
            head = open(fp, encoding="utf-8").read(4000)
            m = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', head)
            return (round(float(m.group(1))), round(float(m.group(2)))) if m else default
        from PIL import Image
        with Image.open(fp) as im:
            return im.size
    except Exception:
        return default


def home(lang, g, allsec):
    E = g["esc"]
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    path = "" if es else "en/"
    r = "./" if es else "../"
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))
    ES_ITEMS = {sec: {i["slug"] for i in its} for sec, its in g["ALLSEC_ES"].items()}
    cat = catalogo()
    row_of = {(row[0], row[3]): row for row in cat}
    count = lambda sec: sum(1 for row in cat if row[0] == sec)
    from urllib.parse import quote
    S_MENU = {a[0]: b[2] for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang])}
    S_SHORT = {a[0]: b[1] for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang])}
    exams_url = ("examenes/" if es else "exams/") if ("examenes" if es else "exams") in g["avail"](lang) else g["EXAMS_MP"]

    def link(ses, slug):
        """(url relativa desde la portada, solo en español) o (None, False) si la ficha aún no está publicada."""
        es_ok = slug in ES_ITEMS.get(ses, set())
        if es:
            return (f"{ses}/{slug}/", False) if es_ok else (None, False)
        en = g["PAIR"].get(f"{ses}/{slug}/")
        if en and en.split("/")[0] in g["avail"]("en"):
            return en, False
        return (f"../{ses}/{slug}/", True) if es_ok else (None, False)

    def sec_ok(ses):
        return (ses in g["avail"]("es")) if es else (S_EN[ses] in g["avail"]("en") or ses in g["avail"]("es"))

    def sec_url(ses, anchor=""):
        """Índice de la sección (con su ancla de grupo si se pide); si aún no tiene fichas, el buscador con su nombre."""
        if es and ses in g["avail"]("es"):
            return f"{ses}/{anchor}"
        if not es and S_EN[ses] in g["avail"]("en"):
            return f"{S_EN[ses]}/{anchor}"
        if not es and ses in g["avail"]("es"):
            return f"../{ses}/{anchor}"
        return ("buscar/?q=" if es else "search/?q=") + quote(S_MENU[ses])

    def row(ref):
        ses, slug = ref.split("/")
        rw = row_of.get((ses, slug))
        if rw is None:
            print(f"Aviso (portada): {ref} no está en CATALOGO.txt")
        return rw

    def title(ref):
        rw = row(ref)
        return (rw[5] if es else rw[6]) if rw else ref

    def alink(ref, text=None, cls=""):
        """Enlace a una ficha del catálogo; si aún no está publicada, al buscador con su título; si no existe, nada."""
        rw = row(ref)
        if rw is None:
            return ""
        u, es_only = link(rw[0], rw[3])
        c = f' class="{cls}"' if cls else ""
        t = E(text or title(ref))
        if u:
            return f'<a{c} href="{u}"' + (' hreflang="es"' if es_only else "") + f'>{t}' + (' <small>(ES)</small>' if es_only else "") + '</a>'
        return f'<a{c} href="{("buscar/?q=" if es else "search/?q=") + quote(rw[5] if es else rw[6])}">{t}</a>'

    def links(refs, cls="otopic"):
        return "".join(alink(x, cls=cls) for x in refs)

    groups = {}
    for rw in cat:
        groups.setdefault(f"{rw[0]}|{rw[7]}", []).append(rw)

    def gcount(ses, ge):
        return count(ses) if ge is None else len(groups.get(f"{ses}|{ge}", []))

    def gname(ses, ge):
        rows = groups.get(f"{ses}|{ge}", [])
        return (ge if es else rows[0][8]) if rows else (ge or S_SHORT[ses])

    def ganchor(ses, ge):
        return f"#{slugify(gname(ses, ge) if not es else ge)}" if ge and sec_ok(ses) else ""

    # ----- cifras calculadas del catálogo (y explicadas) -----
    n_all = len(cat)
    n_secs = len(g["SECTIONS"]["es"])
    n = {s[0]: count(s[0]) for s in g["SECTIONS"]["es"]}
    n_reg = len(REGIONS)
    n_region_items = sum(gcount(s, ge) for rg in REGIONS for s, ge in rg[4] + rg[5]) + sum(len(rg[3]) for rg in REGIONS)

    def more(ses, txt_es, txt_en):
        return f'<a class="ocardmore" href="{sec_url(ses)}">{L(txt_es, txt_en)}</a>'

    zoom_t = L("Lámina anatómica", "Anatomical plate")

    # ----- héroe -----
    chips = [("Lumbalgia", "Low back pain", "columna/lumbalgia-inespecifica"), ("Rotura de menisco", "Meniscal tear", "lesiones/rotura-de-menisco"),
             ("Manguito rotador", "Rotator cuff", "enfermedades/tendinopatia-del-manguito-rotador-y-sindrome-subacromial"), ("Esguince de tobillo", "Ankle sprain", "lesiones/esguince-de-tobillo"),
             ("Prótesis de rodilla", "Knee replacement", "tratamientos/protesis-de-rodilla")]
    chips_h = "".join(alink(ref, L(a, b)) for a, b, ref in chips)
    svg = HERO_SVG.replace("@@T@@", L("Ilustración conceptual del movimiento humano: una figura en marcha con sus articulaciones señaladas", "Conceptual illustration of human movement: a walking figure with its joints marked")).replace("@@L@@", L("MOVIMIENTO · EQUILIBRIO · RECUPERACIÓN", "MOVEMENT · BALANCE · RECOVERY"))
    knee_alt = L("Ilustración anatómica de la rodilla vista de frente, con una vista lateral en el recuadro: fémur, tibia, peroné y rótula, cartílago articular, meniscos, ligamentos cruzados anterior y posterior y ligamentos colaterales", "Anatomical illustration of the knee seen from the front, with a side view in the inset: femur, tibia, fibula and patella, articular cartilage, menisci, anterior and posterior cruciate ligaments and collateral ligaments")
    fig = (f'<figure class="ofig ofig-img"><p class="eyebrow">{L("Del hueso al movimiento", "From bone to movement")}</p>'
           f'<div class="ofig-pic"><img src="{r}assets/img/hero-rodilla.jpg" srcset="{r}assets/img/hero-rodilla-900.jpg 900w, {r}assets/img/hero-rodilla.jpg 1672w" sizes="(max-width:760px) 100vw, 560px" width="1672" height="941" alt="{E(knee_alt)}" fetchpriority="high"></div>'
           f'<figcaption>{L("La rodilla: fémur, tibia, rótula, meniscos y ligamentos cruzados y colaterales. Las láminas anatómicas de cada región, más abajo.", "The knee: femur, tibia, patella, menisci and the cruciate and collateral ligaments. The anatomical plates for each region are further down.")}</figcaption></figure>')
    stats = [(str(n_reg), L("regiones anatómicas: hombro y brazo; codo, muñeca y mano; columna; cadera y pelvis; rodilla; tobillo y pie", "anatomical regions: shoulder and arm; elbow, wrist and hand; spine; hip and pelvis; knee; ankle and foot")),
             (str(n_all), L(f"fichas en {n_secs} secciones, cada una en español y en inglés", f"articles in {n_secs} sections, each in Spanish and English")),
             (str(n["fisioterapia-y-ortopedia"]), L("fichas de fisioterapia, rehabilitación y ortopedia técnica", "articles on physiotherapy, rehabilitation and orthotics")),
             ("1.000" if es else "1,000", L("preguntas tipo test en 5 exámenes de 200, en Medpedia", "multiple-choice questions in 5 exams of 200, on Medpedia"))]
    stats_h = "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    hero = (f'<section class="ohero" id="inicio"><div class="wrap"><div class="ohero-grid"><div><p class="eyebrow">{L("Traumatología y cirugía ortopédica", "Orthopaedics and trauma surgery")}</p>'
            f'<h1>{L("Comprender el movimiento.<br><em>Recuperar la función.</em>", "Understand movement.<br><em>Restore function.</em>")}</h1>'
            f'<p class="olead">{L("Huesos, articulaciones, músculos, tendones y ligamentos. Una mirada completa a las lesiones, sus tratamientos y el camino hacia la recuperación, con la fisioterapia y la rehabilitación en primer plano. Para pacientes, estudiantes y profesionales, con fuentes científicas citadas.", "Bones, joints, muscles, tendons and ligaments. Explore injuries, treatment options and the path to recovery, with physiotherapy and rehabilitation to the fore. For patients, students and professionals, with cited scientific sources.")}</p>'
            f'<form class="search" id="hero-search" role="search"><label class="olabel" for="hero-q">{L("¿Qué quieres comprender?", "What would you like to understand?")}</label>'
            f'<div class="osearch"><input id="hero-q" type="search" placeholder="{L("Rodilla, lumbalgia, resonancia…", "Knee, back pain, MRI…")}" autocomplete="off"><button type="submit">{L("Buscar", "Search")}</button></div></form>'
            f'<div class="oroutes3"><a href="{sec_url("sintomas")}"><b>{L("Empezar por lo que notas", "Start with what you feel")}</b><span>{L("Dolor, hinchazón, rigidez, hormigueo… qué puede significar", "Pain, swelling, stiffness, tingling… what it may mean")}</span></a>'
            f'<a href="{"temas/" if es else "topics/"}"><b>{L("Consultar una lesión o un tratamiento", "Look up an injury or a treatment")}</b><span>{L("Todas las secciones y sus fichas", "Every section and its articles")}</span></a>'
            f'<a href="{exams_url}"><b>{L("Practicar preguntas de traumatología", "Practise orthopaedics questions")}</b><span>{L("Tipo test con explicación y la ficha para repasar", "Multiple choice with explanations and the article to revise")}</span></a></div>'
            f'<div class="ochips">{chips_h}</div>'
            f'<div class="oa11y" role="group" aria-label="{L("Lectura accesible", "Accessible reading")}"><span class="oa11y-t"><b aria-hidden="true">Aa</b> {L("Lectura accesible", "Accessible reading")}</span>'
            f'<button type="button" data-a11y="fs-" aria-label="{L("Reducir el texto", "Smaller text")}">A−</button><span class="a11yv" aria-live="polite">100 %</span><button type="button" data-a11y="fs+" aria-label="{L("Aumentar el texto", "Larger text")}">A+</button>'
            f'<button type="button" data-a11y="hc" aria-pressed="false">{L("Alto contraste", "High contrast")}</button><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animaciones", "Stop animations")}</button></div>'
            f'<p class="onote">{L("Información para comprender y decidir con tu profesional. No diagnostica ni sustituye una exploración, y no da pautas ni programas de ejercicio individuales.", "Information to support understanding and shared decisions. It does not diagnose or replace an examination, and gives no individual regimens or exercise programmes.")}</p></div>'
            f'<div class="ohero-side">{fig}<div class="ostats ostats-side">{stats_h}</div></div></div></div></section>')

    # ----- regiones: cada región, todo el recorrido -----
    reg_h = ""
    for i, (rid, te, tn, anat, les_g, enf_g, les, enf, sin) in enumerate(REGIONS, 1):
        n_les = sum(gcount(s, ge) for s, ge in les_g)
        n_enf = sum(gcount(s, ge) for s, ge in enf_g)
        les_more = " · ".join(f'<a href="{sec_url(s, ganchor(s, ge))}">{L(f"Las {gcount(s, ge)} lesiones →", f"All {gcount(s, ge)} injuries →")}</a>' for s, ge in les_g)
        enf_more = " · ".join(f'<a href="{sec_url(s, ganchor(s, ge))}">' + (L(f"Las {gcount(s, ge)} fichas de columna →", f"All {gcount(s, ge)} spine articles →") if s == "columna" else L(f"Las {gcount(s, ge)} enfermedades →", f"All {gcount(s, ge)} conditions →")) + '</a>' for s, ge in enf_g)
        reg_h += (f'<article class="oregion" id="region-{rid}"><div class="oregtop"><span class="on" aria-hidden="true">{i:02d}</span><span class="ocnt">{n_les + n_enf + len(anat)} {L("fichas", "articles")}</span></div>'
                  f'<h3>{E(L(te, tn))}</h3>'
                  f'<p class="oregk">{L("Anatomía", "Anatomy")}</p><div class="oreglinks">{links(anat)}</div>'
                  f'<p class="oregk">{L("Lesiones", "Injuries")}</p><div class="oreglinks">{links(les)}</div><p class="oregmore">{les_more}</p>'
                  f'<p class="oregk">{L("Enfermedades", "Conditions") if enf_g[0][0] != "columna" else L("Enfermedades de la columna", "Spinal conditions")}</p><div class="oreglinks">{links(enf)}</div><p class="oregmore">{enf_more}</p>'
                  f'<p class="oregsin">{L("Si empieza por un síntoma:", "If it starts with a symptom:")} {" · ".join(alink(x) for x in sin)}</p></article>')

    # galería de láminas (solo las que existen en el idioma de la página)
    lam = [e for e in g["laminas"]() if e["_f"][lang]]
    base_reg = lambda e: re.sub(r"\d+$", "", str(e.get("region", "")))
    primary = [e for e in lam if not re.search(r"\d$", str(e.get("region", "")))]
    shown = {base_reg(e) for e in primary}
    primary += [e for e in lam if re.search(r"\d$", str(e.get("region", ""))) and base_reg(e) not in shown and not shown.add(base_reg(e))]
    primary.sort(key=lambda e: (PLATE_ORDER.index(base_reg(e)) if base_reg(e) in PLATE_ORDER else 99, str(e.get("region"))))
    plates_h = ""
    for e in primary:
        rk = base_reg(e)
        info = PLATE_INFO.get(rk, (rk.capitalize(), rk.capitalize(), []))
        fn = e["_f"][lang]
        w, h = img_wh(fn, (e.get("w") or 1200, e.get("h") or 900))
        t = e.get("titulo_" + lang) or L(info[0], info[1])
        alt = e.get("alt_" + lang) or t
        ficha = e["ficha"]
        fl = alink(ficha, L(info[0], info[1])) if row(ficha) else E(L(info[0], info[1]))
        rel = " · ".join(x for x in (alink(x) for x in info[2]) if x)
        cred = g["lam_credit"](e, lang)
        plates_h += (f'<figure class="oplate"><button type="button" class="oplate-zoom" data-zoom="{r}assets/img/{fn}" data-zoom-title="{E(t)}" data-zoom-alt="{E(alt)}" aria-label="{E(L("Ampliar la lámina: ", "Enlarge the plate: ") + t)}">'
                     f'<img src="{r}assets/img/{fn}" width="{w}" height="{h}" alt="{E(alt)}" loading="lazy" decoding="async"><span class="oplate-z" aria-hidden="true">{L("Ampliar", "Enlarge")} ⤢</span></button>'
                     f'<figcaption><h4>{fl}</h4><p class="oplate-t">{E(t)}</p>' + (f'<p class="oplate-rel"><b>{L("Lesiones y enfermedades frecuentes", "Common injuries and conditions")}:</b> {rel}</p>' if rel else "") + f'<p class="ocredit">{cred}</p></figcaption></figure>')
    gallery = (f'<div class="ogallery" id="laminas"><div class="ohead"><div><span class="oalabel">{L("Anatomía en láminas", "Anatomy plates")}</span><h3 class="osub">{L("Ver la región antes de leer la lesión.", "See the region before reading about the injury.")}</h3></div>'
               f'<p>{L("Láminas de atlas con licencia libre, rotuladas en castellano. Pulsa una para ampliarla; el título lleva a su ficha de anatomía y debajo están las lesiones y enfermedades más frecuentes de esa región.", "Atlas plates under free licences, labelled in English. Select one to enlarge it; the title leads to its anatomy article, with the most common injuries and conditions of that region below.")}</p></div>'
               f'<div class="oplates4">{plates_h}</div></div>') if plates_h else ""
    regiones = (f'<section class="osec" id="regiones"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Explora por anatomía", "Explore by anatomy")}</p><h2>{L("Cada región.<br>Todo el recorrido.", "Every region.<br>The whole journey.")}</h2></div>'
                f'<p>{L(f"Del síntoma a la exploración, de las opciones de tratamiento a la recuperación. Seis regiones con su anatomía, sus lesiones y sus enfermedades más frecuentes: {n_region_items} fichas en total, más las generales de fracturas, hueso, infancia y deporte.", f"From symptoms and examination to treatment choices and recovery. Six regions with their anatomy and their most common injuries and conditions: {n_region_items} articles in all, plus the general ones on fractures, bone, children and sport.")}</p></div>'
                f'<div class="oregions">{reg_h}</div>{gallery}'
                f'<p class="omore oseclinks"><a href="{sec_url("anatomia")}">{L(f"Las {n["anatomia"]} fichas de anatomía y prevención →", f"All {n["anatomia"]} anatomy and prevention articles →")}</a> · <a href="{sec_url("lesiones")}">{L(f"Las {n["lesiones"]} lesiones y fracturas →", f"All {n["lesiones"]} injuries and fractures →")}</a> · '
                f'<a href="{sec_url("enfermedades")}">{L(f"Las {n["enfermedades"]} enfermedades →", f"All {n["enfermedades"]} conditions →")}</a> · <a href="{sec_url("columna")}">{L(f"Las {n["columna"]} fichas de columna →", f"All {n["columna"]} spine articles →")}</a></p></div></section>')

    # ----- síntomas -----
    sym = ["sintomas/dolor-lumbar", "sintomas/dolor-de-rodilla", "sintomas/dolor-de-hombro", "sintomas/dolor-de-cuello", "sintomas/articulacion-hinchada", "sintomas/rigidez-articular",
           "sintomas/rodilla-que-falla-o-se-bloquea", "sintomas/hormigueo-y-adormecimiento-en-la-mano", "sintomas/perdida-de-fuerza-en-un-brazo-o-una-pierna", "sintomas/cojera"]
    sintomas = (f'<section class="osec oband" id="sintomas"><div class="wrap ocols"><div><p class="eyebrow">{L("Empezar por lo que notas", "Start with what you feel")}</p><h2>{L("Un síntoma no es<br>un diagnóstico.", "A symptom is not<br>a diagnosis.")}</h2>'
                f'<p class="omuted">{L("Comprender el contexto, reconocer las limitaciones de una búsqueda y preparar una consulta mejor informada. Cada ficha de síntomas explica qué puede significar, qué signos de alarma no hay que dejar pasar y quién debe valorarlo.", "Understand the context and the limits of an online search, and prepare for a better-informed consultation. Each symptom article explains what it may mean, which warning signs must not be ignored and who should assess it.")}</p>'
                f'<p class="omore"><a href="{sec_url("sintomas")}">{L(f"Los {n["sintomas"]} síntomas →", f"All {n["sintomas"]} symptoms →")}</a></p></div><div class="opills">{links(sym, "opill")}</div></div></section>')

    # ----- aviso de seguridad -----
    aviso = (f'<section class="osec osafe" id="urgencias"><div class="wrap"><div class="onotice-urg"><p class="eyebrow">{L("Seguridad antes que búsqueda", "Safety before searching")}</p>'
             f'<h2>{L("Si sospechas una urgencia, no esperes a terminar de leer.", "If you suspect an emergency, do not wait to finish reading.")}</h2>'
             f'<p>{L("Ante un traumatismo grave, un sangrado importante, un hueso que asoma por una herida, una extremidad fría o pálida, un dolor que no para de aumentar bajo un yeso, una pérdida nueva de fuerza o sensibilidad, o un dolor de espalda con alteración nueva del control de la orina o las heces o adormecimiento en la zona genital, busca atención urgente. Una articulación muy dolorosa, caliente e hinchada con fiebre y el dolor de cadera de una persona mayor que no puede apoyar tras una caída también requieren valoración urgente. Llama al 112 ante una emergencia. Esta portada no evalúa ni clasifica tu caso.", "Seek urgent care for major trauma, significant bleeding, a bone showing through a wound, a cold or pale limb, pain that keeps getting worse under a cast, new weakness or loss of sensation, or back pain with new bladder or bowel problems or numbness around the genitals. A very painful, hot, swollen joint with fever and hip pain in an older person who cannot bear weight after a fall also need urgent assessment. In an emergency, call your local emergency number (112 in the EU, 999 in the UK). This page does not assess or triage your situation.")}</p>'
             f'<p class="olinks">{alink("urgencias/primeros-auxilios-ante-una-fractura-o-una-luxacion")} · {alink("urgencias/sindrome-compartimental-agudo")} · {alink("urgencias/dolor-de-espalda-con-senales-de-alarma")} · {alink("urgencias/caida-en-la-persona-mayor")} · '
             f'<a href="{sec_url("urgencias")}"><b>{L(f"Las {n["urgencias"]} urgencias traumatológicas →", f"All {n["urgencias"]} orthopaedic emergencies →")}</b></a></p></div></div></section>')

    # ----- fisioterapia, rehabilitación y ortopedia: apartado propio -----
    FIS = [("Principios de la rehabilitación", "Qué hace cada profesional, el ejercicio terapéutico, la fuerza, la educación en dolor, la terapia manual y los agentes físicos, con lo que se sabe de cada uno.", "What each professional does, therapeutic exercise, strength, pain education, manual therapy and physical agents, and what is known about each.",
            ["fisioterapia-y-ortopedia/que-es-la-fisioterapia-y-cuando-ayuda", "fisioterapia-y-ortopedia/medicina-fisica-y-rehabilitacion-el-medico-rehabilitador", "fisioterapia-y-ortopedia/ejercicio-terapeutico", "fisioterapia-y-ortopedia/educacion-en-dolor-y-movimiento"]),
           ("Rehabilitación paso a paso", "Fases, criterios para progresar y tiempos orientativos tras una prótesis, una fractura o una reconstrucción de ligamentos, y ejercicio para la espalda y la artrosis.", "Stages, criteria for progressing and approximate timescales after a joint replacement, a fracture or ligament reconstruction, and exercise for the back and osteoarthritis.",
            ["fisioterapia-y-ortopedia/rehabilitacion-tras-una-protesis-de-rodilla", "fisioterapia-y-ortopedia/rehabilitacion-tras-la-reconstruccion-del-ligamento-cruzado-anterior", "fisioterapia-y-ortopedia/rehabilitacion-tras-una-fractura-de-cadera", "fisioterapia-y-ortopedia/ejercicio-para-la-lumbalgia"]),
           ("Ortopedia técnica y ayudas", "Órtesis, plantillas, prótesis de miembro, bastones y andadores, cuidados del yeso y adaptaciones del hogar: para qué sirven y cuándo no.", "Braces, insoles, limb prostheses, sticks and walkers, cast care and home adaptations: what they are for and when they are not needed.",
            ["fisioterapia-y-ortopedia/ortesis-ferulas-collarines-corses-y-rodilleras", "fisioterapia-y-ortopedia/plantillas-y-calzado-terapeutico", "fisioterapia-y-ortopedia/bastones-muletas-andadores-y-sillas-de-ruedas", "fisioterapia-y-ortopedia/yesos-y-ferulas-cuidados-en-casa"])]
    fis_cards = ""
    for ge, da, db, refs in FIS:
        nn = gcount("fisioterapia-y-ortopedia", ge)
        fis_cards += (f'<div class="ocard"><div class="ocardtop"><span class="otag">{E(S_SHORT["fisioterapia-y-ortopedia"])}</span><span class="ocnt">{nn} {L("fichas", "articles")}</span></div>'
                      f'<h3>{E(gname("fisioterapia-y-ortopedia", ge))}</h3><p>{E(L(da, db))}</p><div class="otopics one">{links(refs)}</div>'
                      f'<a class="ocardmore" href="{sec_url("fisioterapia-y-ortopedia", ganchor("fisioterapia-y-ortopedia", ge))}">{L("Ver el grupo completo →", "See the whole group →")}</a></div>')
    who = [(L("Fisioterapeuta", "Physiotherapist"), L("Ejercicio terapéutico, terapia manual, educación y agentes físicos.", "Therapeutic exercise, manual therapy, education and physical agents.")),
           (L("Médico rehabilitador", "Rehabilitation physician"), L("Valoración funcional, prescripción de la rehabilitación, órtesis, prótesis y ayudas.", "Functional assessment, rehabilitation prescription, orthoses, prostheses and aids.")),
           (L("Terapeuta ocupacional", "Occupational therapist"), L("Actividades de la vida diaria, férulas de mano y adaptación del entorno.", "Daily activities, hand splints and adapting the environment.")),
           (L("Técnico ortopédico", "Orthotist"), L("Fabrica y adapta órtesis, plantillas y prótesis.", "Makes and fits braces, insoles and prostheses.")),
           (L("Podólogo y enfermería", "Podiatrist and nursing"), L("El pie, las curas, los yesos, la prevención de la trombosis y la educación.", "The foot, wound care, casts, clot prevention and education."))]
    who_h = "".join(f'<div><b>{E(a)}</b>{E(b)}</div>' for a, b in who)
    fisio = (f'<section class="osec ofis" id="fisioterapia"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Apartado propio · Fisioterapia, rehabilitación y ortopedia", "A section of its own · Physiotherapy, rehabilitation and orthotics")}</p>'
             f'<h2>{L("Recuperar la función,<br>paso a paso.", "Restoring function,<br>step by step.")}</h2></div>'
             f'<p>{L(f"En la mayoría de los problemas del aparato locomotor, el ejercicio y la educación son la base del tratamiento. {n["fisioterapia-y-ortopedia"]} fichas sobre cómo se recupera la función: qué hace cada profesional, qué técnicas tienen pruebas a favor, cómo se progresa tras una lesión o una cirugía y qué ayudas técnicas sirven de verdad.", f"In most musculoskeletal problems, exercise and education are the basis of treatment. {n["fisioterapia-y-ortopedia"]} articles on how function is restored: what each professional does, which techniques have evidence behind them, how to progress after an injury or surgery and which aids genuinely help.")}</p></div>'
             f'<div class="ocards3">{fis_cards}</div><div class="owho">{who_h}</div>'
             f'<p class="oactions"><a class="obtn primary" href="{sec_url("fisioterapia-y-ortopedia")}">{L(f"Ir a Fisioterapia y ortopedia ({n["fisioterapia-y-ortopedia"]} fichas)", f"Go to Physiotherapy and orthotics ({n["fisioterapia-y-ortopedia"]} articles)")}</a>'
             f' <a class="obtn" href="{sec_url("deporte")}">{L("Deporte y vuelta a la actividad", "Sport and return to activity")}</a></p></div></section>')

    # ----- crecer, practicar deporte, cuidar el hueso -----
    BEY = [("infantil", None, "Ortopedia infantil", "Paediatric orthopaedics", "Cadera, pies, marcha, crecimiento, fracturas del niño y cuándo una cojera es urgente.", "Hips, feet, gait, growth, children's fractures and when a limp is urgent.",
            ["infantil/displasia-del-desarrollo-de-la-cadera", "infantil/pie-plano-infantil", "infantil/sinovitis-transitoria-de-cadera", "infantil/fracturas-en-los-ninos-y-lesiones-del-cartilago-de-crecimiento", "infantil/pronacion-dolorosa", "infantil/enfermedad-de-osgood-schlatter-y-apofisitis"]),
           ("deporte", None, "Deporte y sobrecarga", "Sport and overuse", "Prevención, lesiones musculares, lesiones por deporte y la vuelta al deporte con criterios.", "Prevention, muscle injuries, sport-specific injuries and returning to sport with clear criteria.",
            ["deporte/lesiones-deportivas-vision-general-y-prevencion", "deporte/roturas-musculares", "deporte/lesiones-del-corredor", "deporte/lesiones-del-tenis-y-el-padel", "deporte/conmocion-cerebral-en-el-deporte", "deporte/vuelta-al-deporte-tras-una-lesion"]),
           ("enfermedades", "Hueso y enfermedades generales", "Hueso y enfermedades generales", "Bone and general conditions", "Osteoporosis y fracturas por fragilidad, artrosis, infecciones, tumores y dolor crónico.", "Osteoporosis and fragility fractures, osteoarthritis, infection, tumours and chronic pain.",
            ["enfermedades/osteoporosis", "lesiones/fracturas-por-fragilidad", "enfermedades/artrosis-vision-general", "enfermedades/artritis-septica", "enfermedades/tumores-oseos-benignos", "enfermedades/fibromialgia-y-dolor-musculoesqueletico-cronico"])]
    bey_h = ""
    for ses, ge, ta, tb, da, db, refs in BEY:
        nn = gcount(ses, ge)
        bey_h += (f'<div class="ocard"><div class="ocardtop"><span class="otag">{E(S_SHORT[ses])}</span><span class="ocnt">{nn} {L("fichas", "articles")}</span></div><h3>{E(L(ta, tb))}</h3><p>{E(L(da, db))}</p>'
                  f'<div class="otopics one">{links(refs)}</div><a class="ocardmore" href="{sec_url(ses, ganchor(ses, ge))}">{L(f"Las {nn} fichas →", f"All {nn} articles →")}</a></div>')
    beyond = (f'<section class="osec" id="mas"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Más allá de la articulación", "Beyond the joint")}</p><h2>{L("Crecer, practicar deporte,<br>cuidar el hueso.", "Growing, playing sport,<br>caring for bone.")}</h2></div>'
              f'<p>{L("La infancia y la adolescencia, el deporte a cualquier edad y la salud del hueso tienen problemas propios, con sus signos de alarma y su prevención.", "Childhood and adolescence, sport at any age and bone health have problems of their own, with their warning signs and prevention.")}</p></div><div class="ocards3">{bey_h}</div></div></section>')

    # ----- formación Medpedia: banda a todo el ancho -----
    ex_ok = ("examenes" if es else "exams") in g["avail"](lang)
    free = f'<a class="obtn mpfree" href="{"examenes/" if es else "exams/"}">{L("Probar 5 preguntas gratis", "Try 5 free questions")}</a>' if ex_ok else ""
    mp_p = (L("Prueba gratis 5 preguntas aquí. ", "Try 5 free questions here. ") if ex_ok else "") + L(
        "En Medpedia tienes 5 exámenes completos de traumatología, de 200 preguntas cada uno, vinculados a las fichas de Traumatolopedia: anatomía y exploración, cada región, fracturas y urgencias, infancia y deporte, fisioterapia, rehabilitación y ortopedia técnica, pruebas y tratamientos. Con la explicación de cada respuesta, la ficha para repasar y el resultado en PDF, en dos niveles: medicina y traumatología, y fisioterapia y enfermería. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
        "Medpedia has 5 full orthopaedics and trauma exams, 200 questions each, linked to Traumatolopedia's articles: anatomy and examination, every region, fractures and emergencies, children and sport, physiotherapy, rehabilitation and orthotics, tests and treatments. With an explanation for every answer, the article to revise and a PDF result, at two levels: medicine and orthopaedics, and physiotherapy and nursing. The €45 annual subscription covers every specialty in the medical encyclopedia network.")
    aprender = (f'<section class="ompfull" id="formacion"><div class="wrap ompband"><p class="eyebrow">{L("Formación · Red Medpedia", "Learning · Medpedia network")}</p><h2>{L("Comprender. Practicar.<br>Volver a aprender.", "Understand. Practise.<br>Learn again.")}</h2>'
                f'<h3 class="omph3">{L("Estudia traumatología con 1.000 preguntas tipo test", "Study orthopaedics and trauma with 1,000 multiple-choice questions")}</h3>'
                f'<p>{E(mp_p)}</p><p class="ompbtns">{free}<a class="obtn mpgo" href="{g["EXAMS_MP"]}" target="_blank" rel="noopener">{L("Suscribirse en Medpedia ↗", "Subscribe on Medpedia ↗")}</a></p>'
                f'<p class="mini">{L("Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de ningún examen oficial (MIR, EIR, Fisioterapia u otros).", "No claim of official accreditation. The questions do not replace the syllabus of any official examination.")}</p></div></section>')

    # ----- diagnóstico -----
    tests = ["pruebas/radiografia-simple-en-traumatologia", "pruebas/ecografia-musculoesqueletica", "pruebas/resonancia-magnetica-del-aparato-locomotor",
             "pruebas/densitometria-osea-y-frax", "pruebas/reglas-de-ottawa-y-decision-de-pedir-radiografias", "pruebas/hallazgos-de-imagen-que-no-explican-el-dolor"]
    diag = (f'<section class="osec oband" id="pruebas"><div class="wrap ocols"><div><p class="eyebrow">{L("Diagnóstico", "Diagnosis")}</p><h2>{L("Ver una imagen.<br>Entender su contexto.", "See an image.<br>Understand its context.")}</h2>'
            f'<p class="omuted">{L("Qué estudia cada prueba, cuándo puede aportar información y cuáles son sus límites. Una alteración en una imagen no siempre explica el dolor: la degeneración del disco, las roturas meniscales degenerativas o las tendinopatías sin síntomas son frecuentes.", "What each test examines, when it can help and its limitations. An imaging finding does not always explain pain: disc degeneration, degenerative meniscal tears and painless tendinopathy are common.")}</p>'
            f'<div class="ocard"><h3>{L("Explorar antes de interpretar", "Examine before interpreting")}</h3><p>{L("Las maniobras clínicas son material formativo para profesionales. No se proponen como autodiagnóstico ni sustituyen una exploración.", "Clinical examination techniques are educational material for professionals, not self-diagnostic instructions or a substitute for an examination.")}</p>'
            f'<p class="ocardlinks">{alink("pruebas/la-exploracion-del-aparato-locomotor")} · {alink("pruebas/exploracion-de-la-rodilla-maniobras")} · {alink("pruebas/exploracion-del-hombro-maniobras")}</p></div></div>'
            f'<div><div class="ocard otopics one">{links(tests)}</div><p class="omore"><a href="{sec_url("pruebas")}">{L(f"Las {n["pruebas"]} fichas de exploración y pruebas →", f"All {n["pruebas"]} examination and test articles →")}</a></p></div></div></section>')

    # ----- tratamientos -----
    TR = [("Conservar y recuperar", "Conservative care", ["tratamientos/reposo-relativo-frio-calor-y-proteccion-de-la-lesion", "tratamientos/inmovilizacion-yesos-ferulas-y-ortesis", "tratamientos/infiltraciones-con-corticoides", "tratamientos/plasma-rico-en-plaquetas", "tratamientos/tratamiento-del-dolor-musculoesqueletico-cronico"]),
          ("Procedimientos y cirugía", "Procedures and surgery", ["tratamientos/osteosintesis-placas-clavos-tornillos-y-fijadores", "tratamientos/artroscopia", "tratamientos/reconstruccion-del-ligamento-cruzado-anterior", "tratamientos/reparacion-del-manguito-rotador", "tratamientos/cirugia-de-la-columna-descompresion-y-artrodesis"]),
          ("Reconstruir y acompañar", "Reconstruction and recovery", ["tratamientos/protesis-de-cadera", "tratamientos/protesis-de-rodilla", "tratamientos/prepararse-para-una-cirugia-ortopedica", "tratamientos/recuperacion-intensificada-en-protesis", "tratamientos/complicaciones-de-la-cirugia-ortopedica"])]
    tr_h = "".join(f'<div class="ocard"><h3>{E(L(a, b))}</h3><div class="otopics one">{links(refs)}</div></div>' for a, b, refs in TR)
    trat = (f'<section class="osec" id="tratamientos"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Decisiones compartidas", "Shared decisions")}</p><h2>{L("Tratar la lesión.<br>Acompañar la recuperación.", "Treat the injury.<br>Support recovery.")}</h2></div>'
            f'<p>{L(f"Tratamientos conservadores y quirúrgicos, con sus indicaciones, alternativas e incertidumbres: {n["tratamientos"]} fichas de tratamientos y {n["farmacos"]} de fármacos. La recuperación funcional también forma parte del tratamiento.", f"Conservative and surgical options, their indications, alternatives and uncertainties: {n["tratamientos"]} treatment and {n["farmacos"]} medicine articles. Functional recovery is part of treatment.")}</p></div>'
            f'<div class="ocards3">{tr_h}</div>'
            f'<p class="onotice">{L("Las fichas no dan pautas, dosis ni programas individuales: remiten a la ficha técnica y a tu profesional. Que una técnica exista no significa que te convenga; pregunta por las alternativas, incluida la de esperar y hacer ejercicio.", "The articles give no individual prescriptions, doses or programmes: they refer you to the product information and your clinician. A technique existing does not mean it suits you; ask about the alternatives, including watchful waiting and exercise.")}</p>'
            f'<p class="omore"><a href="{sec_url("tratamientos")}">{L(f"Los {n["tratamientos"]} tratamientos →", f"All {n["tratamientos"]} treatments →")}</a> · <a href="{sec_url("farmacos")}">{L(f"Los {n["farmacos"]} fármacos →", f"All {n["farmacos"]} medicines →")}</a> · <a href="{sec_url("guias")}">{L(f"Las {n["guias"]} fichas de guías →", f"All {n["guias"]} guideline articles →")}</a></p></div></section>')

    # ----- historia y personajes: cronología breve -----
    TL = [("Egipto", "Egypt", "Hace unos 4.500 años ya se entablillaban fracturas con corteza y lino: se han hallado férulas en momias egipcias.", "Around 4,500 years ago fractures were already splinted with bark and linen: splints have been found on Egyptian mummies.", ["historia/historia-de-la-traumatologia-de-las-ferulas-egipcias-a-la-ao"]),
          ("s. V a. C.", "5th c. BC", "Los textos hipocráticos describen cómo reducir la luxación de hombro y cómo tratar las fracturas.", "The Hippocratic texts describe how to reduce a dislocated shoulder and how to treat fractures.", ["personajes/hipocrates-y-la-reduccion-de-luxaciones"]),
          ("1545", "1545", "Ambroise Paré abandona el aceite hirviendo en las heridas de guerra y recupera la ligadura de los vasos en las amputaciones.", "Ambroise Paré abandons boiling oil for war wounds and revives the ligature of vessels in amputations.", ["personajes/ambroise-pare"]),
          ("1741", "1741", "Nicolas Andry publica «L’Orthopédie» y da nombre a la especialidad, con el árbol torcido atado a un tutor.", "Nicolas Andry publishes ‘L’Orthopédie’ and names the specialty, with the crooked tree tied to a stake.", ["personajes/nicolas-andry", "historia/la-palabra-ortopedia-nicolas-andry-y-el-arbol-torcido"]),
          ("1851", "1851", "Antonius Mathijsen introduce el vendaje de yeso, que cambia la inmovilización de las fracturas.", "Antonius Mathijsen introduces the plaster of Paris bandage, which transforms fracture immobilisation.", ["personajes/antonius-mathijsen", "historia/historia-del-yeso-y-la-inmovilizacion"]),
          ("1895", "1895", "Wilhelm Conrad Röntgen descubre los rayos X: por primera vez se ve el hueso sin abrir.", "Wilhelm Conrad Röntgen discovers X-rays: for the first time bone can be seen without opening the body.", ["personajes/wilhelm-conrad-rontgen", "historia/los-rayos-x-y-la-traumatologia"]),
          ("1914-1918", "1914-1918", "La férula de Hugh Owen Thomas, generalizada por Robert Jones en la Primera Guerra Mundial, reduce drásticamente la mortalidad de las fracturas abiertas de fémur.", "Hugh Owen Thomas’s splint, spread by Robert Jones in the First World War, sharply reduces deaths from open femoral fractures.", ["personajes/hugh-owen-thomas", "historia/la-traumatologia-de-guerra"]),
          ("1936-1939", "1936-1939", "Josep Trueta trata en Barcelona miles de heridas de guerra con limpieza quirúrgica y cura oclusiva con yeso durante la Guerra Civil.", "In Barcelona, Josep Trueta treats thousands of war wounds with surgical cleaning and closed plaster dressings during the Spanish Civil War.", ["personajes/josep-trueta"]),
          ("1939", "1939", "Gerhard Küntscher coloca los primeros clavos endomedulares en fracturas de fémur.", "Gerhard Küntscher inserts the first intramedullary nails in femoral fractures.", ["personajes/gerhard-kuntscher"]),
          ("1951", "1951", "Gavriil Ilizarov desarrolla en Siberia su fijador externo circular para consolidar y alargar huesos.", "In Siberia, Gavriil Ilizarov develops his circular external fixator to heal and lengthen bone.", ["personajes/gavriil-ilizarov"]),
          ("1958", "1958", "Nace en Suiza el grupo AO, con Maurice Müller, y sistematiza la osteosíntesis de las fracturas.", "The AO group is founded in Switzerland, with Maurice Müller, and systematises fracture fixation.", ["personajes/maurice-muller-y-el-grupo-ao"]),
          ("1959", "1959", "Masaki Watanabe presenta el artroscopio n.º 21, el primero de uso práctico.", "Masaki Watanabe presents the No. 21 arthroscope, the first practical one.", ["personajes/masaki-watanabe", "historia/historia-de-la-artroscopia"]),
          ("1962", "1962", "John Charnley implanta su prótesis de cadera de baja fricción, la base de las prótesis actuales.", "John Charnley implants his low-friction hip replacement, the basis of today’s prostheses.", ["personajes/john-charnley", "historia/historia-de-la-protesis-de-cadera"]),
          ("1963", "1963", "Ignacio Ponseti publica los resultados de su método de manipulaciones y yesos para el pie zambo, que evita la cirugía mayor.", "Ignacio Ponseti publishes the results of his method of manipulation and casting for clubfoot, which avoids major surgery.", ["personajes/ignacio-ponseti", "infantil/pie-zambo"])]
    tl_h = "".join(f'<li><time>{E(L(ya, yb))}</time><p>{E(L(a, b))}</p><p class="otl-l">' + " · ".join(x for x in (alink(ref) for ref in refs) if x) + '</p></li>' for ya, yb, a, b, refs in TL)
    historia = (f'<section class="osec ohist" id="historia"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("Historia y personajes", "History and people")}</span><h2>{L("De las férulas egipcias<br>al artroscopio.", "From Egyptian splints<br>to the arthroscope.")}</h2></div>'
                f'<p>{L(f"Cuatro milenios y medio de traumatología en {len(TL)} momentos. Cada uno enlaza con su historia y con las personas que lo hicieron posible.", f"Four and a half thousand years of orthopaedics in {len(TL)} moments. Each one links to its history and to the people who made it possible.")}</p></div>'
                f'<ol class="otl">{tl_h}</ol><p class="omore"><a href="{sec_url("historia")}">{L(f"Las {n["historia"]} fichas de historia →", f"All {n["historia"]} history articles →")}</a> · <a href="{sec_url("personajes")}">{L(f"Los {n["personajes"]} personajes →", f"All {n["personajes"]} people →")}</a> · <a href="{sec_url("novedades")}">{L(f"Las {n["novedades"]} novedades →", f"All {n["novedades"]} advances →")}</a></p></div></section>')

    # ----- blog -----
    posts = blog_posts(lang, g)[:3]
    bl = "".join(f'<a class="ocard" href="blog/{p["slug"]}/"><span class="otag">{g["fdate"](p["date"], lang)}</span><h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></a>' for p in posts)
    bl = (f'<section class="osec" id="blog"><div class="wrap"><div class="ohead"><div><span class="oalabel">Blog</span><h2>{L("Para leer con calma.", "Worth reading slowly.")}</h2></div>'
          f'<p>{L("Lesiones de temporada, estudios recientes explicados, mitos sobre el reposo, las rodillas o las plantillas, y la rehabilitación en la vida diaria, con sus fuentes.", "Seasonal injuries, recent studies explained, myths about rest, knees or insoles, and rehabilitation in daily life, with their sources.")}</p></div><div class="ocards3">{bl}</div>'
          f'<p class="omore"><a href="blog/">{L("Todas las entradas →", "All posts →")}</a></p></div></section>') if bl else ""

    # ----- preparar la consulta y respuestas breves -----
    checks = [("Cuándo empezó y si hubo lesión o caída", "When it began and any injury or fall"), ("Qué movimientos o actividades limita", "Movements or activities that are limited"),
              ("Medicamentos, alergias y antecedentes", "Medicines, allergies and medical history"), ("Informes e imágenes de pruebas previas", "Previous reports and imaging"),
              ("Preguntas sobre tratamiento y recuperación", "Questions about treatment and recovery")]
    chk_h = "".join(f'<label class="ocheck"><input type="checkbox"> {E(L(a, b))}</label>' for a, b in checks)
    QA = [("¿Esta web puede decirme qué lesión tengo?", "Can this website diagnose my injury?", "No. La información ayuda a comprender y preparar preguntas, pero el diagnóstico requiere valoración profesional.", "No. It helps you understand and prepare questions, but diagnosis requires professional assessment.", "anatomia/traumatologia-fisioterapia-enfermeria-y-atencion-primaria-quien-hace-que"),
          ("¿Todas las lesiones necesitan una resonancia?", "Does every injury need an MRI?", "No. La elección de pruebas depende de la historia, la exploración y la pregunta clínica.", "No. Testing depends on the history, examination and clinical question.", "preguntas-frecuentes/necesito-una-resonancia-para-mi-dolor-de-rodilla-o-de-espalda"),
          ("¿Una lesión siempre requiere cirugía?", "Does an injury always require surgery?", "No. Existen opciones conservadoras y quirúrgicas; la elección depende del problema, la función y las preferencias informadas.", "No. Conservative and surgical options depend on the condition, function and informed preferences.", "preguntas-frecuentes/es-mejor-operarse-o-hacer-fisioterapia"),
          ("¿Puedo usar una ficha como programa de rehabilitación?", "Can an article serve as my rehabilitation programme?", "No como pauta individual. La recuperación debe adaptarse a la lesión, la fase y las indicaciones del equipo responsable.", "Not as an individual prescription. Recovery must be adapted to the injury, stage and treating team’s instructions.", "fisioterapia-y-ortopedia/ejercicio-terapeutico")]
    qa_h = "".join(f'<details class="oqa"><summary>{E(L(qa, qb))}</summary><p>{E(L(aa, ab))} {alink(ref, L("Leer más →", "Read more →"))}</p></details>' for qa, qb, aa, ab, ref in QA)
    consulta = (f'<section class="osec oband" id="consulta"><div class="wrap ocols"><div><p class="eyebrow">{L("Preparar la consulta", "Prepare for your appointment")}</p><h2>{L("Mejor información.<br>Mejores preguntas.", "Better information.<br>Better questions.")}</h2>'
                f'<p class="omuted">{L("Lista local: no guarda ni envía datos.", "Local checklist: no data is saved or sent.")}</p>'
                f'<div id="ochecklist">{chk_h}</div><p class="osmall" id="ocheckn" role="status" aria-live="polite">{L("0 de 5 puntos preparados", "0 of 5 points prepared")}</p></div>'
                f'<div><p class="eyebrow">{L("Respuestas breves", "Quick answers")}</p>{qa_h}<p class="omore"><a href="{sec_url("preguntas-frecuentes")}">{L(f"Las {n["preguntas-frecuentes"]} preguntas frecuentes →", f"All {n["preguntas-frecuentes"]} frequently asked questions →")}</a></p></div></div></section>')
    consulta_js = ("<script>(function(){var B=document.getElementById('ochecklist'),n=document.getElementById('ocheckn');if(!B||!n)return;var ES=" + json.dumps(es) + ";"
                   "function c(){var k=B.querySelectorAll('input:checked').length;n.textContent=ES?(k+' de 5 puntos preparados'):(k+' of 5 points prepared');}B.addEventListener('change',c);c();})();</script>")

    # ----- criterio editorial -----
    P0, P1, P2 = (g["PROJECT"][lang][k][0] for k in range(3))
    res_h = "".join(f'<a class="ores1" href="{u}" target="_blank" rel="noopener"><strong>{E(nm)} ↗</strong><span>{E(L(a, b))}</span></a>' for nm, a, b, u in SOURCES)
    editorial = (f'<section class="osec" id="fuentes"><div class="wrap ocols"><div><p class="eyebrow">{L("Criterio editorial", "Editorial approach")}</p><h2>{L("Explicar con claridad.<br>Documentar con rigor.", "Explain clearly.<br>Document carefully.")}</h2>'
                 f'<p class="omuted">{L("Cada ficha identifica a su autor, la fecha real de actualización, el estado de la revisión clínica independiente y sus referencias enlazadas. Las recomendaciones se sitúan por tema, población y país, y las terapias en investigación se distinguen de la práctica establecida. Independiente de clínicas, cirujanos y marcas de implantes, plantillas o suplementos: sin publicidad ni contenidos patrocinados.", "Every article names its author, its genuine update date, the status of independent clinical review and its linked references. Recommendations are placed by topic, population and country, and investigational treatments are distinguished from established practice. Independent of clinics, surgeons and brands of implants, insoles or supplements: no advertising or sponsored content.")}</p>'
                 f'<p class="oactions"><a class="obtn primary" href="{P1}/">{L("Ver el enfoque editorial", "Read the editorial approach")}</a> <a class="obtn" href="{P0}/">{L("Quién está detrás", "About")}</a> <a class="obtn" href="{P2}/">{L("Fuentes", "Sources")}</a></p></div>'
                 f'<div><h3 class="osub">{L("Organismos para consultar", "Reference organisations")}</h3>{res_h}<p class="osmall">{L("Selección de recursos de referencia. Los enlaces no implican aval ni colaboración.", "A selection of reference resources. Links do not imply endorsement or partnership.")}</p></div></div></section>')

    # ----- la red: el movimiento conecta especialidades (en la portada; el pie de la portada no la repite) -----
    NW = g["NETWORK"]
    top = NW[:g["NETWORK_TOP"]]
    rest = NW[g["NETWORK_TOP"]:]
    net_h = ('<div class="onet onet-top">' + "".join(f'<a href="{u}/" target="_blank" rel="noopener">{a} ↗</a>' for a, u in top) + '</div>'
             + '<div class="onet onet-rest">' + "".join(f'<a href="{u}/" target="_blank" rel="noopener">{a}</a>' for a, u in rest) + '</div>')
    red = (f'<section class="osec oband" id="red"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Una red, distintas miradas", "One network, different perspectives")}</p><h2>{L("El movimiento conecta especialidades.", "Movement connects specialties.")}</h2></div>'
           f'<p>{L("El aparato locomotor se cruza con la reumatología, la neurología, las hormonas y el hueso, la oncología, la pediatría y la atención primaria. Traumatolopedia forma parte de la red de enciclopedias médicas de Medpedia.", "The musculoskeletal system meets rheumatology, neurology, hormones and bone, oncology, paediatrics and primary care. Traumatolopedia is part of Medpedia’s network of medical encyclopedias.")}</p></div>'
           f'{net_h}</div></section>')

    zoom_dlg = (f'<dialog class="ozoom" id="ozoom-dlg" aria-label="{L("Lámina ampliada", "Enlarged plate")}"><div class="ozoom-bar"><span>{E(zoom_t)}</span>'
                f'<a href="#" target="_blank" rel="noopener">{L("Abrir en pestaña nueva", "Open in a new tab")}</a>'
                f'<button type="button" data-close>{L("Cerrar ✕", "Close ✕")}</button></div><img src="data:," alt=""></dialog>') if plates_h else ""

    body = ('<div class="och">' + hero + regiones + sintomas + aviso + fisio + beyond + aprender + diag + trat + historia
            + bl + consulta + consulta_js + editorial + red + zoom_dlg + '</div>')
    title = L("Traumatolopedia | Traumatología, fisioterapia y lesiones", "Traumatolopedia | Orthopaedics, physiotherapy and injuries")
    desc = L("Enciclopedia de traumatología y cirugía ortopédica en español y en inglés: anatomía por regiones con láminas, lesiones y fracturas, enfermedades del aparato locomotor, columna, infancia y deporte, fisioterapia, rehabilitación y ortopedia técnica, urgencias, pruebas y tratamientos, con fuentes científicas actuales.",
             "An encyclopedia of orthopaedics and trauma surgery in English and Spanish: regional anatomy with plates, injuries and fractures, musculoskeletal conditions, the spine, children and sport, physiotherapy, rehabilitation and orthotics, emergencies, tests and treatments, with up-to-date scientific sources.")
    g["write"](path, g["page"](lang, path, title, desc, body, full_title=True, foot_net=False))


# ---------- Blog: src/blog/<lang>/AAAA-MM-DD-slug.md (nunca se borran entradas; la más reciente primero) ----------
def blog_posts(lang, g):
    d = g["blog_dir"](lang)
    out = []
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d), reverse=True):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", fn)
        if not m:
            continue
        meta, body = g["read_md"](os.path.join(d, fn))
        meta.update(date=m.group(1), slug=m.group(2), body=body)
        if meta.get("date") <= max(g["TODAY"], __import__("datetime").date.today().isoformat()) or os.environ.get("BLOG_FUTURO") == "1":
            out.append(meta)
    return out


def blog(lang, g, search):
    posts = blog_posts(lang, g)
    if not posts:
        return
    es = lang == "es"
    lp = "" if es else "en/"
    t = g["T"][lang]
    cards = []
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = g["prefix"](path)
        src_ = p["body"] if es else g["en_links"](p["body"], "blog")
        body = g["md"](src_, lang)
        fig = ""
        if p.get("img") and g["has_img"](p["img"]):
            fig = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero")
        disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if p.get("health") == "si" else ""
        fd = g["fdate"](p["date"], lang)
        head = (f'<header class="phead wrap"><nav class="crumbs" aria-label="breadcrumb"><a href="{r}{lp}">{"Inicio" if es else "Home"}</a> › <a href="../">Blog</a></nav>'
                f'<span class="eyebrow">Blog · <time datetime="{p["date"]}">{fd}</time></span><h1>{esc(p["title"])}</h1><p class="lead">{esc(p["desc"])}</p>'
                f'<p class="byline"><a href="{r}{lp}{g["PROJECT"][lang][0][0]}/">{esc(t["by"])}</a></p></header>')
        html_ = head + f'<div class="wrap article"><article class="prose">{disc}{fig}{body}</article></div>'
        html_ = html_.replace("@@R@@", r)
        g["write"](path + "index.html", g["page"](lang, path, p["title"], p["desc"], html_, ldtype="BlogPosting", og_type="article",
                   extra_ld={"datePublished": p["date"], "headline": p["title"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}},
                   og_img=p.get("img") if p.get("img") and g["has_img"](p["img"]) else None))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](html_)[:1200]})
        img = f'<span class="cimg"><img src="../{"../" if not es else ""}assets/img/{p["img"]}.jpg" alt="" width="640" height="360" loading="lazy" decoding="async"></span>' if p.get("img") and g["has_img"](p["img"]) else ""
        cards.append(f'<a class="card post" href="./{p["slug"]}/">{img}<span class="tag"><time datetime="{p["date"]}">{fd}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{"Leer →" if es else "Read →"}</span></a>')
    path = f"{lp}blog/"
    title = "Blog de Traumatolopedia" if es else "Traumatolopedia blog"
    desc = ("Entradas sobre huesos, articulaciones y movimiento: lesiones de temporada, estudios recientes explicados, dolor de espalda, deporte y vuelta a la actividad, rehabilitación, mitos frecuentes e historia de la traumatología. Las entradas anteriores se conservan siempre."
            if es else "Posts on bones, joints and movement: seasonal injuries, recent studies explained, back pain, sport and return to activity, rehabilitation, common myths and the history of orthopaedics. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


