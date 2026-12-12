#!/usr/bin/env python3
"""Traumatolopedia · generador estático (base común de la red de enciclopedias médicas).

Uso: python3 build.py  ->  escribe la web en dist/
Contenido en src/es/<sección>/NN-slug.md (cabecera --- clave: valor ---).
Blog en src/blog/<idioma>/AAAA-MM-DD-slug.md y páginas del proyecto en src/pages/<idioma>/<slug>.md.
Imágenes: assets/img/<clave>.jpg con sus créditos en src/imagenes.json (las fichas sin foto no muestran figura).
Láminas anatómicas: assets/img/lamina-<región>-<idioma>.<ext> descritas en tools/ilustraciones/laminas.json.
"""
import sys, html, json, os, re, runpy, shutil
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "dist")
SITE = "https://traumatolopedia.com/"
TODAY = "2026-12-12"
MAIL = "partenopides@gmail.com"
V = "1"
NAME = "Traumatolopedia"
THEME = "#176b70"
OG_DEFAULT = "assets/og-traumatolopedia.jpg"
EXAMS_MP = "https://medpedia.net/cuenta/?banco=traumatologia"


def blog_dir(lang):
    return os.path.join(SRC, "blog", lang)


def pages_dir(lang):
    return os.path.join(SRC, "pages", lang)


# ----- secciones: (slug, menú, título, descripción, imagen de la tarjeta) -----
SECTIONS = {
    "es": [
        ("anatomia", "Anatomía", "Anatomía y salud del aparato locomotor", "Cómo funciona el aparato locomotor: huesos, articulaciones, cartílago, músculos, tendones, ligamentos y nervios, la consolidación de una fractura, la marcha y la biomecánica. La anatomía por regiones (hombro, codo, muñeca y mano, columna cervical y lumbar, pelvis y cadera, rodilla, tobillo y pie) con láminas, y la prevención: cuidar los huesos, evitar caídas, ergonomía y quién hace qué.", "s-anatomia"),
        ("sintomas", "Síntomas", "Síntomas: del dolor al contexto", "Dolor de hombro, codo, muñeca, cuello, espalda, cadera, rodilla, tobillo o pie, hormigueo en la mano, ciática, articulación hinchada, rigidez, chasquidos, cojera, pérdida de fuerza o dolor de huesos. Un síntoma no es un diagnóstico: qué puede significar, signos de alarma y quién lo valora.", "s-sintomas"),
        ("lesiones", "Lesiones", "Lesiones y fracturas", "Fracturas (tipos, abiertas, por fragilidad, por estrés y problemas de consolidación), luxaciones, esguinces y roturas de tendones y ligamentos, región por región: hombro y brazo, codo, antebrazo, muñeca y mano, columna y pelvis, cadera y muslo, rodilla y pierna, tobillo y pie.", "s-lesiones"),
        ("fracturas-y-esguinces", "Fracturas y esguinces", "Fracturas, luxaciones y esguinces", "Un capítulo amplio: cómo se rompe un hueso, cómo se clasifica y se diagnostica una fractura, cuándo se opera y cuándo no, las complicaciones (infección, consolidación viciosa, artrosis postraumática), las fracturas patológicas y atípicas, y la vida diaria con una fractura. Las fracturas región por región que completan el apartado de Lesiones, y los esguinces y luxaciones: grados, tobillo, rodilla, muñeca, dedos, codo y espalda, y cómo prevenirlos. Incluye una guía que reúne todas las fichas de fracturas y esguinces de la web.", "s-lesiones"),
        ("enfermedades", "Enfermedades", "Enfermedades del aparato locomotor", "Tendinopatías, bursitis, atrapamientos nerviosos, artrosis y deformidades del hombro, el codo, la mano, la cadera, la rodilla, el tobillo y el pie, y las enfermedades generales del hueso: osteoporosis, Paget, infecciones, tumores, dolor regional complejo, fibromialgia e hipermovilidad.", "s-enfermedades"),
        ("columna", "Columna", "Columna vertebral", "Lumbalgia, hernia discal y ciática, estenosis de canal, espondilolistesis, cervicalgia, radiculopatía y mielopatía cervical, escoliosis y cifosis, fracturas vertebrales osteoporóticas, cola de caballo, infecciones de la columna y dolor persistente tras la cirugía.", "s-columna"),
        ("infantil", "Infantil", "Ortopedia infantil", "Displasia de cadera, pie zambo, pie plano, marcha de puntillas, piernas arqueadas, Perthes, epifisiólisis, sinovitis transitoria, fracturas del niño y del cartílago de crecimiento, codo de niñera, Osgood-Schlatter, dolores de crecimiento, infecciones, parálisis cerebral y displasias esqueléticas.", "s-infantil"),
        ("deporte", "Deporte", "Medicina deportiva y ortopedia", "Prevención de lesiones deportivas, roturas y contusiones musculares, isquiotibiales, pubalgia, periostitis tibial, síndrome compartimental por esfuerzo, lesiones del corredor, del tenis y el pádel, del fútbol y del esquí, conmoción cerebral, la deportista y el déficit energético, el deportista veterano y la vuelta al deporte.", "s-deporte"),
        ("fisioterapia-y-ortopedia", "Fisioterapia y ortopedia", "Fisioterapia, rehabilitación y ortopedia técnica", "Un apartado propio: qué hacen el fisioterapeuta, el médico rehabilitador y el terapeuta ocupacional; ejercicio terapéutico, fuerza, educación en dolor, terapia manual y agentes físicos; la rehabilitación paso a paso tras una prótesis, una fractura o una reconstrucción de ligamentos; y la ortopedia técnica: órtesis, plantillas, prótesis de miembro, ayudas para caminar, yesos y productos de apoyo.", "s-fisioterapia"),
        ("urgencias", "Urgencias", "Urgencias traumatológicas", "Cuándo ir ya: primeros auxilios ante una fractura o una luxación, el politraumatizado, el síndrome compartimental, la fractura abierta, la lesión vascular o nerviosa, la amputación, la sospecha de lesión de columna, el dolor de espalda con señales de alarma, la articulación caliente con fiebre, la caída en la persona mayor, las heridas de la mano y el yeso que aprieta. Qué hacer y qué no hacer.", "s-urgencias"),
        ("pruebas", "Pruebas", "Exploración y pruebas", "La exploración del aparato locomotor y sus maniobras, las reglas de Ottawa, las escalas funcionales, la radiografía, la ecografía, la resonancia, la TC, la gammagrafía, la densitometría, el electromiograma, la artrocentesis, los análisis, la biopsia y el estudio de la marcha: qué aporta cada una y por qué una imagen no siempre explica el dolor.", "s-pruebas"),
        ("tratamientos", "Tratamientos", "Tratamientos conservadores y quirúrgicos", "Reposo relativo, frío y calor, inmovilización, reducción, infiltraciones, plasma rico en plaquetas y terapias biológicas; osteosíntesis, fijación externa, artroscopia, prótesis de rodilla, cadera y hombro, ligamentos, menisco, manguito rotador, osteotomías, cirugía de columna, de la mano y del pie; y antes y después de la cirugía: indicaciones, alternativas, riesgos y recuperación.", "s-tratamientos"),
        ("farmacos", "Fármacos", "Fármacos en traumatología", "Paracetamol, antiinflamatorios orales y tópicos, metamizol, opioides, relajantes musculares, fármacos del dolor neuropático, corticoides, anestésicos locales y condroprotectores; calcio y vitamina D, bisfosfonatos, denosumab y osteoformadores; heparinas y otros fármacos para prevenir la trombosis, ácido tranexámico y antibióticos, sin pautas ni dosis individuales.", "s-farmacos"),
        ("guias", "Guías", "Guías y sociedades científicas", "Las sociedades de traumatología y rehabilitación (SECOT, SERMEF, AAOS, BOA, EFORT) y las guías de lumbalgia, artrosis, fractura de cadera, osteoporosis, hombro doloroso, fracturas abiertas, tromboprofilaxis, infección de prótesis y ortopedia infantil, las intervenciones de poco valor y los registros de artroplastias.", "s-guias"),
        ("novedades", "Novedades", "Novedades y avances", "Cirugía robótica y prótesis en régimen ambulatorio, los ensayos con cirugía simulada, impresión 3D, fármacos para la artrosis, inteligencia artificial en la imagen, ingeniería de cartílago, unidades de coordinación de fracturas, rehabilitación digital, el tendón de Aquiles, implantes biodegradables y osteointegración: estudios clave y lo que falta por demostrar.", "s-novedades"),
        ("historia", "Historia", "Historia de la traumatología", "De las férulas egipcias y Hipócrates a Andry y la palabra ortopedia, el yeso, los rayos X, la traumatología de guerra, la prótesis de cadera, la artroscopia, la fisioterapia y la poliomielitis.", "s-historia"),
        ("personajes", "Personajes", "Las personas detrás de la traumatología", "Hipócrates, Vesalio, Paré, Andry, Pott, Colles, Mathijsen, Thomas, Jones, Röntgen, Küntscher, Trueta, Charnley, Müller y el grupo AO, Ilizarov, Watanabe, Ponseti, Salter, Kenny, Ling, McMillan, Netter y Codman.", "s-personajes"),
        ("preguntas-frecuentes", "Preguntas", "Preguntas frecuentes", "Respuestas cortas y claras: frío o calor, reposo y dolor de espalda, si hace falta una resonancia, crujir los nudillos, correr y las rodillas, cuánto dura una prótesis, cuándo conducir, infiltraciones, colágeno y glucosamina, cuánto tarda en soldar un hueso, operarse o hacer fisioterapia, plantillas en niños, colchones y cuándo ir a urgencias por un golpe.", "s-faq"),
    ],
    "en": [
        ("anatomy", "Anatomy", "Musculoskeletal anatomy and health", "How the musculoskeletal system works: bones, joints, cartilage, muscles, tendons, ligaments and nerves, how a fracture heals, gait and biomechanics. Regional anatomy (shoulder, elbow, wrist and hand, cervical and lumbar spine, pelvis and hip, knee, ankle and foot) with plates, and prevention: bone health, falls, ergonomics and who does what.", "s-anatomia"),
        ("symptoms", "Symptoms", "Symptoms: from pain to context", "Shoulder, elbow, wrist, neck, back, hip, knee, ankle or foot pain, tingling in the hand, sciatica, a swollen joint, stiffness, clicking, limping, weakness or bone pain. A symptom is not a diagnosis: what it may mean, warning signs and who should assess it.", "s-sintomas"),
        ("injuries", "Injuries", "Injuries and fractures", "Fractures (types, open, fragility, stress and healing problems), dislocations, sprains and tendon and ligament tears, region by region: shoulder and arm, elbow, forearm, wrist and hand, spine and pelvis, hip and thigh, knee and leg, ankle and foot.", "s-lesiones"),
        ("fractures-and-sprains", "Fractures and sprains", "Fractures, dislocations and sprains", "A full chapter: how bones break, how fractures are classified and diagnosed, when surgery is needed and when it is not, complications (infection, malunion, post-traumatic osteoarthritis), pathological and atypical fractures, and daily life with a fracture. Fractures region by region that complete the Injuries section, and sprains and dislocations: grades, ankle, knee, wrist, fingers, elbow and back, and how to prevent them. Includes a guide that brings together every fracture and sprain article on the site.", "s-lesiones"),
        ("conditions", "Conditions", "Musculoskeletal conditions", "Tendinopathies, bursitis, nerve entrapments, osteoarthritis and deformities of the shoulder, elbow, hand, hip, knee, ankle and foot, and general bone disorders: osteoporosis, Paget's disease, infection, tumours, complex regional pain syndrome, fibromyalgia and hypermobility.", "s-enfermedades"),
        ("spine", "Spine", "The spine", "Low back pain, disc herniation and sciatica, spinal stenosis, spondylolisthesis, neck pain, cervical radiculopathy and myelopathy, scoliosis and kyphosis, osteoporotic vertebral fractures, cauda equina syndrome, spinal infection and persistent pain after spinal surgery.", "s-columna"),
        ("children", "Children", "Paediatric orthopaedics", "Hip dysplasia, clubfoot, flat feet, toe walking, bow legs, Perthes disease, slipped epiphysis, transient synovitis, fractures and growth plate injuries, pulled elbow, Osgood-Schlatter disease, growing pains, infection, cerebral palsy and skeletal dysplasias.", "s-infantil"),
        ("sport", "Sport", "Sports medicine and orthopaedics", "Preventing sports injuries, muscle tears and bruises, hamstrings, groin pain, shin splints, exertional compartment syndrome, running, tennis and padel, football and skiing injuries, concussion, female athletes and low energy availability, veteran athletes and return to sport.", "s-deporte"),
        ("physiotherapy-and-orthotics", "Physiotherapy and orthotics", "Physiotherapy, rehabilitation and orthotics", "A section of its own: what physiotherapists, rehabilitation physicians and occupational therapists do; therapeutic exercise, strength training, pain education, manual therapy and physical agents; rehabilitation step by step after a joint replacement, a fracture or ligament reconstruction; and orthotics and prosthetics: braces, insoles, limb prostheses, walking aids, casts and assistive products.", "s-fisioterapia"),
        ("emergencies", "Emergencies", "Orthopaedic emergencies", "When to go now: first aid for a fracture or dislocation, major trauma, compartment syndrome, open fractures, vascular or nerve injury, amputation, suspected spinal injury, back pain with red flags, a hot joint with fever, falls in older people, hand wounds and a cast that is too tight. What to do and what not to do.", "s-urgencias"),
        ("tests", "Tests", "Examination and tests", "Musculoskeletal examination and special tests, the Ottawa rules, functional scores, X-rays, ultrasound, MRI, CT, bone scans, bone densitometry, nerve conduction studies, joint aspiration, laboratory tests, biopsy and gait analysis: what each one adds and why an imaging finding does not always explain pain.", "s-pruebas"),
        ("treatments", "Treatments", "Non-surgical and surgical treatment", "Relative rest, ice and heat, immobilisation, reduction, injections, platelet-rich plasma and biological therapies; fracture fixation, external fixation, arthroscopy, knee, hip and shoulder replacement, ligaments, meniscus, rotator cuff, osteotomies, spinal, hand and foot surgery; and before and after surgery: indications, alternatives, risks and recovery.", "s-tratamientos"),
        ("drugs", "Drugs", "Medicines in orthopaedics", "Paracetamol, oral and topical anti-inflammatories, metamizole, opioids, muscle relaxants, neuropathic pain medicines, corticosteroids, local anaesthetics and so-called chondroprotectors; calcium and vitamin D, bisphosphonates, denosumab and bone-forming drugs; heparins and other medicines to prevent clots, tranexamic acid and antibiotics, without individual regimens or doses.", "s-farmacos"),
        ("guidelines", "Guidelines", "Guidelines and scientific societies", "Orthopaedic and rehabilitation societies (SECOT, SERMEF, AAOS, BOA, EFORT) and guidelines on low back pain, osteoarthritis, hip fracture, osteoporosis, shoulder pain, open fractures, thromboprophylaxis, prosthetic joint infection and paediatric orthopaedics, low-value care and joint registries.", "s-guias"),
        ("advances", "Advances", "News and advances", "Robotic and day-case joint replacement, sham surgery trials, 3D printing, drugs for osteoarthritis, artificial intelligence in imaging, cartilage engineering, fracture liaison services, digital rehabilitation, the Achilles tendon, biodegradable implants and osseointegration: key studies and what still needs proving.", "s-novedades"),
        ("history", "History", "History of orthopaedics", "From Egyptian splints and Hippocrates to Andry and the word orthopaedics, plaster of Paris, X-rays, military orthopaedics, hip replacement, arthroscopy, physiotherapy and polio.", "s-historia"),
        ("people", "People", "The people behind orthopaedics", "Hippocrates, Vesalius, Paré, Andry, Pott, Colles, Mathijsen, Thomas, Jones, Röntgen, Küntscher, Trueta, Charnley, Müller and the AO group, Ilizarov, Watanabe, Ponseti, Salter, Kenny, Ling, McMillan, Netter and Codman.", "s-personajes"),
        ("faq", "FAQ", "Frequently asked questions", "Short, clear answers: ice or heat, rest and back pain, whether you need an MRI, cracking knuckles, running and your knees, how long a joint replacement lasts, when to drive, injections, collagen and glucosamine, how long a bone takes to heal, surgery or physiotherapy, insoles for children, mattresses and when to go to A&E after a knock.", "s-faq"),
    ],
}
EXTRA = {"es": [("blog", "Blog"), ("examenes", "Exámenes")], "en": [("blog", "Blog"), ("exams", "Exams")]}
PROJECT = {
    "es": [("quien-esta-detras", "Quién está detrás"), ("enfoque-editorial", "Enfoque editorial"), ("fuentes", "Fuentes"), ("aviso-legal", "Aviso legal"), ("privacidad", "Privacidad"), ("cookies", "Cookies")],
    "en": [("about", "About"), ("editorial-approach", "Editorial approach"), ("sources", "Sources"), ("legal-notice", "Legal notice"), ("privacy", "Privacy"), ("cookies", "Cookies")],
}
MEGA = {
    "es": [("Regiones y lesiones", ["anatomia", "sintomas", "lesiones", "fracturas-y-esguinces", "enfermedades", "columna"]),
           ("Etapas de la vida", ["infantil", "deporte"]),
           ("Recuperar la función", ["fisioterapia-y-ortopedia", "tratamientos", "farmacos"]),
           ("Urgencias y diagnóstico", ["urgencias", "pruebas"]),
           ("Saber más", ["guias", "novedades", "historia", "personajes"]),
           ("Aprender", ["preguntas-frecuentes", "blog", "examenes"])],
    "en": [("Regions and injuries", ["anatomy", "symptoms", "injuries", "fractures-and-sprains", "conditions", "spine"]),
           ("Stages of life", ["children", "sport"]),
           ("Restoring function", ["physiotherapy-and-orthotics", "treatments", "drugs"]),
           ("Emergencies and diagnosis", ["emergencies", "tests"]),
           ("Find out more", ["guidelines", "advances", "history", "people"]),
           ("Learn", ["faq", "blog", "exams"])],
}
TOPNAV = {"es": ["anatomia", "lesiones", "enfermedades", "columna", "fisioterapia-y-ortopedia", "urgencias", "examenes"],
          "en": ["anatomy", "injuries", "conditions", "spine", "physiotherapy-and-orthotics", "emergencies", "exams"]}
