# Guía de redacción de Traumatolopedia

Traumatolopedia (traumatolopedia.com) es una enciclopedia de **traumatología y cirugía ortopédica, con fisioterapia, rehabilitación y ortopedia técnica**, en castellano y en inglés, con el mismo protagonismo para las dos. Sigue la portada que diseñó Alex («Comprender el movimiento. Recuperar la función.» / «Understand movement. Restore function.»): anatomía por regiones (hombro, codo, muñeca y mano, columna cervical y lumbar, cadera, rodilla, tobillo y pie), síntomas, lesiones y fracturas, enfermedades del aparato locomotor, columna, ortopedia infantil, deporte, **fisioterapia, rehabilitación y ortopedia técnica** (apartado propio que pide Alex), urgencias, pruebas (incluida la exploración clínica), tratamientos conservadores y quirúrgicos, fármacos, guías, novedades, historia, personajes y preguntas frecuentes. Es gemela de Hematopedia, Orlpedia, Oculopedia, Rheumatopedia y Neurolopedia, dentro de la red de Medpedia (medpedia.net). Autor: **Alejandro Rosàs, médico de familia** con más de 38 años en atención primaria (escribe con la voz de un clínico de primaria que ve a diario lumbalgias, hombros dolorosos, esguinces y artrosis, pide radiografías con criterio, infiltra cuando procede y sabe cuándo derivar; nunca se presenta como traumatólogo). Público: **pacientes y familias**, estudiantes de medicina, enfermería y fisioterapia, residentes (MIR de COT, de rehabilitación y de medicina familiar) y profesionales de atención primaria. Lenguaje claro pero riguroso, sin alarmar. Castellano de España. Hoy es **12 de diciembre de 2026**.

Principios que la web repite: **un síntoma no es un diagnóstico** y **una alteración en una imagen no siempre explica el dolor** (degeneración discal, roturas meniscales degenerativas o tendinopatías asintomáticas son frecuentes); en la mayoría de los problemas musculoesqueléticos **el ejercicio y la educación son la base del tratamiento**, y la cirugía tiene indicaciones concretas; se explican **indicaciones, alternativas, incertidumbres, riesgos y recuperación** (decisión compartida), **sin pautas ni dosis individualizadas** (remite a la ficha técnica y al profesional); distingue **práctica establecida, terapias en investigación y desinformación**; cada cifra lleva su **año y su fuente**. La web es independiente: no recomienda centros, cirujanos, clínicas ni marcas comerciales (implantes, plantillas, suplementos).

Distingue lo que hace cada profesional: el **traumatólogo y cirujano ortopédico** (COT: diagnóstico y tratamiento quirúrgico y no quirúrgico de lesiones y enfermedades del aparato locomotor), el **médico rehabilitador** (medicina física y rehabilitación: valoración funcional, prescripción de rehabilitación, órtesis, prótesis y ayudas técnicas, infiltraciones), el **fisioterapeuta** (ejercicio terapéutico, terapia manual, educación, agentes físicos), el **terapeuta ocupacional**, el **técnico ortopédico** (órtesis, prótesis, plantillas), el **podólogo**, la **enfermera** (curas, yesos, heridas, tromboprofilaxis, educación, gestión de casos en fractura de cadera), el **reumatólogo** (enfermedades inflamatorias y metabólicas), el **radiólogo**, el **médico de familia y el pediatra** (primera valoración, tratamiento inicial, solicitud razonada de pruebas, derivación y seguimiento) y el **médico del deporte**.

Alex pide **máxima calidad científica, como en Oculopedia, Orlpedia y Hematopedia**: contenidos **muy completos y extensos**, con **fuentes vigentes, pertinentes, fiables y contrastadas**, y que aborde sobre todo **las enfermedades más frecuentes, sus tratamientos y la rehabilitación**.

**Textos propios.** Redacta de cero; no copies ni parafrasees textos de ninguna web.

El catálogo completo (sección, número, slugs, títulos, grupos e imagen) está en `/home/user/traumatolopedia/CATALOGO.txt`. **Solo enlaza a fichas del catálogo.**

