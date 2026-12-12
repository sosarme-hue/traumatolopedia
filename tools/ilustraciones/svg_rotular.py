#!/usr/bin/env python3
"""Rotulado bilingüe de láminas vectoriales (SVG de Wikimedia Commons).

Quita todos los <text> originales (y los grupos/capas que se indiquen), limpia metadatos de Inkscape,
añade los rótulos en castellano o en inglés con la tipografía común de las láminas y deja en un
comentario inicial el crédito y la licencia del original.
"""
import copy, re
from lxml import etree

SVG = "http://www.w3.org/2000/svg"
NS = "{%s}" % SVG
INK = "#172e37"
FAMILY = "Inter, 'Helvetica Neue', Arial, sans-serif"
JUNK_NS = ("http://www.inkscape.org/namespaces/inkscape", "http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build(src, out, cfg, lang, debug_png=None):
    parser = etree.XMLParser(remove_comments=True, remove_blank_text=True, huge_tree=True)
    tree = etree.parse(src, parser)
    root = tree.getroot()
    # 1) fuera textos originales, metadatos y capas indicadas
    for tx in list(root.iter(NS + "text")) + list(root.iter(NS + "flowRoot")):
        tx.getparent().remove(tx)
    for tag in ("metadata", "title", "desc"):
        for el in list(root.iter(NS + tag)):
            el.getparent().remove(el)
    for el in list(root.iter("{http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd}namedview")):
        el.getparent().remove(el)
    for el in list(root.iter(NS + "script")):
        el.getparent().remove(el)
    if cfg.get("drop_top_groups_fill"):   # textos convertidos en trazados, agrupados con un relleno propio
        for c in [c for c in root if isinstance(c.tag, str)]:
            if c.get("fill") == cfg["drop_top_groups_fill"] and len(list(c.iter())) > 30:
                root.remove(c)
    for fill in cfg.get("drop_hatch_fill", ()):   # tramas muy pesadas (p. ej. el rayado verde de partes blandas)
        for c in [c for c in root if isinstance(c.tag, str)]:
            inner = [g for g in c if isinstance(g.tag, str)]
            if len(list(c.iter())) > 1000 and any(g.get("fill") == fill for g in inner):
                root.remove(c)
    lab_attr = "{http://www.inkscape.org/namespaces/inkscape}label"
    for el in list(root.iter(NS + "g")):
        if el.get(lab_attr) in cfg.get("drop_layers", ()) or el.get("id") in cfg.get("drop_ids", ()):
            el.getparent().remove(el)
    for el in list(root.iter(NS + "path")):
        if el.get("id") in cfg.get("drop_ids", ()):
            el.getparent().remove(el)
    for lay, style in cfg.get("set_style", {}).items():
        for el in root.iter(NS + "g"):
            if el.get(lab_attr) == lay or el.get("id") == lay:
                el.set("style", style)
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        for a in list(el.attrib):
            if a.startswith("{") and a[1:].split("}")[0] in JUNK_NS:
                del el.attrib[a]
    # recolorear guías (p. ej. rojo -> tinta) si se pide
    for old, new in cfg.get("recolor", {}).items():
        for el in root.iter():
            if not isinstance(el.tag, str):
                continue
            for a in ("style", "fill", "stroke"):
                v = el.get(a)
                if v and old.lower() in v.lower():
                    el.set(a, re.sub(re.escape(old), new, v, flags=re.I))
    # 2) tamaño y caja de visión
    vb = cfg.get("viewBox")
    if vb:
        root.set("viewBox", vb)
    elif not root.get("viewBox"):
        w = float(re.sub(r"[a-z]+", "", root.get("width")))
        h = float(re.sub(r"[a-z]+", "", root.get("height")))
        root.set("viewBox", f"0 0 {w} {h}")
    x0, y0, vw, vh = [float(v) for v in root.get("viewBox").replace(",", " ").split()]
    W = cfg.get("width", 1600)
    root.set("width", str(W))
    root.set("height", str(round(W * vh / vw)))
    root.set("role", "img")
    # fondo blanco opcional
    if cfg.get("background"):
        bg = etree.Element(NS + "rect", x=str(x0), y=str(y0), width=str(vw), height=str(vh), fill=cfg["background"])
        root.insert(0, bg)
    # 3) título accesible
    t = etree.Element(NS + "title")
    t.text = cfg["titulo_" + lang]
    root.insert(0, t)
    # 3b) dibujo añadido (fragmento SVG en unidades del viewBox)
    if cfg.get("extra"):
        frag = etree.fromstring('<g xmlns="%s">%s</g>' % (SVG, cfg["extra"]))
        for ch in frag:
            root.append(ch)
    # 4) rótulos nuevos
    g = etree.SubElement(root, NS + "g", id="rotulos-" + lang)
    fs0 = cfg.get("font", 16)
    lw = cfg.get("line_w", 1)
    for lab in cfg["labels"]:
        if "line" in lab:
            pts = " ".join(f"{x},{y}" for x, y in lab["line"])
            etree.SubElement(g, NS + "polyline", points=pts, fill="none", stroke=lab.get("color", INK),
                             **{"stroke-width": str(lw)})
            if lab.get("dot", True):
                ex, ey = lab["line"][-1]
                etree.SubElement(g, NS + "circle", cx=str(ex), cy=str(ey), r=str(lw * 1.8), fill=lab.get("color", INK))
        txt = lab.get(lang)
        if not txt:
            continue
        fs = fs0 * lab.get("scale", 1)
        x, y = lab.get("at_" + lang, lab["at"])
        anchor = {"l": "start", "r": "end", "c": "middle"}[lab.get("align", "l")]
        el = etree.SubElement(g, NS + "text", x=str(x), y=str(y), fill=INK,
                              **{"font-family": FAMILY, "font-size": str(fs), "text-anchor": anchor,
                                 "font-weight": "600" if lab.get("w") == "b" else "400"})
        for i, ln in enumerate(txt.split("\n")):
            ts = etree.SubElement(el, NS + "tspan", x=str(x), dy="0" if i == 0 else str(round(fs * 1.22, 2)))
            ts.text = ln
    # 5) serializar con comentario de crédito
    body = etree.tostring(root, encoding="unicode")
    body = re.sub(r'\s+xmlns:(inkscape|sodipodi|dc|cc|rdf)="[^"]*"', "", body)
    nd = cfg.get("decimals", 2)   # recorta decimales de la geometría (optimización sin pérdida visible)
    body = re.sub(r"(?<![#\d.])(-?\d+\.\d{%d,})" % (nd + 1), lambda m: ("%%.%df" % nd) % float(m.group(1)), body)
    body = re.sub(r">\s+<", "><", body)
    head = '<?xml version="1.0" encoding="UTF-8"?>\n<!-- ' + esc(cfg["credito_comentario"]).replace("--", "–") + " -->\n"
    open(out, "w", encoding="utf-8").write(head + body)
    if debug_png:
        import cairosvg
        cairosvg.svg2png(url=out, write_to=debug_png, output_width=cfg.get("preview_w", 1400), background_color="white")
    return W, round(W * vh / vw)