NOINDEX_FOLLOW = {"buscar/", "en/search/"}  # páginas útiles para navegar pero fuera del índice y del sitemap
PAIR = {"": "", "quien-esta-detras/": "about/", "enfoque-editorial/": "editorial-approach/", "aviso-legal/": "legal-notice/",
        "privacidad/": "privacy/", "cookies/": "cookies/", "fuentes/": "sources/", "examenes/": "exams/", "temas/": "topics/", "buscar/": "search/"}
for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
    PAIR[a + "/"] = b + "/"

T = {
    "es": dict(skip="Saltar al contenido", menu="Menú", other="EN", other_full="English", otherlang="en", tagline="Comprender el movimiento. Recuperar la función.",
               desc="Enciclopedia de traumatología y cirugía ortopédica en castellano y en inglés, con fisioterapia, rehabilitación y ortopedia técnica: anatomía por regiones, síntomas, lesiones y fracturas, enfermedades del aparato locomotor, columna, ortopedia infantil, deporte, urgencias, pruebas, tratamientos, fármacos y guías. Con fuentes científicas actuales.",
               foot="Traumatología, cirugía ortopédica, fisioterapia y rehabilitación. Información educativa para pacientes, estudiantes y profesionales: un síntoma no es un diagnóstico y una imagen necesita contexto clínico. Esta web no diagnostica ni sustituye una exploración; las decisiones requieren valoración profesional y contexto individual.",
               help="¿Has sufrido un traumatismo grave, tienes un hueso que asoma por una herida, una extremidad fría, pálida o sin pulso, un dolor que no para de aumentar bajo un yeso o una férula, pérdida de fuerza o de sensibilidad en un brazo o una pierna, dolor de espalda con pérdida del control de la orina o las heces o adormecimiento en la zona genital, una articulación caliente e hinchada con fiebre, o una persona mayor tiene dolor de cadera y no puede apoyar la pierna tras una caída? Acude a urgencias o llama al <b>112</b>. No muevas a alguien con una posible lesión de columna salvo peligro inmediato. Para el resto de dudas, consulta a tu <b>médico o pediatra de familia</b>, a tu <b>enfermera</b>, a tu <b>fisioterapeuta</b> o a tu <b>traumatólogo</b>.",
               sec="Secciones", proj="Proyecto", net="Red de webs", read="Leer →", upd="Actualización editorial", refs="Fuentes",
               rev="Revisión clínica", rev_pending="Revisión clínica independiente: pendiente",
               err="¿Has visto un error? Escríbenos a", by="Texto: Alejandro Rosàs, médico de familia",
               author="Creada por Alejandro Rosàs, médico de familia con más de 38 años de experiencia en atención primaria (col. 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Contenido bajo licencia <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.es" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, salvo las imágenes, que conservan la licencia indicada en cada una',
               more="En esta sección", home="Inicio", explore="Explorar", alltopics="Todos los temas →", toc="En este artículo",
               disclaimer="Información educativa con fuentes. Un síntoma no es un diagnóstico y una imagen necesita contexto clínico: esta ficha no diagnostica ni sustituye una exploración ni la valoración de tu médico de familia, tu traumatólogo o tu fisioterapeuta, y no da pautas, dosis ni programas de ejercicio individuales. Ante un traumatismo grave, un hueso expuesto, una extremidad fría o sin pulso, un dolor creciente bajo un yeso, pérdida de fuerza o sensibilidad, o dolor de espalda con pérdida del control de esfínteres, acude a urgencias o llama al 112.",
               posts="Entradas recientes", allposts="Todas las entradas", locale="es_ES"),
    "en": dict(skip="Skip to content", menu="Menu", other="ES", other_full="Español", otherlang="es", tagline="Understand movement. Restore function.",
               desc="An encyclopedia of orthopaedics and trauma surgery in English and Spanish, with physiotherapy, rehabilitation and orthotics: regional anatomy, symptoms, injuries and fractures, musculoskeletal conditions, the spine, paediatric orthopaedics, sport, emergencies, tests, treatments, medicines and guidelines. With up-to-date scientific sources.",
               foot="Orthopaedics, trauma surgery, physiotherapy and rehabilitation. Educational information for patients, students and professionals: a symptom is not a diagnosis and an image needs clinical context. This site does not diagnose or replace an examination; decisions need professional assessment and individual context.",
               help="Have you had a major injury, is a bone showing through a wound, is a limb cold, pale or without a pulse, is pain getting steadily worse under a cast or splint, have you lost strength or feeling in an arm or leg, do you have back pain with loss of bladder or bowel control or numbness around the genitals, a hot swollen joint with a fever, or is an older person unable to put weight on a leg with hip pain after a fall? Go to A&amp;E or call <b>112 in Europe, 999 in the UK, or your local emergency number</b>. Do not move someone with a possible spinal injury unless they are in immediate danger. For anything else, see your <b>GP</b>, your <b>nurse</b>, your <b>physiotherapist</b> or your <b>orthopaedic surgeon</b>.",
               sec="Sections", proj="Project", net="Sister sites", read="Read →", upd="Editorial update", refs="Sources",
               rev="Clinical review", rev_pending="Independent clinical review: pending",
               err="Spotted a mistake? Write to", by="Text: Alejandro Rosàs, family physician",
               author="Created by Alejandro Rosàs, a family physician with over 38 years in primary care (licence 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Content licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, except images, which keep the licence shown on each',
               more="In this section", home="Home", explore="Explore", alltopics="All topics →", toc="In this article",
               disclaimer="Educational information with sources. A symptom is not a diagnosis and an image needs clinical context: this article does not diagnose or replace an examination or assessment by your GP, orthopaedic surgeon or physiotherapist, and gives no individual regimens, doses or exercise programmes. For a major injury, an exposed bone, a cold or pulseless limb, increasing pain under a cast, loss of strength or feeling, or back pain with loss of bladder or bowel control, go to A&E or call emergency services.",
               posts="Latest posts", allposts="All posts", locale="en_GB"),
}
A11Y_PANEL = {
    "es": '<strong>Lectura accesible</strong><div class="a11yc" role="group" aria-label="Tamaño del texto"><button type="button" data-a11y="fs-">A−</button><span class="a11yv" aria-live="polite">100 %</span><button type="button" data-a11y="fs+">A+</button></div><button type="button" data-a11y="hc" aria-pressed="false">Alto contraste</button><button type="button" data-a11y="rm" aria-pressed="false">Detener animaciones</button><button type="button" data-a11y="reset">Restablecer</button><span class="a11yn">Se guarda en este navegador para todas las páginas. También puedes ampliar con Ctrl/Cmd y +.</span>',
    "en": '<strong>Accessible reading</strong><div class="a11yc" role="group" aria-label="Text size"><button type="button" data-a11y="fs-">A−</button><span class="a11yv" aria-live="polite">100 %</span><button type="button" data-a11y="fs+">A+</button></div><button type="button" data-a11y="hc" aria-pressed="false">High contrast</button><button type="button" data-a11y="rm" aria-pressed="false">Stop animations</button><button type="button" data-a11y="reset">Reset</button><span class="a11yn">Saved in this browser for every page. You can also zoom with Ctrl/Cmd and +.</span>',
}
# Red de pedias médicas: primero las que destaca el diseño de la portada (movimiento: reumatología, neurología, hormonas, oncología, pediatría y primaria)
NETWORK = [("Medpedia", "https://medpedia.net"), ("Rheumatopedia", "https://rheumatopedia.com"), ("Neurolopedia", "https://neurolopedia.com"), ("Hormonapedia", "https://hormonapedia.com"), ("Oncolopedia", "https://oncolopedia.com"),
           ("Pediatripedia", "https://pediatripedia.com"), ("Atención Primaria", "https://atencionprimaria.org"), ("Hematopedia", "https://hematopedia.com"), ("Orlpedia", "https://orlpedia.com"), ("Oculopedia", "https://oculopedia.com"),
           ("Oralpedia", "https://oralpedia.org"), ("Gynecolopedia", "https://gynecolopedia.com"), ("Medicapedia", "https://medicapedia.org"), ("Farmacos.ai", "https://farmacos.ai"), ("Geneticapedia", "https://geneticapedia.com"),
           ("Uronephropedia", "https://uronephropedia.com"), ("Epidemiopedia", "https://epidemiopedia.com"), ("Microbiolopedia", "https://microbiolopedia.com"), ("Gastroenteropedia", "https://gastroenteropedia.com"),
           ("Pulmonopedia", "https://pulmonopedia.com"), ("Cardiolopedia", "https://cardiolopedia.com"), ("Psycholopedia", "https://psycholopedia.com"), ("Enfermeria.si", "https://enfermeria.si"),
           ("Dermatolopedia", "https://dermatolopedia.org"), ("Enciclopedias.si", "https://enciclopedias.si")]