Modelos del formato (de la gemela Pulmonopedia; léelos antes de empezar: tono, densidad de datos y estructura son el modelo, el contenido debe ser nuevo):
- Enfermedad: `/home/user/traumatolopedia/tools/EJEMPLO-pulmo-enfermedad.md` (y su versión inglesa `EJEMPLO-pulmo-enfermedad-EN.md`)
- Prueba: `tools/EJEMPLO-pulmo-prueba.md` · Fármaco: `tools/EJEMPLO-pulmo-farmaco.md` · Guía: `tools/EJEMPLO-pulmo-guia.md` · Novedad: `tools/EJEMPLO-pulmo-novedad.md` · Personaje: `tools/EJEMPLO-pulmo-personaje.md`

## Enfoque de atención primaria, rehabilitación y equipo (lo pide Alex)

En cada ficha de problema de salud incluye, cuando aplique:
- **Qué se hace en atención primaria** (anamnesis dirigida: mecanismo de lesión, tiempo de evolución, banderas rojas y amarillas; exploración con maniobras clave; reglas de decisión como Ottawa de tobillo y rodilla o NEXUS/canadiense para columna cervical; cuándo pedir radiografía y cuándo **no** hace falta imagen; analgesia escalonada; ejercicio y educación; incapacidad temporal y vuelta al trabajo) y **cuándo derivar**: **urgente (el mismo día, urgencias hospitalarias)**, preferente o normal, a traumatología, a rehabilitación o a fisioterapia (tabla breve de criterios de derivación). Recuerda las urgencias: **fractura abierta**, **extremidad fría, pálida o sin pulso**, **síndrome compartimental**, **déficit neurológico progresivo**, **síndrome de cola de caballo** (retención urinaria, anestesia en silla de montar), **sospecha de artritis séptica** (articulación caliente con fiebre, especialmente con prótesis), **luxación no reducida**, **cadera dolorosa tras una caída en una persona mayor** y **dolor de espalda con banderas rojas** (antecedente de cáncer, fiebre, pérdida de peso, traumatismo importante, inmunodepresión).
- **Rehabilitación y fisioterapia**: fases (protección, movilidad, fuerza, función y vuelta a la actividad), criterios para progresar, tiempos orientativos de recuperación (con su incertidumbre) y ejemplos de ejercicios descritos en prosa (sin pretender sustituir la valoración del fisioterapeuta); **ortopedia técnica** (órtesis, plantillas, ayudas para caminar) cuando aporte; papel de **enfermería**, del **terapeuta ocupacional** y del **trabajo social** cuando proceda.
- **Qué no hacer** (p. ej. no pedir resonancia en una lumbalgia sin banderas rojas en las primeras 6 semanas; no indicar reposo absoluto en cama; no artroscopia para la artrosis de rodilla ni para roturas meniscales degenerativas sin bloqueo; no infiltrar corticoides de forma repetida sin control ni dentro de un tendón; no usar opioides como primera línea en dolor crónico musculoesquelético; no inmovilizar más de lo necesario; no masajear ni manipular una zona con sospecha de fractura o infección; no quitar un objeto clavado ni intentar reducir una fractura abierta fuera del hospital).

## Secciones

