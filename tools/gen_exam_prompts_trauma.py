import os
R="/home/user/traumatolopedia"
rows=[l.rstrip("\n").split("|") for l in open(f"{R}/CATALOGO.txt") if "|" in l and not l.startswith("#")]
rows=[r for r in rows if os.path.exists(f"{R}/src/es/{r[0]}/{r[2]}-{r[3]}.md")]
def cat(r):
    s, g, slug = r[0], r[7], r[3]
    if s == "anatomia" or (s == "pruebas" and g == "Exploración clínica"):
        return "anatomia-exploracion"
    if s in ("lesiones", "enfermedades"):
        if g in ("Hombro y brazo", "Hombro", "Codo, antebrazo, muñeca y mano", "Codo, muñeca y mano"): return "hombro-codo-mano"
        if g == "Columna y pelvis": return "columna" if "pelvis" not in slug else "cadera-rodilla"
        if g in ("Cadera y muslo", "Cadera", "Rodilla y pierna", "Rodilla"): return "cadera-rodilla"
        if g == "Tobillo y pie": return "tobillo-pie"
        if g == "Fracturas: conceptos generales": return "fracturas-urgencias"
        return "hueso-infeccion-tumores"
    if s == "columna": return "columna"
    if s in ("urgencias", "sintomas"): return "fracturas-urgencias"
    if s in ("infantil", "deporte"): return "infantil-deporte"
    if s == "fisioterapia-y-ortopedia": return "fisioterapia-rehabilitacion-ortopedia"
    if s in ("pruebas", "tratamientos", "farmacos"): return "pruebas-tratamientos-farmacos"
    return "guias-historia"
os.makedirs(f"{R}/tools/prompts-exam",exist_ok=True)
N=20
for k in range(N):
    lote=k//4+1; part=k%4+1
    mine=rows[k::N]
    lines="\n".join(f"- src/es/{r[0]}/{r[2]}-{r[3]}.md  → ref `{r[0]}/{r[3]}/`  → cat `{cat(r)}`  ({r[5]})" for r in mine)
    p=f"""Encargo: escribir 50 preguntas tipo test bilingües (ES/EN) para el examen nº {lote} de Traumatolopedia (parte {part} de 4). Lee primero {R}/tools/prompt-exam-trauma.txt (formato y reglas) y síguelo al pie de la letra.

Escribe el resultado en {R}/tools/exam/out/lote{lote}/q{part}.txt (crea la carpeta si no existe).

Fichas que te tocan (léelas enteras; las preguntas salen de su contenido):
{lines}

Reparto: unas 2-3 preguntas por ficha hasta llegar exactamente a 50; da prioridad (3 preguntas) a las fichas de las lesiones y enfermedades más frecuentes (lumbalgia, hombro doloroso, esguince de tobillo, artrosis, fracturas por fragilidad) y a las de rehabilitación. De las 50, exactamente 10 deben ser de fisioterapia y enfermería (nivel `fis`, con la cat indicada para la ficha): ejercicio terapéutico y fases de la rehabilitación, criterios para progresar, ayudas técnicas y órtesis, cuidados del yeso, prevención de caídas, tromboprofilaxis, educación del paciente, sacadas de estas mismas fichas. Las otras 40 llevan nivel `est`. Al menos 15 con caso clínico breve.
Comprueba con: cd {R} && python3 tools/examenes/parse.py tools/exam/out/lote{lote} dist
(ignora avisos de los archivos q*.txt de compañeros). No toques ningún otro archivo, no ejecutes build.py ni uses /mnt/project-files. Responde en 2 líneas: archivo escrito, número de preguntas y si parse.py da avisos.
"""
    open(f"{R}/tools/prompts-exam/{k+1:02d}.txt","w").write(p)
print(len(rows),"fichas")