NETWORK_TOP = 7  # las 7 primeras se destacan en la portada
MONTHS = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def fdate(d, lang):
    y, m, dd = d[:4], int(d[5:7]), int(d[8:10])
    return f"{dd} de {MONTHS[m-1]} de {y}" if lang == "es" else f"{dd} {MONTHS_EN[m-1]} {y}"


esc = html.escape

# ----- fechas reales de cambio (sitemap «lastmod» y «Actualización editorial») -----
_GIT = None
LASTMOD = {}  # ruta publicada -> fecha ISO (AAAA-MM-DDTHH:MM:SSZ o AAAA-MM-DD)


def _git_info():
    """Una sola consulta a git para todo src/: fecha del último commit de cada archivo y archivos con cambios sin commitear."""
    global _GIT
    if _GIT is None:
        import subprocess
        dates, dirty = {}, set()
        env = dict(os.environ, TZ="UTC")
        try:
            out = subprocess.run(["git", "-c", "core.quotepath=off", "log", "--name-only", "--date=format-local:%Y-%m-%dT%H:%M:%SZ", "--format=%x00%cd", "--", "src"],
                                 cwd=ROOT, env=env, capture_output=True, text=True, check=True).stdout
            cur = None
            for line in out.splitlines():
                if line.startswith("\x00"):
                    cur = line[1:].strip()
                elif line.strip() and cur:
                    dates.setdefault(line.strip(), cur)  # git log va del más reciente al más antiguo
            st = subprocess.run(["git", "-c", "core.quotepath=off", "status", "--porcelain", "--untracked-files=all", "--", "src"],
                                cwd=ROOT, capture_output=True, text=True, check=True).stdout
            for line in st.splitlines():
                dirty.add(line[3:].split(" -> ")[-1].strip().strip('"'))
        except (OSError, subprocess.CalledProcessError):
            pass  # sin git: se usa la fecha de modificación de cada archivo
        _GIT = (dates, dirty)
    return _GIT


def src_lastmod(fp, meta=None):
    """Fecha del último cambio real de una fuente: último commit git; si hay cambios sin commitear o no está en git,
    la fecha de modificación del archivo. Un campo «actualizado»/«updated» posterior en la cabecera tiene prioridad."""
    from datetime import datetime, timezone
    dates, dirty = _git_info()
    rel = os.path.relpath(fp, ROOT).replace(os.sep, "/")
    d = dates.get(rel)
    if d is None or rel in dirty:
        d = datetime.fromtimestamp(os.path.getmtime(fp), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    fm = (meta or {}).get("actualizado") or (meta or {}).get("updated")
    if fm and re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm) and fm > d[:10]:
        d = fm
    return d


def prefix(path):
    d = path.count("/")
    return "./" if d == 0 else "../" * d


AVAIL = {"es": None, "en": None}
EXAM_CFG = os.path.join(ROOT, "tools", "examenes", "traumatolopedia-5.json")
EXAM_Q = os.path.join(ROOT, "tools", "exam", "out", "lote1")


def exams_ready():
    """Las 5 preguntas gratuitas solo se publican si existen la marca src/examenes.ok, la configuración y el banco de preguntas."""
    return (os.path.exists(os.path.join(SRC, "examenes.ok")) and os.path.exists(EXAM_CFG) and os.path.isdir(EXAM_Q)
            and any(f.startswith("q") and f.endswith(".txt") for f in os.listdir(EXAM_Q)))