| ES | EN | Qué contiene |
|---|---|---|
| anatomia | anatomy | Cómo funciona el aparato locomotor (hueso, consolidación, cartílago, músculos y tendones, marcha, biomecánica), **anatomía por regiones** (hombro, codo, muñeca y carpo, mano, columna cervical y lumbar, pelvis y cadera, rodilla, tobillo y pie: estas fichas llevarán una lámina anatómica de calidad) y salud y prevención |
| sintomas | symptoms | Del síntoma al contexto: dolor por regiones, hormigueo, articulación hinchada, rigidez, cojera, pérdida de fuerza, deformidades (orienta, no diagnostica) |
| lesiones | injuries | Traumatología: fracturas, luxaciones y lesiones de ligamentos, tendones y meniscos por regiones |
| enfermedades | conditions | Ortopedia: enfermedades frecuentes por regiones (hombro, codo-muñeca-mano, cadera, rodilla, tobillo-pie) y del hueso (artrosis, osteoporosis, infecciones, tumores, dolor crónico) |
| columna | spine | Lumbalgia, hernia discal, ciática, estenosis, cervicalgia, mielopatía, escoliosis, cola de caballo |
| infantil | children | Ortopedia infantil |
| deporte | sport | Lesiones deportivas, prevención y vuelta al deporte |
| fisioterapia-y-ortopedia | physiotherapy-and-orthotics | **Apartado propio**: principios de la rehabilitación y técnicas de fisioterapia (con su evidencia), rehabilitación paso a paso de las lesiones y cirugías más frecuentes, y ortopedia técnica (órtesis, plantillas, prótesis, ayudas técnicas) |
| urgencias | emergencies | Urgencias traumatológicas |
| pruebas | tests | Exploración clínica y maniobras, reglas de decisión, imagen y otras pruebas |
| tratamientos | treatments | Conservadores, quirúrgicos, y antes y después de la cirugía |
| farmacos | drugs | Dolor e inflamación; hueso, trombosis e infección |
| guias | guidelines | Sociedades científicas, guías, intervenciones de poco valor y registros |
| novedades | advances | Avances recientes con sus estudios |
| historia | history | Historia de la traumatología, la ortopedia y la rehabilitación |
| personajes | people | Personas que marcaron la especialidad |
| preguntas-frecuentes | faq | Dudas habituales |

## Dónde se guarda cada ficha

- Castellano: `/home/user/traumatolopedia/src/es/<sección ES>/<nº>-<slug ES>.md`
- Inglés: `/home/user/traumatolopedia/src/en/<sección EN>/<nº>-<slug EN>.md` (mismo número que la española).

Ejemplo: `src/es/lesiones/32-rotura-del-ligamento-cruzado-anterior.md` y `src/en/injuries/32-anterior-cruciate-ligament-tear.md` (con el número y slug que dé el catálogo).

Crea las carpetas si no existen. No toques ningún otro archivo. No ejecutes el generador (`build.py`) ni uses `/mnt/project-files`.

## Cabecera (front matter)

Exactamente así, una clave por línea, sin comillas, sin líneas en blanco dentro:

```
---
title: Rotura del ligamento cruzado anterior
desc: Una o dos frases (máx. ~260 caracteres) que resumen la ficha; salen en las tarjetas, en Google y en el buscador.
img: lesion-rotura-del-ligamento-cruzad
img_alt: Texto alternativo breve de la imagen
img_pie: Pie de foto de una frase, genérico.
health: si
grupo: Rodilla y pierna
rel: pruebas/exploracion-de-la-rodilla-maniobras, tratamientos/reconstruccion-del-ligamento-cruzado-anterior, fisioterapia-y-ortopedia/rehabilitacion-tras-la-reconstruccion-del-ligamento-cruzado-anterior, lesiones/rotura-de-menisco
---
```

- `title`: el del catálogo (puedes acortarlo ligeramente). `img`: la clave del catálogo, tal cual. `img_alt` e `img_pie`: genéricos y prudentes.
- `health: si` en todas las fichas salvo personajes e historia.
- `grupo`: el del catálogo, en el idioma de la ficha.
- `rel`: 3 a 6 fichas relacionadas, siempre con la **ruta española** `sección-es/slug-es`, también en las fichas inglesas.
- No pongas `revisor`, `especialidad` ni `revision`.
- Personajes: en vez de `img_alt`/`img_pie`/`health`, usan `vida` (p. ej. `1911–1982`), `pais`, `campo`, `aporte` (una frase corta), `premio` (o `—`) e `img`. Mira el ejemplo de personaje.

## Recuadro «En resumen» (obligatorio en anatomía, síntomas, lesiones, enfermedades, columna, infantil, deporte, urgencias y novedades; recomendable en el resto)

Justo después de la cabecera, antes del primer `##`:

```
**En resumen**

- **Qué es:** …
- **Cuánto afecta:** … (cifra clave con año y fuente)
- **Síntomas o cómo se detecta:** …
- **Tratamiento y recuperación:** …
- **Cuándo consultar o ir a urgencias:** …
```

En inglés: `**In brief**` con `What it is`, `How common it is`, `Symptoms or how it is found`, `Treatment and recovery`, `When to get help`. En síntomas: Qué puede significar · Causas más frecuentes · Signos de alarma · Quién lo valora. En urgencias: Qué es · Qué hacer ya · Qué no hacer · Cuándo ir a urgencias o llamar al 112. En anatomía: Qué es · Por qué importa · Lesiones y enfermedades más frecuentes · Cómo cuidarlo. En fisioterapia y ortopedia: Qué es · Para qué sirve · Qué dice la evidencia · Quién lo hace. En pruebas: Para qué sirve · Cómo se hace · Qué significa el resultado · Limitaciones. En tratamientos y fármacos: Qué es · Para qué se usa · Beneficios y riesgos · Alternativas. En novedades: Qué es · Qué ha demostrado · Estado actual · Qué falta por saber. En historia: Qué pasó · Cuándo y dónde · Quiénes · Qué cambió.

## Enlaces internos

- En el cuerpo, rutas relativas a la **versión española**, también en las fichas inglesas (el generador las convierte):
  - misma sección: `[rotura de menisco](../rotura-de-menisco/)`
  - otra sección: `[resonancia magnética](../../pruebas/resonancia-magnetica-del-aparato-locomotor/)`
- Entre 8 y 18 enlaces internos por ficha, donde ayuden. Nunca a fichas que no estén en el catálogo (comprueba el slug exacto en CATALOGO.txt).
- Conecta siempre: **anatomía ↔ síntoma ↔ lesión/enfermedad ↔ prueba ↔ tratamiento ↔ rehabilitación (fisioterapia-y-ortopedia) ↔ fármaco ↔ guía ↔ historia/personaje ↔ pregunta frecuente**. Toda ficha de lesión o enfermedad frecuente debe enlazar a su ficha de anatomía regional y, si existe, a su ficha de rehabilitación.
- **No** enlaces a Medicapedia, Farmacos.ai ni otras pedias: el generador añade esos recuadros solo.
- Enlaces externos solo a fuentes fiables: SECOT, SERMEF, SEFIFAC, Consejo General de Fisioterapeutas, SEMCPT, GEER, SEOP, SEIOMM, semFYC, Ministerio de Sanidad, AEMPS (CIMA), EMA, FDA, AAOS (y OrthoInfo), BOA (British Orthopaedic Association) y BOAST, EFORT, ESSKA, ISAKOS, AO Foundation (AO Surgery Reference), NICE, SIGN, ACR, OARSI, EULAR, IOF, NOF/BHOF, ACP, WHO, CDC, NIAMS, Cochrane, PubMed, DOI, JOSPT, BJSM, revistas (Journal of Bone and Joint Surgery, Bone & Joint Journal, Clinical Orthopaedics and Related Research, Osteoarthritis and Cartilage, Spine, American Journal of Sports Medicine, Revista Española de Cirugía Ortopédica y Traumatología, NEJM, Lancet, JAMA, BMJ), registros de artroplastias (RNAE, NJR, AOANJRR).

## Estructura y extensión

`##` para secciones y `###` para subsecciones. Tablas en Markdown cuando ayuden (cifras, clasificaciones —Garden, Weber, Neer, Schatzker, Gustilo-Anderson, Kellgren-Lawrence, Outerbridge, Salter-Harris, Lenke—, diagnóstico diferencial, criterios de derivación, comparación de tratamientos, fases de rehabilitación con criterios de progreso, cronologías). Negritas para las ideas clave. La última sección es siempre `## Fuentes` (en inglés `## Sources`), lista numerada.