def avail(lang):
    if AVAIL[lang] is None:
        a = set()
        for s in SECTIONS[lang]:
            d = os.path.join(SRC, lang, s[0])
            if os.path.isdir(d) and any(f.endswith(".md") for f in os.listdir(d)):
                a.add(s[0])
        if os.path.exists(os.path.join(SRC, lang, "datos.py")):
            a.update(u for u, _ in EXTRA[lang] if u != "blog")
        bd = blog_dir(lang)
        if os.path.isdir(bd) and any(f.endswith(".md") for f in os.listdir(bd)):
            a.add("blog")
        if exams_ready():
            a.add("examenes" if lang == "es" else "exams")
        AVAIL[lang] = a
    return AVAIL[lang]


def label(lang, slug):
    for s in SECTIONS[lang]:
        if s[0] == slug:
            return s[1]
    for u, n in EXTRA[lang]:
        if u == slug:
            return n
    return slug


def nav(lang, r):
    base = r + ("en/" if lang == "en" else "")
    t = T[lang]
    tops = list(TOPNAV[lang])
    if lang == "en" and not any(u in avail("en") for u in tops):
        # La versión inglesa aún no tiene secciones: el menú lleva a las secciones en español
        if not any(s[0] in avail("es") for s in SECTIONS["es"]):
            return ""
        es_of = {s[0]: e[0] for s, e in zip(SECTIONS["en"], SECTIONS["es"])}
        es_of.update({u: e for (u, _), (e, _) in zip(EXTRA["en"], EXTRA["es"])})
        items = "".join(f'<a class="mtop" href="{r}{es_of[u]}/" hreflang="es" title="In Spanish">{esc(label(lang, u))}</a>' for u in tops if es_of[u] in avail("es"))
        if "examenes" not in avail("es"):
            items += f'<a class="mtop" href="{EXAMS_MP}" rel="noopener">{esc(label(lang, "exams"))}</a>'
        cols = "".join(f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>' + "".join(f'<li><a href="{r}{es_of[u]}/" hreflang="es">{esc(label(lang, u))} <small>(ES)</small></a></li>' for u in slugs if es_of[u] in avail("es")) + '</ul></div>' for h, slugs in MEGA[lang] if any(es_of[u] in avail("es") for u in slugs))
        cols += f'<div class="mcol"><p class="mh">Project</p><ul><li><a href="{base}about/">About</a></li><li><a href="{base}editorial-approach/">Editorial approach</a></li></ul></div>'
        return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
                f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall">The full encyclopedia is currently in Spanish. <a href="{r}temas/" hreflang="es">All topics (ES)</a></p></div>')
    exu = "examenes" if lang == "es" else "exams"

    def href(u):
        return f"{base}{u}/" if u in avail(lang) else EXAMS_MP

    def ok(u):
        return u in avail(lang) or u == exu
    items = "".join(f'<a class="mtop" href="{href(u)}"' + ('' if u in avail(lang) else ' rel="noopener"') + f'>{esc(label(lang, u))}</a>' for u in tops if ok(u))
    cols = ""
    for h, slugs in MEGA[lang]:
        lis = "".join(f'<li{" class=\"msub\"" if u in ("fracturas-y-esguinces", "fractures-and-sprains") else ""}><a href="{href(u)}">{esc(label(lang, u))}</a></li>' for u in slugs if ok(u))
        if lis:
            cols += f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>{lis}</ul></div>'
    if not cols:
        return items
    return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
            f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall"><a href="{base}{"temas" if lang == "es" else "topics"}/">{t["alltopics"]}</a></p></div>')


def page(lang, path, title, desc, body, *, ldtype="WebPage", extra_ld=None, full_title=False, alt=None, og_type="website", og_img=None, foot_net=True):
    t = T[lang]
    r = prefix(path)
    base = r + ("en/" if lang == "en" else "")
    # La URL pública de un directorio acaba en «/», nunca en «index.html» (canonical, og:url, hreflang)
    path = (path[:-10] if path.endswith("/index.html") or path == "index.html" else path)
    if alt and alt.endswith("index.html"):
        alt = alt[:-10]
    url = SITE + path
    if alt is None:
        rel = path[3:] if lang == "en" else path
        if lang == "es":
            alt = ("en/" + PAIR[rel]) if rel in PAIR else None
            seg = PAIR.get(rel, "").strip("/").split("/")[0]
            proj = [u for u, _ in PROJECT["en"]]
            if alt and seg and seg not in avail("en") and seg not in proj and seg != "topics":
                alt = None
        else:
            inv = {v: k for k, v in PAIR.items()}
            alt = inv.get(rel)
    es_url, en_url = (path, alt) if lang == "es" else (alt, path)
    hreflang = ""
    if es_url is not None and en_url is not None:
        hreflang = (f'<link rel="alternate" hreflang="es" href="{SITE}{es_url}"><link rel="alternate" hreflang="en" href="{SITE}{en_url}">'
                    f'<link rel="alternate" hreflang="x-default" href="{SITE}{es_url}">')
    other_href = r + (en_url if lang == "es" else es_url) if (es_url is not None and en_url is not None) else r + ("en/" if lang == "es" else "")
    has_pair = es_url is not None and en_url is not None
    lang_title = t['other_full'] if has_pair else ("English: esta página solo existe en español; el enlace lleva a la portada en inglés" if lang == "es" else "Español: this page is only in English; the link goes to the Spanish home page")
    ft = title if full_title else f"{title} · {NAME}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "#org", "name": NAME, "url": SITE, "logo": SITE + "assets/favicon.svg"},
        {"@type": "WebSite", "@id": SITE + "#web", "name": NAME, "url": SITE, "inLanguage": ["es", "en"], "publisher": {"@id": SITE + "#org"}},
        dict({"@type": ldtype, "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": lang,
              "isPartOf": {"@id": SITE + "#web"}, "dateModified": TODAY}, **(extra_ld or {}))]}
    sections_links = "".join(f'<a href="{base}{s[0]}/">{esc(s[1])}</a>' for s in SECTIONS[lang] if s[0] in avail(lang)) + "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in EXTRA[lang] if u in avail(lang))
    if lang == "en" and not sections_links:
        sections_links = "".join(f'<a href="{r}{es[0]}/" hreflang="es">{esc(en[1])} <small>(ES)</small></a>' for es, en in zip(SECTIONS["es"], SECTIONS["en"]) if es[0] in avail("es")) + "".join(f'<a href="{r}{es}/" hreflang="es">{esc(n)} <small>(ES)</small></a>' for (es, _), (_, n) in zip(EXTRA["es"], EXTRA["en"]) if es in avail("es"))
    proj_links = "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in PROJECT[lang])
    net_links = "".join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in NETWORK)
    rss = f'<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{base}blog/feed.xml">' if "blog" in avail(lang) else ""
    noindex = '<meta name="robots" content="noindex">' if path.endswith("404.html") else ""
    if path in NOINDEX_FOLLOW:  # buscador: también con ?q=, es la misma página
        noindex = '<meta name="robots" content="noindex,follow">'
    canon = "" if (noindex and path not in NOINDEX_FOLLOW) else f'<link rel="canonical" href="{url}">'
    ogi = SITE + "assets/img/" + og_img + ".jpg" if og_img else SITE + OG_DEFAULT
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<script>try{{var A=JSON.parse(localStorage.getItem("trauma-a11y")||"{{}}"),H=document.documentElement;if(A.fs)H.classList.add("a-fs"+A.fs);if(A.hc)H.classList.add("a-hc");if(A.rm)H.classList.add("a-rm");}}catch(e){{}}</script>
<title>{esc(ft)}</title>
<meta name="description" content="{esc(desc)}">{noindex}
{canon}
{hreflang}
<meta property="og:title" content="{esc(ft)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{NAME}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{t['locale']}"><meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="{ogi}">
<meta name="theme-color" content="{THEME}">
{rss}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/fonts.css?v={V}">
<link rel="stylesheet" href="{r}assets/site.css?v={V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<div class="topband"><div class="wrap"><span>{"Conocimiento médico · Movimiento y función" if lang == "es" else "Medical knowledge · Movement and function"}</span><a href="https://medpedia.net/" rel="noopener">Medpedia ↗</a></div></div>
<header class="top"><div class="wrap">
  <a class="brand" href="{base}" aria-label="{NAME}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="30" height="30" style="display:block"></span>{NAME}</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu">{t['menu']}</button>
  <nav class="menu" id="menu" aria-label="{t['sec']}">{nav(lang, r)}</nav>
  <button class="a11yb" type="button" aria-expanded="false" aria-controls="a11yp" title="{'Lectura accesible' if lang == 'es' else 'Accessible reading'}"><span aria-hidden="true">Aa</span> <span class="a11yt">{'Lectura accesible' if lang == 'es' else 'Accessible reading'}</span></button>
  <a class="lang" href="{other_href}" hreflang="{t['otherlang']}" lang="{t['otherlang']}" aria-label="{lang_title}" title="{lang_title}">{t['other']}</a>
</div>
<div class="a11yp" id="a11yp" hidden><div class="wrap">{A11Y_PANEL[lang]}</div></div></header>

<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="{base}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="30" height="30" style="display:block"></span>{NAME}</a><p style="margin-top:10px">{t['foot']}</p><div class="help">{t['help'].replace('@@BASE@@', base)}</div></div>
    <div><h2 class="fh">{t['sec']}</h2>{sections_links}</div>
    <div><h2 class="fh">{t['proj']}</h2>{proj_links}</div>
    {f'<div><h2 class="fh">{t["net"]}</h2>{net_links}</div>' if foot_net else ""}
  </div>
  <p style="margin:22px 0 0">{t['author']} <a style="display:inline" href="{base}{PROJECT[lang][0][0]}/">{PROJECT[lang][0][1]}</a></p><p style="margin:6px 0 0">{t['tagline']} · {'Forma parte de la red de' if lang == 'es' else 'Part of the'} <a style="display:inline" href="https://medpedia.net/" rel="noopener">Medpedia</a>{'' if lang == 'es' else ' network'}{': exámenes tipo test de traumatología en' if lang == 'es' else ': orthopaedics and trauma multiple-choice exams at'} <a style="display:inline" href="{EXAMS_MP}" rel="noopener">medpedia.net</a></p><p style="margin:6px 0 0">{t['lic']}</p>
</div></footer>
<script src="{r}assets/app.js?v={V}" defer></script>
<script src="{r}assets/buscar.js?v={V}" defer></script>
</body>
</html>
"""


_ROTOS_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "linkcheck", "rotos.json")
ROTOS = set(json.load(open(_ROTOS_F))) if os.path.exists(_ROTOS_F) else set()


def _desenlaza(html):
    """Quita el enlace (deja el texto y la cita) de las URL comprobadas como rotas."""
    if not ROTOS:
        return html
    def f(m):
        return m.group(2) if m.group(1).replace("&amp;", "&") in ROTOS else m.group(0)
    return re.sub(r'<a [^>]*?href="(https?://[^"]+)"[^>]*>(.*?)</a>(?: ↗)?', f, html, flags=re.S)


def write(path, content):
    content = _desenlaza(content)
    fp = os.path.join(OUT, path if path.endswith(".html") or "." in os.path.basename(path) else os.path.join(path, "index.html"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def read_md(fp):
    raw = open(fp, encoding="utf-8").read()
    meta = {}
    if raw.startswith("---"):
        head, raw = raw[3:].split("\n---", 1)
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, raw.strip()


IMG = json.load(open(os.path.join(SRC, "imagenes.json"), encoding="utf-8")) if os.path.exists(os.path.join(SRC, "imagenes.json")) else {}


# Autores limpios para créditos importados de Wikimedia con cadenas técnicas: (autor, obra original de)
ART_FIX = {}
ART_EN = {}


def credit(key, lang="es", plain=False):
    c = IMG.get(key)
    if not c:
        return ""
    art = re.sub(r"\s+", " ", c.get("artist") or "").strip()
    if key in ART_FIX:
        a, orig = ART_FIX[key]
        if lang != "es":
            a, orig = ART_EN.get(a, a), (ART_EN.get(orig, orig) if orig else None)
        art = a + ((", a partir de " if lang == "es" else ", after ") + orig if orig else "")
    if len(art) > 80:
        art = art[:77].rsplit(" ", 1)[0] + "…"
    lic_t = c.get("license") or ""
    if lang == "es":
        art = art.replace("Unknown author", "Autor desconocido").replace("Unknown", "Desconocido")
        lic_t = {"Public domain": "Dominio público", "No restrictions": "Sin restricciones", "Copyrighted free use": "Uso libre con copyright"}.get(lic_t, lic_t)
    src = c.get("source", "Wikimedia Commons")
    if plain:
        return f'{"Imagen" if lang == "es" else "Image"}: {art} · {lic_t} · {src}'
    lic = f'<a href="{esc(c["license_url"])}" rel="license noopener">{esc(lic_t)}</a>' if c.get("license_url") else esc(lic_t)
    return f'<span class="credit">{"Imagen" if lang == "es" else "Image"}: {esc(art)} · {lic} · <a href="{esc(c["page"])}" rel="noopener">{esc(src)}</a></span>'


def has_img(key):
    return bool(key) and (os.path.exists(os.path.join(ROOT, "assets", "img", key + ".jpg")) or (bool(IMG.get(key, {}).get("remoto")) and os.environ.get("GX_REMOTO") == "1"))


def isrc(key, r="@@R@@"):
    return f"{r}assets/img/{key}.jpg"


def figure(key, alt, cap, lang, cls="fig"):
    if not has_img(key):
        return ""
    c = IMG.get(key, {})
    wh = f' width="{c["w"]}" height="{c["h"]}"' if c.get("w") else ""
    return f'<figure class="{cls}"><img src="{isrc(key)}" alt="{esc(alt)}"{wh} loading="lazy" decoding="async"><figcaption>{esc(cap)} {credit(key, lang)}</figcaption></figure>'


def figs(text, lang):
    def rep(m):
        parts = [x.strip() for x in m.group(1).split("|")]
        return "\n" + figure(parts[0], parts[1], parts[2] if len(parts) > 2 else "", lang) + "\n"
    return re.sub(r"^!fig (.+)$", rep, text, flags=re.M)


def _inl(t):
    h = markdown.markdown(t.strip())
    return re.sub(r"^<p>|</p>$", "", h.strip()).replace(" // ", "<br>")


def esquemas(text):
    """Bloques :::esquema (diagrama de flujo) y :::escalones (escalera de tratamiento) dentro de los .md."""
    def flow(m):
        title, body = m.group(2).strip(), m.group(3)
        kind = m.group(1)
        out = []
        if kind == "escalones":
            rows = [l.split("::", 1) for l in body.strip().splitlines() if "::" in l]
            cells = "".join(f'<li style="--i:{i}"><span class="esc-k">{_inl(a)}</span><span class="esc-v">{_inl(b)}</span></li>' for i, (a, b) in enumerate(rows))
            return f'\n<figure class="esq esc"><figcaption class="esq-t">{_inl(title)}</figcaption><ol class="esc-l">{cells}</ol></figure>\n'
        for line in body.strip().splitlines():
            line = line.strip()
            if not line:
                continue
            tag, txt = line[0], line[1:].strip()
            if out:
                out.append('<div class="esq-ar" aria-hidden="true"></div>')
            if tag == "|":
                br = [b.split("::", 1) if "::" in b else ("", b) for b in txt.split("||")]
                cells = "".join(f'<div class="esq-b">' + (f'<span class="esq-l">{_inl(a)}</span>' if a.strip() else "") + f'{_inl(b)}</div>' for a, b in br)
                out.append(f'<div class="esq-br" style="--n:{len(br)}">{cells}</div>')
            else:
                cls = {">": "", "?": " q", "!": " alarm", "=": " ok"}.get(tag, "")
                out.append(f'<div class="esq-n{cls}">{_inl(txt if tag in ">?!=" else line)}</div>')
        return f'\n<figure class="esq"><figcaption class="esq-t">{_inl(title)}</figcaption><div class="esq-flow">{"".join(out)}</div></figure>\n'
    return re.sub(r"^:::(esquema|escalones)[ \t]+(.*?)\n(.*?)^:::[ \t]*$", flow, text, flags=re.M | re.S)


def _tabla_movil(m):
    """Añade data-label a cada celda con el encabezado de su columna (en el móvil la tabla se muestra como fichas)."""
    t = m.group(0)
    hs = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", t.split("</thead>")[0], re.S)] if "</thead>" in t else []
    if not hs:
        return t
    head, body = t.split("</thead>", 1)
    def fila(r):
        i = [0]
        def celda(c):
            k = i[0]; i[0] += 1
            lab = hs[k] if k < len(hs) else ""
            return f'<td{c.group(1)} data-label="{lab.replace(chr(34), "&quot;")}">' if lab else c.group(0)
        return re.sub(r"<td([^>]*)>", celda, r.group(0))
    return head + "</thead>" + re.sub(r"<tr>.*?</tr>", fila, body, flags=re.S)

def md(text, lang):
    text = esquemas(figs(text, lang))
    h = markdown.markdown(text, extensions=["tables", "attr_list", "sane_lists", "toc"], extension_configs={"toc": {"slugify": lambda s, sep: __import__("build_extra").slugify(s)}})
    ref = T[lang]["refs"]
    h = re.sub(rf'(<h2[^>]*>{ref}</h2>\s*)<ol>', r'\1<ol class="refs">', h)
    h = re.sub(r"<table>.*?</table>", _tabla_movil, h, flags=re.S)
    h = re.sub(r"<table>", '<div class="table-scroll"><table class="tcards">', h).replace("</table>", "</table></div>")
    h = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" rel="noopener">', h)
    # cajas: párrafos que empiezan por «Importante:» o «Acude a urgencias»
    h = re.sub(r'<p><strong>(Señales de alarma|Acude a urgencias|Actúa inmediatamente|Importante|Warning signs|Act immediately|Important)([^<]*)</strong>', r'<p class="disclaim alarm"><strong>\1\2</strong>', h)
    h = re.sub(r'<p><strong>(En resumen|In brief|In short)</strong></p>\s*(<ul>.*?</ul>)', r'<aside class="resumen"><p class="resh">\1</p>\2</aside>', h, count=1, flags=re.S)
    return h


def toc(h, lang):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', h)
    if len(hs) < 3:
        return ""
    return f'<nav class="toc" aria-label="{T[lang]["toc"]}"><p class="toch">{T[lang]["toc"]}</p><ol>' + "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", x)}</a></li>' for i, x in hs) + "</ol></nav>"


def strip_tags(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


def load_section(lang, slug):
    d = os.path.join(SRC, lang, slug)
    items = []
    if not os.path.isdir(d):
        return items
    def _k(fn):
        m = re.match(r"(\d+)-", fn)
        return (int(m.group(1)) if m else 10**6, fn)
    for fn in sorted(os.listdir(d), key=_k):
        if fn.endswith(".md"):
            meta, body = read_md(os.path.join(d, fn))
            m = re.match(r"(\d+)-(.+)\.md$", fn)
            meta["slug"] = m.group(2) if m else fn[:-3]
            meta["num"] = m.group(1) if m else fn[:-3]
            meta["body"] = body
            meta["sec"] = slug
            meta["_src"] = os.path.join(d, fn)
            meta["_lastmod"] = src_lastmod(meta["_src"], meta)
            items.append(meta)
    return items


_GLOS = {}
_GLOS_SKIP = {"hueso", "bone", "huesos", "bones", "dolor", "pain", "músculo", "muscle", "articulación", "joint", "rodilla", "knee", "cadera", "hip", "hombro", "shoulder", "columna", "spine", "pie", "foot", "mano", "hand"}


def glos_terms(lang):
    if lang not in _GLOS:
        import runpy
        from build_extra import slugify as _sl
        fp = os.path.join(SRC, lang, "datos.py")
        terms = []
        if os.path.exists(fp):
            for term, d in runpy.run_path(fp)["GLOSARIO"]:
                if term.lower() in _GLOS_SKIP or len(term) < 3:
                    continue
                plain = html.unescape(re.sub(r"<[^>]+>", "", d)).strip()
                if len(plain) > 160:
                    plain = plain[:157].rsplit(" ", 1)[0] + "…"
                terms.append((term, _sl(term), plain))
        terms.sort(key=lambda x: -len(x[0]))
        _GLOS[lang] = terms
    return _GLOS[lang]


def glos_link(h, lang, gl_prefix, maxn=12):
    """Enlaza la primera aparición de cada término del glosario en párrafos y listas."""
    gl = gl_prefix + ("glosario/" if lang == "es" else "glossary/")
    terms = glos_terms(lang)
    if not terms:
        return h
    parts = re.split(r"(<[^>]+>)", h)
    block = {"a": 0, "h": 0, "skip": 0}
    inside = 0
    used = set()
    n = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            tag = m.group(1).lower() if m else ""
            dlt = -1 if part.startswith("</") else 1
            if tag == "a": block["a"] += dlt
            elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"): block["h"] += dlt
            elif tag in ("table", "figcaption", "code", "pre", "aside", "blockquote", "summary", "strong"): block["skip"] += dlt
            elif tag in ("p", "li") and not part.endswith("/>"): inside += dlt
            continue
        if n >= maxn or inside <= 0 or any(v > 0 for v in block.values()) or not part.strip():
            continue
        reps = []
        for term, slug, plain in terms:
            if slug in used or n >= maxn:
                continue
            mm = re.search(r"(?<![\w-])(" + re.escape(term) + r")(?![\w-])", part, re.I)
            if not mm or "\x00" in part[mm.start():mm.end()]:
                continue
            reps.append(f'<a class="gl" href="{gl}#{slug}" title="{esc(plain)}">{mm.group(1)}</a>')
            part = part[:mm.start()] + f"\x00{len(reps)-1}\x00" + part[mm.end():]
            used.add(slug)
            n += 1
        parts[i] = re.sub(r"\x00(\d+)\x00", lambda m2: reps[int(m2.group(1))], part)
    return "".join(parts)


def related(item, allitems, lang, base):
    """Lecturas relacionadas: campo «rel» con rutas sección/slug separadas por comas."""
    out = []
    idx = {f'{i["sec"]}/{i["slug"]}': i for i in allitems}
    for k in [x.strip() for x in item.get("rel", "").split(",") if x.strip()]:
        if k in idx:
            out.append(idx[k])
    if not out:
        return ""
    return (f'<div class="box"><h4>{"Lecturas relacionadas" if lang == "es" else "Related reading"}</h4><ul>'
            + "".join(f'<li><a href="{base}{o["sec"]}/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in out) + "</ul></div>")


ENL = runpy.run_path(os.path.join(SRC, "enlaces.py")) if os.path.exists(os.path.join(SRC, "enlaces.py")) else {}


def red_links(lang, sec, item):
    """Recuadros hacia Medicapedia (historia de la enfermedad) y Farmacos.ai (fichas de fármacos)."""
    if not ENL:
        return "", ""
    en = lang == "en"
    k = f'{sec[0]}/{item["slug"]}'
    if en:
        inv = {v: kk for kk, v in PAIR.items()}
        k = inv.get(k + "/", "").rstrip("/")
    box = callout = ""
    med = ENL["MEDICA"].get(k, [])
    if med:
        if en:
            lis = "".join(f'<li><a href="https://medicapedia.org/en/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_EN"].get(m, ENL["MEDICA_T"][m]))}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>On Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">History · Medicapedia</p><h2 class="red-h">The history of this condition</h2>'
                        f'<p>How it was described, who studied it and how its treatment has changed over the centuries, on Medicapedia, our sister encyclopedia of the history of medicine.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://medicapedia.org/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_T"][m])}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>En Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de esta enfermedad</h2>'
                        f'<p>Cómo se describió, quién la estudió y cómo ha cambiado su tratamiento a lo largo de los siglos, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    mf = ENL.get("MEDICA_F", {}).get(k, [])
    if mf and not en:
        lis = "".join(f'<li><a href="https://medicapedia.org/f/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_FT"][m])}</a> ↗</li>' for m in mf)
        box += f'<div class="box red-med"><h4>Historia de los fármacos</h4><ul>{lis}</ul></div>'
        callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de estos fármacos</h2>'
                    f'<p>Cómo se descubrió cada medicamento y cómo cambió el tratamiento, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    fa = ENL["FARMA"].get(k, [])
    if fa:
        if en:
            lis = "".join(f'<li><a href="https://farmacos.ai/en/drugs/{ENL["DRUG_EN"][m]}" target="_blank" rel="noopener">{esc(ENL["DRUG_EN_T"][ENL["DRUG_EN"][m]])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Drug pages on Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicines · Farmacos.ai</p><h2 class="red-h">Drug information pages</h2>'
                        f'<p>What each medicine is for, how to take it, side effects and interactions, based on the official product information, on Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://farmacos.ai/es/farmacos/{m}" target="_blank" rel="noopener">{esc(ENL["DRUG"][m])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Fichas en Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicamentos · Farmacos.ai</p><h2 class="red-h">Fichas de los fármacos</h2>'
                        f'<p>Para qué sirve cada medicamento, cómo se toma, efectos adversos e interacciones, con la ficha técnica oficial, en Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
    return box, callout


ES_OF_EN = {}


def en_links(text, es_sec):
    """Fichas inglesas escritas con rutas españolas: apuntan a la ficha inglesa si existe y, si no, a la española."""
    secs = {s[0] for s in SECTIONS["es"]} | {u for u, _ in EXTRA["es"]}

    def target(es_path):
        en = PAIR.get(es_path)
        top = es_path.split("/")[0]
        if en and (en.split("/")[0] in avail("en")):
            return "../../" + en
        return "../../../" + es_path

    def rep2(m):
        a, b, h = m.group(1), m.group(2), m.group(3) or ""
        if a not in secs:
            return m.group(0)
        return "](" + target(f"{a}/{b}/" if b else f"{a}/") + h + ")"

    text = re.sub(r"\]\(\.\./\.\./([a-z0-9-]+)/(?:([a-z0-9-]+)/)?(#[^)]*)?\)", rep2, text)
    text = re.sub(r"\]\(\.\./([a-z0-9-]+)/(#[^)]*)?\)", lambda m: "](" + target(f"{es_sec}/{m.group(1)}/") + (m.group(2) or "") + ")", text)
    return text


def to_en(text):
    """Convierte rutas relativas españolas (../enfermedades/asma/) a sus equivalentes ingleses, si existen."""
    def rep(m):
        pre, a, b = m.group(1), m.group(2), m.group(3)
        if b:
            en = PAIR.get(f"{a}/{b}/")
            return pre + en if en else m.group(0)
        en = PAIR.get(f"{a}/")
        return pre + en if en else m.group(0)
    return re.sub(r"((?:\.\./)+)([a-z0-9-]+)/(?:([a-z0-9-]+)/)?", rep, text)


def en_rel(rel):
    out = []
    for k in [x.strip() for x in rel.split(",") if x.strip()]:
        en = PAIR.get(k + "/")
        if en:
            out.append(en.rstrip("/"))
    return ", ".join(out)


def review_of(item, lang):
    """Revisión clínica independiente de la cabecera: revisor/especialidad/revision (ES) o reviewer/specialty/reviewed (EN).
    Acepta también el antiguo «revisado» como fecha. Devuelve None si no consta ninguna revisión."""
    keys = ("revisor", "especialidad", "revision") if lang == "es" else ("reviewer", "specialty", "reviewed")
    name, spec, date = (item.get(k, "").strip() for k in keys)
    date = date or item.get("revisado", "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        date = ""
    if not (name or date):
        return None
    return {"name": name, "specialty": spec, "date": date}


# Láminas anatómicas (tools/ilustraciones/laminas.json): figura principal de las fichas de anatomía por regiones,
# con su crédito y su licencia (no dependen de src/imagenes.json). Si el JSON o los archivos aún no existen, no se muestra nada.
LAMINAS_JSON = os.path.join(ROOT, "tools", "ilustraciones", "laminas.json")
_LAM = None


def laminas():
    """Entradas válidas de laminas.json; en «_f» el archivo real de cada idioma (comprobado con glob) o None."""
    global _LAM
    if _LAM is None:
        import glob
        try:
            data = json.load(open(LAMINAS_JSON, encoding="utf-8"))
        except (OSError, ValueError):
            data = []
        if isinstance(data, dict):
            data = data.get("laminas") or [v for v in data.values() if isinstance(v, dict)]
        _LAM = []
        for e in data if isinstance(data, list) else []:
            if not isinstance(e, dict) or not e.get("ficha"):
                continue
            f = {}
            for lang in ("es", "en"):
                fn = os.path.basename(str(e.get(lang) or "").strip())
                f[lang] = fn if fn and glob.glob(os.path.join(ROOT, "assets", "img", glob.escape(fn))) else None
            if f["es"] or f["en"]:
                _LAM.append(dict(e, ficha=str(e["ficha"]).strip("/"), _f=f))
    return _LAM


def anat_entries(lang, sec, slug):
    """Láminas de una ficha (clave «sección-es/slug-es»), solo las que tienen archivo en el idioma de la página."""
    key = f"{sec}/{slug}"
    if lang == "en":
        inv = {v: k for k, v in PAIR.items()}
        key = inv.get(key + "/", "").rstrip("/")
    return [e for e in laminas() if e["ficha"] == key and e["_f"][lang]]


def img_size(fn):
    try:
        fp = os.path.join(ROOT, "assets", "img", fn)
        if fn.endswith(".svg"):
            head = open(fp, encoding="utf-8").read(4000)
            m = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', head)
            return (round(float(m.group(1))), round(float(m.group(2)))) if m else None
        from PIL import Image
        with Image.open(fp) as im:
            return im.size
    except Exception:
        return None


def lam_credit(e, lang):
    """Crédito de una lámina: autor/obra, licencia enlazada y enlace al original."""
    es_ = lang == "es"
    cred = (e.get("credito_" + lang) or e.get("credito_es") or "").strip()
    lic, licu, url = (e.get("licencia") or "").strip(), (e.get("licencia_url") or "").strip(), (e.get("url") or "").strip()
    out = esc(cred)
    if lic and licu and lic in cred:
        out = esc(cred).replace(esc(lic), f'<a href="{esc(licu)}" rel="license noopener">{esc(lic)}</a>', 1)
    elif lic:
        out += (" · " if out else "") + (f'<a href="{esc(licu)}" rel="license noopener">{esc(lic)}</a>' if licu else esc(lic))
    if url:
        out += (" · " if out else "") + f'<a href="{esc(url)}" rel="noopener">{"Original" if not es_ else "Original"}</a>'
    return f'<span class="credit">{out}</span>' if out else ""


def anat_figure(e, lang, hero=True):
    fn = e["_f"][lang]
    wh = img_size(fn) or ((e["w"], e["h"]) if e.get("w") and e.get("h") else None)
    alt = e.get("alt_" + lang) or e.get("titulo_" + lang) or ""
    tit = e.get("titulo_" + lang) or ""
    size = f' width="{wh[0]}" height="{wh[1]}"' if wh else ""
    big = "Ampliar la lámina en una pestaña nueva" if lang == "es" else "Open the plate full size in a new tab"
    return (f'<figure class="fig{" hero" if hero else ""} anat"><a href="@@R@@assets/img/{fn}" target="_blank" rel="noopener" title="{big}">'
            f'<img src="@@R@@assets/img/{fn}" alt="{esc(alt)}"{size} decoding="async"{"" if hero else " loading=\"lazy\""}></a>'
            f'<figcaption>{"<strong>" + esc(tit) + "</strong> " if tit else ""}{lam_credit(e, lang)}</figcaption></figure>')


def article_page(lang, sec, item, siblings, search, allitems):
    t = T[lang]
    if lang == "en" and not item.get("_mapped"):
        es_sec = ES_OF_EN.get(sec[0], sec[0])
        item["body"] = en_links(item["body"], es_sec)
        item["rel"] = en_rel(item.get("rel", ""))
        item["_mapped"] = True
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/{item['slug']}/"
    r = prefix(path)
    base = r + lp
    body_html = glos_link(md(item["body"], lang), lang, r + lp)
    red_box, red_call = red_links(lang, sec, item)
    if red_call:
        i = body_html.rfind('<h2 id="fuentes"')
        body_html = body_html[:i] + red_call + body_html[i:] if i >= 0 else body_html + red_call
    disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if item.get("health") == "si" else ""
    if sec[0] in ("calculadoras", "calculators"):
        w = f'<div class="calc" data-calc="{int(item["num"])}" data-lang="{lang}"></div><script src="{r}assets/calc.js?v={V}" defer></script>'
        i = body_html.find("<h2")
        body_html = body_html[:i] + w + body_html[i:] if i >= 0 else w + body_html
    hero = ficha = ""
    anats = anat_entries(lang, sec[0], item["slug"])
    if item.get("vida"):
        rows = ([("Vida", "vida"), ("País", "pais"), ("Campo", "campo"), ("Aportación clave", "aporte"), ("Reconocimientos", "premio")] if lang == "es" else
                [("Life", "vida"), ("Country", "pais"), ("Field", "campo"), ("Key contribution", "aporte"), ("Honours", "premio")])
        img = f'<img src="{isrc(item["img"])}" alt="{esc(item["title"])}" loading="lazy">' if has_img(item.get("img")) else ""
        cred = f'<p class="fcred">{credit(item["img"], lang)}</p>' if has_img(item.get("img")) else ""
        ficha = f'<div class="box ficha">{img}<h4>{esc(item["title"])}</h4><dl>' + "".join(f'<dt>{a}</dt><dd>{esc(item[k])}</dd>' for a, k in rows if item.get(k)) + f'</dl>{cred}</div>'
    elif anats:
        hero = anat_figure(anats[0], lang)
        extra_figs = "".join(anat_figure(e, lang, False) for e in anats[1:])
        if extra_figs:  # segundas vistas: antes del segundo apartado
            k = [m.start() for m in re.finditer(r"<h2[ >]", body_html)]
            body_html = body_html[:k[1]] + extra_figs + body_html[k[1]:] if len(k) > 1 else body_html + extra_figs
    elif item.get("img"):
        hero = figure(item["img"], item.get("img_alt", item["title"]), item.get("img_pie", ""), lang, "fig hero")
    # Barra lateral corta: primero las fichas del mismo grupo, como máximo 8, y un enlace al catálogo completo
    others = [s for s in siblings if s["slug"] != item["slug"]]
    same = [s for s in others if s.get("grupo") and s.get("grupo") == item.get("grupo")]
    pick = (same + [s for s in others if s not in same])[:8]
    sib = "".join(f'<li><a href="{base}{sec[0]}/{s["slug"]}/">{esc(s["title"])}</a></li>' for s in pick)
    if len(others) > len(pick):
        sib += f'<li class="all"><a href="{base}{sec[0]}/"><b>{"Ver las" if lang == "es" else "See all"} {len(siblings)} →</b></a></li>'
    crumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="{base}">{t["home"]}</a> › <a href="{base}{sec[0]}/">{esc(sec[1])}</a></nav>'
    lastmod = item.get("_lastmod") or TODAY
    upd = lastmod[:10]
    LASTMOD[path] = lastmod
    # Actualización editorial (último cambio del texto) separada de la revisión clínica independiente
    rv = review_of(item, lang)
    if rv:
        who = ", ".join(esc(x) for x in (rv["name"], rv["specialty"]) if x)
        rev_html = f'{t["rev"]}: {who}' + (f', <time datetime="{rv["date"]}">{fdate(rv["date"], lang)}</time>' if rv["date"] else "")
    else:
        rev_html = t["rev_pending"]
    if sec[0] in ("fisioterapia-y-ortopedia", "physiotherapy-and-orthotics"):
        lead_note = ('<p class="scope-note"><strong>Competencias según el país.</strong> Las funciones del fisioterapeuta, el médico rehabilitador, el terapeuta ocupacional, el técnico ortopédico y el podólogo que se describen corresponden sobre todo al sistema español y cambian de un país a otro. Los ejercicios son orientativos: el programa lo adapta tu equipo a tu lesión y a tu fase de recuperación.</p>' if lang == "es" else
                     '<p class="scope-note"><strong>Scope varies by country.</strong> The roles of physiotherapists, rehabilitation physicians, occupational therapists, orthotists and podiatrists described here mainly reflect the Spanish system and differ from country to country. Exercises are for guidance only: your team adapts the programme to your injury and stage of recovery.</p>')
    else:
        lead_note = ""
    byline = (f'<p class="byline"><a href="{base}{PROJECT[lang][0][0]}/">{t["by"]}</a> · {t["upd"]}: <time datetime="{upd}">{fdate(upd, lang)}</time></p>'
              f'<p class="byline revision">{rev_html}</p>')
    body = f"""<header class="phead wrap">{crumbs}<span class="eyebrow">{esc(sec[1])}</span><h1>{esc(item['title'])}</h1><p class="lead">{esc(item['desc'])}</p>{byline}{lead_note}</header>