Cajas destacadas: un párrafo que empiece por `**Señales de alarma**`, `**Acude a urgencias**`, `**Importante**` (en inglés `**Warning signs**`, `**Act immediately**`, `**Important**`) se muestra como recuadro. En problemas de salud y urgencias incluye siempre cuándo consultar y cuándo ir a urgencias. **De inmediato** (urgencias o 112): traumatismo grave o accidente de tráfico, hueso que asoma por la piel, extremidad fría, pálida o sin pulso, deformidad evidente, dolor desproporcionado que aumenta bajo un yeso o al estirar los dedos, pérdida nueva de fuerza o sensibilidad, dolor de espalda con pérdida de control de la orina o las heces o adormecimiento de la zona genital, articulación muy dolorosa, roja e hinchada con fiebre, dolor de cadera e incapacidad para andar tras una caída en una persona mayor, falta de aire brusca o dolor en el pecho tras una fractura o una cirugía (posible embolia). **En horas o en uno o dos días**: incapacidad para apoyar o cargar peso, hinchazón importante tras un golpe, articulación bloqueada, dolor nocturno que no cede, fiebre con dolor de huesos en un niño, niño que deja de apoyar una pierna. En inglés, si se da un teléfono: «112 in Europe, 999 in the UK, or your local emergency number».

Extensión de la ficha española (la inglesa, equivalente y completa, no un resumen). Alex pide fichas **muy completas**:

- **Lesiones, enfermedades, columna, infantil, deporte y urgencias: 1.700-2.500 palabras.** En resumen · Qué es (anatomía y biomecánica necesarias, enlazando la ficha de anatomía regional) · Cuánto afecta (mundo, Europa y España, con año y fuente) · Causas, mecanismo y factores de riesgo · Síntomas · Diagnóstico (exploración y maniobras con su utilidad diagnóstica cuando se conozca, pruebas enlazadas, clasificación vigente) y diagnóstico diferencial (tabla) · Tratamiento conservador y quirúrgico (opciones con su eficacia según los estudios, incluidos ensayos con cirugía simulada si los hay, y sus riesgos, sin dosis) · **Rehabilitación y recuperación** (fases, tiempos orientativos, vuelta al trabajo y al deporte) · Qué se hace en atención primaria y cuándo derivar (tabla) · Prevención · Pronóstico · Señales de alarma · Mitos y realidades · Preguntas para la consulta · Fuentes. En urgencias, pon arriba «Qué hacer ya» con pasos claros.
- **Síntomas: 1.300-2.000 palabras.** En resumen · Qué es y cómo describirlo (localización, mecanismo, ritmo mecánico o inflamatorio) · Causas por frecuencia y gravedad, por edad (tabla) · Signos de alarma · Qué preguntará y explorará el profesional · Quién lo valora · Qué puedes hacer mientras · Fuentes.
- **Anatomía: 1.300-2.100 palabras**, con tablas (huesos, articulaciones, ligamentos, músculos con su acción e inervación, estructuras que se lesionan con más frecuencia, correlación clínica). Las fichas de anatomía por regiones deben ser especialmente buenas para estudiantes: anatomía de superficie, estabilizadores estáticos y dinámicos, inervación y vascularización, biomecánica y «correlación clínica» enlazada a lesiones y enfermedades.
- **Fisioterapia y ortopedia: 1.400-2.200 palabras.** En resumen · Qué es · Para qué problemas sirve (y para cuáles no) · Cómo se hace o fases (tabla de fases con objetivos, ejercicios tipo descritos en prosa y criterios para pasar de fase) · Qué dice la evidencia (revisiones Cochrane, ensayos, guías; distingue lo probado de lo que no) · Riesgos y contraindicaciones · Quién lo hace y cómo acceder en España (sistema público, derivación) · Errores frecuentes · Fuentes.
- **Pruebas: 1.100-1.800 palabras.** Para qué sirve · Cómo se hace (y, en las maniobras, cómo se realiza cada una, con su sensibilidad y especificidad orientativas si las conoces con seguridad) · Qué se siente · Resultados y su interpretación (tabla) · Limitaciones, falsos positivos y hallazgos incidentales · Riesgos (radiación) · Fuentes.
- **Tratamientos y fármacos: 1.200-2.000 palabras.** Qué es · Indicaciones · Cómo actúa o cómo se hace · Eficacia (con estudios y cifras) · Efectos adversos, complicaciones, interacciones y contraindicaciones · Antes y después (recuperación) · Errores frecuentes · Alternativas · Situación en España cuando la sepas con seguridad · Fuentes.
- **Guías: 900-1.500 palabras.** Quién la publica, edición vigente y año, recomendaciones clave (tabla), cómo usarla, diferencias entre sociedades, enlaces oficiales.
- **Novedades: 1.000-1.600 palabras.** Estudios clave (nombre, año, revista, población, resultado con cifras) · Estado actual **solo con lo que sepas con seguridad**, con mes y año · Límites · Qué falta por saber.
- **Historia: 1.200-1.900 palabras.** En resumen · Contexto · Cronología (tabla) · Protagonistas · Qué cambió para los pacientes · Sombras (cuando las haya) · Legado hoy · Fuentes (historia de la medicina contrastada).
- **Personajes: 700-1.100 palabras.** Quién fue · Su gran aportación · Otras aportaciones · Anécdotas verificadas y mitos desmontados · Controversias si las hubo · Su legado hoy · Fuentes.
- **Preguntas frecuentes: 600-1.000 palabras**, empezando por la respuesta corta.