<div class="wrap article{' has-ficha' if ficha else ''}"><article class="prose">{disc}{hero}{toc(body_html, lang)}{body_html}<p class="meta">{t['err']} <a href="mailto:{MAIL}">{MAIL}</a></p></article>
<aside class="aside">{ficha}{related(item, allitems, lang, base)}{red_box}<div class="box"><h4>{t['more']}: {esc(sec[1])}</h4><ul>{sib}</ul></div></aside></div>"""
    body = body.replace("@@R@@", r)
    ldtype = "MedicalWebPage" if item.get("health") == "si" else "Article"
    extra = {"headline": item["title"], "author": {"@type": "Person", "@id": SITE + "quien-esta-detras/#autor", "name": "Alejandro Rosàs", "url": SITE + "quien-esta-detras/",
             "jobTitle": "Médico de familia" if lang == "es" else "Family physician", "hasCredential": "Medicina Preventiva y Salud Pública"}, "datePublished": item.get("updated", TODAY), "dateModified": upd}
    if anats:
        extra["image"] = SITE + "assets/img/" + anats[0]["_f"][lang]
    elif has_img(item.get("img")):
        extra["image"] = SITE + "assets/img/" + item["img"] + ".jpg"
    if ldtype == "MedicalWebPage" and rv and rv["date"]:
        extra["lastReviewed"] = rv["date"]  # solo si consta una revisión clínica real en la cabecera
        if rv["name"]:
            extra["reviewedBy"] = {"@type": "Person", "name": rv["name"], **({"jobTitle": rv["specialty"]} if rv["specialty"] else {})}
    write(path, page(lang, path, item["title"], item["desc"], body, ldtype=ldtype, extra_ld=extra, og_type="article", alt=item.get("alt"),
                     og_img=item.get("img") if has_img(item.get("img")) else None))
    search.append({"t": item["title"], "d": item["desc"], "u": path[len(lp):], "k": sec[1] + (" · " + item["grupo"] if item.get("grupo") else ""), "h": " · ".join(strip_tags(x) for x in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", body_html))[:400], "n": strip_tags(body_html.replace("@@R@@", ""))[:2000]})


# Mientras llega la foto propia de una tarjeta, puede usar otra foto local (clave -> clave de respaldo).
CARD_FALLBACK = {}


def card_img(key, r, w=640, h=360):
    if key and not has_img(key) and has_img(CARD_FALLBACK.get(key)):
        key = CARD_FALLBACK[key]
    if not has_img(key):
        return ""
    return f'<span class="cimg"><img src="{isrc(key, r)}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'


def section_index(lang, sec, items, search):
    t = T[lang]
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/"
    r = prefix(path)
    groups = {}
    order = []
    breves = [it for it in items if it.get("breve")]
    items_all, items = items, [it for it in items if not it.get("breve")]
    for it in items:
        g = it.get("grupo", "")
        if g not in groups:
            groups[g] = []; order.append(g)
        groups[g].append(it)

    def card(i, it):
        sub = f'<span class="tag">{esc(it["vida"])}</span>' if it.get("vida") else (f'<span class="tag">{esc(it["grupo"])}</span>' if it.get("grupo") else "")
        return f'<a class="card{" person" if it.get("vida") else ""}" href="./{it["slug"]}/">{card_img(it.get("img"), r)}{sub}<h3>{esc(it["title"])}</h3><p>{esc(it["desc"])}</p><span class="more">{t["read"]}</span></a>'
    if len(order) > 1 and sec[0] not in ("guias-de-actuacion", "treatment-guides"):
        chips = "".join(f'<a class="tchip" href="#{__import__("build_extra").slugify(g)}">{esc(g)} <small>{len(groups[g])}</small></a>' for g in order)
        grids = "".join(f'<h2 id="{__import__("build_extra").slugify(g)}" class="gh">{esc(g)}</h2><div class="grid">' + "".join(card(i, it) for i, it in enumerate(groups[g], 1)) + "</div>" for g in order)
        content = f'<div class="tchips" style="margin:0 0 18px">{chips}</div>{grids}'
    else:
        content = '<div class="grid">' + "".join(card(i, it) for i, it in enumerate(items, 1)) + "</div>"
    if breves:
        bh = "Guías breves" if lang == "es" else "Short guides"
        content += f'<h2 class="gh">{bh}</h2><p class="tchips">' + "".join(f'<a class="tchip" href="./{it["slug"]}/">{esc(it["title"])}</a>' for it in breves) + "</p>"
    items = items_all
    XL = {"lesiones": ("../fracturas-y-esguinces/", "<strong>Capítulo de fracturas, luxaciones y esguinces.</strong> Las fichas de esta sección tratan cada lesión; el capítulo complementario explica cómo se clasifican, diagnostican y tratan las fracturas, sus complicaciones, las fracturas que faltan aquí y los esguinces, con una guía que las reúne todas.", "Ir al capítulo de fracturas y esguinces →"),
          "injuries": ("../fractures-and-sprains/", "<strong>Fractures, dislocations and sprains chapter.</strong> The articles in this section cover each injury; the companion chapter explains how fractures are classified, diagnosed and treated, their complications, the fractures not covered here and sprains, with a guide that brings them all together.", "Go to the fractures and sprains chapter →"),
          "fracturas-y-esguinces": ("../lesiones/", "<strong>Complementa la sección Lesiones.</strong> Las fracturas y esguinces más frecuentes (clavícula, húmero, muñeca, escafoides, cadera, tobillo, esguince de tobillo…) están en Lesiones; aquí está lo que las completa, sin repetirlas.", "Ver las lesiones →"),
          "fractures-and-sprains": ("../injuries/", "<strong>Complements the Injuries section.</strong> The most common fractures and sprains (clavicle, humerus, wrist, scaphoid, hip, ankle, ankle sprain…) are in Injuries; this chapter adds what completes them, without repeating them.", "See injuries →")}
    xl = f'<p class="scope-note">{XL[sec[0]][1]} <a href="{XL[sec[0]][0]}">{XL[sec[0]][2]}</a></p>' if sec[0] in XL else ""
    body = f"""<header class="phead wrap"><span class="eyebrow">{esc(sec[1])}</span><h1>{esc(sec[2])}</h1><p class="lead">{esc(sec[3])}</p>{xl}</header>
<section class="wrap section" style="padding-top:0">{content}</section>"""
    LASTMOD[path] = max(it.get("_lastmod") or TODAY for it in items)
    write(path, page(lang, path, sec[2], sec[3], body, ldtype="CollectionPage", og_img=sec[4] if has_img(sec[4]) else None))
    search.append({"t": sec[2], "d": sec[3], "u": path[len(lp):], "k": sec[1], "n": " ".join(i["title"] for i in items)})


def topics_page(lang, allsec, search):
    lp = "en/" if lang == "en" else ""
    slug = "temas" if lang == "es" else "topics"
    path = f"{lp}{slug}/"
    r = prefix(path)
    title = "Todos los temas" if lang == "es" else "All topics"
    desc = ("Todas las secciones de Traumatolopedia: anatomía por regiones, síntomas, lesiones y fracturas, enfermedades del aparato locomotor, columna, ortopedia infantil, deporte, fisioterapia, rehabilitación y ortopedia técnica, urgencias, pruebas, tratamientos, fármacos, guías, novedades, historia, personajes y preguntas frecuentes." if lang == "es"
            else "Every section of Traumatolopedia: regional anatomy, symptoms, injuries and fractures, musculoskeletal conditions, the spine, paediatric orthopaedics, sport, physiotherapy, rehabilitation and orthotics, emergencies, tests, treatments, medicines, guidelines, advances, history, people and FAQ.")
    word = "artículos" if lang == "es" else "articles"
    cards = "".join(f'<a class="card" href="../{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(s[1])}</span><h3>{esc(s[2])}</h3><p>{esc(s[3])}</p><span class="more">{len(allsec.get(s[0], []))} {word} →</span></a>'
                    for s in SECTIONS[lang] if allsec.get(s[0]))
    body = f"""<header class="phead wrap"><span class="eyebrow">{"Mapa del sitio" if lang == "es" else "Site map"}</span><h1>{title}</h1><p class="lead">{desc}</p></header>