## Rigor: fuentes vigentes y pertinentes

**Cada ficha cita fuentes vigentes y pertinentes**: la edición en vigor de las guías y documentos de consenso, y los estudios que sostienen lo que se afirma, sea cual sea su año. Si existe una actualización, cita la actualización. Usa la búsqueda web con mucha moderación (como máximo 1-2 búsquedas por ficha y solo para lo que dudes: el cupo es compartido entre muchos redactores). Si no puedes comprobar algo, no lo inventes: cítalo de forma menos detallada o quítalo.

Referencias de partida (comprueba la edición vigente si dudas):
- **España:** SECOT (y sus grupos: GEER, SEOP, SEROD, AEA, SECMA, SEMCPT), SERMEF, SEIOMM (guía de osteoporosis), SER (artrosis, osteoporosis), semFYC (lumbalgia, hombro doloroso), Ministerio de Sanidad (Estrategia en enfermedades reumáticas y musculoesqueléticas; Registro Nacional de Fracturas de Cadera RNFC; «No hacer» de Compromiso por la Calidad de las Sociedades Científicas), AEMPS (CIMA), Registro Español de Artroplastias (RNAE), INE y Encuesta Europea de Salud en España (prevalencia de dolor lumbar y cervical), Consejo General de Colegios de Fisioterapeutas.
- **Internacional:** NICE (NG59 lumbalgia y ciática 2016/2020; NG226 artrosis 2022; CG124 fractura de cadera 2011/2023; NG157 joint replacement 2020; NG37 fracturas complejas, NG38 fracturas no complejas, NG41 lesiones medulares 2016; NG89 VTE; TA de osteoporosis), AAOS (Clinical Practice Guidelines: knee OA 2021, hip OA 2023, hip fractures in older adults 2021, ACL 2022, rotator cuff 2019/2025, distal radius 2020, carpal tunnel 2024), OARSI 2019, ACR/Arthritis Foundation 2019 (OA), EULAR, ACP (low back pain 2017), Lancet Low Back Pain Series 2018, WHO guideline on chronic primary low back pain 2023, Global Burden of Disease (GBD 2021: lumbalgia, artrosis, fracturas; Lancet Rheumatology 2023), IOF, BHOF 2022, ESCEO, AACE 2020, SIGN 142 (osteoporosis), BOAST (British Orthopaedic Association Standards for Trauma), ATLS 10.ª ed., AO/OTA Fracture Classification 2018, NEXUS y Canadian C-spine rule, reglas de Ottawa, JOSPT Clinical Practice Guidelines (neck pain 2017, ankle sprain 2021, ACL, patellofemoral 2019, plantar heel pain 2023, hip OA 2017/2024, knee OA), BJSM consensus statements (IOC: RED-S 2023, conmoción —Amsterdam 2022—), ICM 2018 (infección de prótesis; criterios MSIS/ICM y EBJIS 2021), ACCP/ASH (tromboprofilaxis 2012/2019).
- **Estudios clave:** Moseley 2002 y FIDELITY/Sihvonen 2013 (artroscopia y meniscectomía simuladas), CSAW 2018 (descompresión subacromial), FIMPACT, ESCAPE y METEOR (menisco), KANON y su seguimiento (LCA), UK FROST 2020 (hombro congelado), DRAFFT y DRAFFT2 (muñeca), ProFHER (húmero proximal), WHITE y HEALTH (fractura de cadera, artroplastia), FAITH, UK FASHIoN, SPORT y Maine Lumbar Spine Study (hernia y estenosis), Peul 2007 (ciática), Swedish Spinal Stenosis Study 2016, INVEST y VERTOS (vertebroplastia), GLA:D (educación y ejercicio en artrosis), Skou 2015 (NEJM, prótesis de rodilla frente a ejercicio), Frobell 2010 (LCA), Willits 2010 y UKSTAR 2020 (Aquiles), ankle sprain CAST 2009, Achilles SWAP, ACTIVE, STOP-IT, REACH 2025 si lo confirmas; ensayos de PRP y de ondas de choque con su evidencia real; FREEDOM, HORIZON, FRAME, ARCH (osteoporosis); CRASH-2 y ácido tranexámico en artroplastia; PEP, EPCAT II (aspirina frente a rivaroxabán tras prótesis), CRISTAL 2022.
- **Libros:** Campbell's Operative Orthopaedics (14.ª ed.), Rockwood and Green's Fractures in Adults (10.ª ed.), Apley and Solomon's System of Orthopaedics and Trauma (10.ª ed.), Miller's Review of Orthopaedics (9.ª ed.), Brukner & Khan's Clinical Sports Medicine (5.ª ed.), Hoppenfeld *Physical Examination of the Spine and Extremities*, Kapandji *Fisiología articular*, Gray's Anatomy (42.ª ed.), Netter *Atlas de anatomía humana*, Manual SECOT de Cirugía Ortopédica y Traumatología (2.ª ed.), Kisner *Ejercicio terapéutico*.
- Cifras con su fuente y año en el propio texto. No inventes cifras, estudios, DOI ni URL. Si no estás seguro del DOI, cita sin DOI.
- Distingue lo establecido, lo que está en investigación y la desinformación («el reposo cura la espalda», «la resonancia siempre dice qué duele», «crujir los nudillos produce artrosis», «correr destroza las rodillas», «el colágeno regenera el cartílago», «las células madre curan la artrosis», «la postura perfecta existe», «una vértebra "fuera de sitio" se recoloca», «las plantillas corrigen el pie plano flexible del niño», «el tiempo húmedo daña los huesos»).
- Nunca des consejo médico individual ni dosis personalizadas. Emergencias: **112** en España (en inglés: «112 in Europe, 999 in the UK, or your local emergency number»).
- Lenguaje respetuoso («persona con artrosis», «persona con una amputación», «persona usuaria de silla de ruedas»; evita «sufrir», «víctima», «minusválido», «inválido»); sin promesas imposibles.
- Inglés británico (orthopaedic, paediatric, oedema, tumour, haemarthrosis, anaesthesia, GP, A&E, NHS, physiotherapist), mismo contenido y profundidad que la española, adaptando lo que sea solo de España (menciona la cifra española y añade, si la sabes, la del Reino Unido, con NHS/NICE/BOA/NJR).

## Imágenes

No hace falta buscar imágenes. Deja `img_alt` e `img_pie` genéricos.

## Al terminar

Ejecuta `python3 /home/user/traumatolopedia/tools/check.py <tus archivos .md>`: comprueba la pareja ES/EN, la cabecera, que los enlaces `../` apuntan a slugs del catálogo, el recuadro «En resumen» y que la ficha termina con `## Fuentes` / `## Sources`, y cuenta las palabras. Corrige lo que señale.