<section class="wrap section" style="padding-top:0"><div class="grid">{cards}</div></section>"""
    write(path, page(lang, path, title, desc, body, ldtype="CollectionPage"))
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": title, "n": ""})


def simple_page(lang, slug, search):
    lp = "en/" if lang == "en" else ""
    meta, body = read_md(os.path.join(pages_dir(lang), slug + ".md"))
    path = f"{lp}{slug}/"
    h = md(body, lang).replace("@@R@@", prefix(path))
    out = f"""<header class="phead wrap"><span class="eyebrow">{esc(meta.get('eyebrow', ''))}</span><h1>{esc(meta['title'])}</h1><p class="lead">{esc(meta['desc'])}</p></header>
<div class="wrap narrow prose">{h}</div>"""
    write(path, page(lang, path, meta["title"], meta["desc"], out))
    search.append({"t": meta["title"], "d": meta["desc"], "u": path[len(lp):], "k": meta.get("eyebrow", ""), "n": strip_tags(h)[:400]})
    return meta


def sitemap_lastmod(urls):
    """lastmod de cada URL: la fecha real de su fuente (fichas, entradas del blog, páginas del proyecto) y, en las páginas
    generadas (portada, índices, blog, temas), la fecha más reciente de sus contenidos."""
    src_of = {}
    for lang in ("es", "en"):
        lp = "en/" if lang == "en" else ""
        bd = blog_dir(lang)
        if os.path.isdir(bd):
            for fn in os.listdir(bd):
                if fn.endswith(".md"):
                    src_of[f"{lp}blog/{fn[11:-3]}/"] = os.path.join(bd, fn)
        pd = pages_dir(lang)
        if os.path.isdir(pd):
            for fn in os.listdir(pd):
                if fn.endswith(".md"):
                    src_of[f"{lp}{fn[:-3]}/"] = os.path.join(pd, fn)
    lm = dict(LASTMOD)
    for u, fp in src_of.items():
        if u not in lm:
            lm[u] = src_lastmod(fp, read_md(fp)[0] if fp.endswith(".md") else None)
    def newest(pred):
        v = [d for u, d in lm.items() if pred(u)]
        return max(v) if v else TODAY
    for lp in ("", "en/"):
        lm.setdefault(f"{lp}blog/", newest(lambda u: u.startswith(f"{lp}blog/") and u != f"{lp}blog/"))
        lang_pred = (lambda u: u.startswith("en/")) if lp else (lambda u: not u.startswith("en/"))
        lm.setdefault("en/topics/" if lp else "temas/", newest(lambda u: u in LASTMOD and lang_pred(u)))  # todas las fichas
        top = newest(lang_pred)
        for u in urls:
            if lang_pred(u) and u not in lm:
                lm[u] = top  # portada y otras páginas generadas: el contenido más reciente del idioma
    return lm


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    if os.environ.get("GX_REMOTO") == "1" and os.path.isdir(os.path.join(ROOT, "_img")):
        shutil.copytree(os.path.join(ROOT, "_img"), os.path.join(OUT, "_img"))
    for f in os.listdir(os.path.join(ROOT, "static")):
        shutil.copy(os.path.join(ROOT, "static", f), OUT)
    import build_extra
    bd = blog_dir("en")
    if os.path.isdir(bd):
        for fn in os.listdir(bd):
            if fn.endswith(".md"):
                m = re.search(r"^es:\s*(\S+)", open(os.path.join(bd, fn), encoding="utf-8").read().split("\n---", 1)[0], re.M)
                if m:
                    PAIR[f"blog/{m.group(1)}/"] = f"blog/{fn[11:-3]}/"
    for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
        ES_OF_EN[b] = a
        en_items = {i["num"]: i["slug"] for i in load_section("en", b)}
        for i in load_section("es", a):
            if i["num"] in en_items:
                PAIR[f"{a}/{i['slug']}/"] = f"{b}/{en_items[i['num']]}/"
    for lang in ("es", "en"):
        search = []
        allsec = {}
        allitems = []
        for sec in SECTIONS[lang]:
            allsec[sec[0]] = load_section(lang, sec[0])
            allitems += allsec[sec[0]]
        for sec in SECTIONS[lang]:
            items = allsec[sec[0]]
            if not items:
                continue
            section_index(lang, sec, items, search)
            for it in items:
                article_page(lang, sec, it, items, search, allitems)
        if any(allsec.values()):
            topics_page(lang, allsec, search)
        globals()["ALLSEC_ES" if lang == "es" else "ALLSEC_EN"] = allsec
        build_extra.build(lang, globals(), allsec, search)
        if lang == "es":
            SEARCH_ES = list(search)
        if lang == "en" and not any(allsec.values()):
            search = search + SEARCH_ES  # la edición inglesa busca también en los artículos en español
        with open(os.path.join(OUT, "assets", f"search-{lang}.json"), "w", encoding="utf-8") as f:
            json.dump(search, f, ensure_ascii=False)
    # Exámenes tipo test: 5 preguntas gratuitas (lote 1) con el motor común de las pedias; sin banco de preguntas no se generan
    if exams_ready():
        import subprocess, tempfile
        c = open(EXAM_CFG, encoding="utf-8").read().replace("@@OUT@@", OUT).replace("@@Q@@", EXAM_Q)
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
            tf.write(c)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "examenes", "build_examen.py"), tf.name], check=True)
        os.unlink(tf.name)
    urls = []
    for dp, dn, fn in os.walk(OUT):
        for f in fn:
            if f == "index.html":
                urls.append(os.path.relpath(os.path.join(dp, f), OUT).replace("\\", "/")[:-10])
    # Fuera del sitemap: el buscador y cualquier página marcada noindex
    def _noindex(u):
        with open(os.path.join(OUT, u, "index.html"), encoding="utf-8") as f:
            return re.search(r'<meta name="robots" content="noindex', f.read(8192)) is not None
    urls = [u for u in urls if u not in NOINDEX_FOLLOW and not _noindex(u)]
    urls.sort(key=lambda u: (u.startswith("en/"), u.count("/"), u))
    lm = sitemap_lastmod(urls)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{SITE}{u}</loc><lastmod>{lm[u]}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    kf = os.path.join(ROOT, "tools", "indexnow.key")
    if os.path.exists(kf):  # clave IndexNow: el archivo <clave>.txt en la raíz de la web
        key = open(kf).read().strip()
        open(os.path.join(OUT, f"{key}.txt"), "w").write(key)
    print(len(urls), "páginas")


if __name__ == "__main__":
    main()
