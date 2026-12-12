---
title: Inteligencia artificial en la imagen musculoesquelética
desc: Programas de inteligencia artificial que señalan fracturas en las radiografías, gradúan la artrosis, miden la edad ósea o aceleran la resonancia. Qué precisión tienen según los estudios, qué ha recomendado NICE, cómo se regulan en Europa y qué riesgos conviene conocer.
img: noveda-inteligencia-artificial-en-
img_alt: Radiografía de muñeca con una zona resaltada por un programa informático
img_pie: Los programas de inteligencia artificial marcan zonas sospechosas, pero la decisión final la toma el profesional.
health: si
grupo: Avances recientes
rel: pruebas/radiografia-simple-en-traumatologia, pruebas/resonancia-magnetica-del-aparato-locomotor, lesiones/fractura-de-escafoides, pruebas/densitometria-osea-y-frax, pruebas/hallazgos-de-imagen-que-no-explican-el-dolor, novedades/unidades-de-coordinacion-de-fracturas
---
**En resumen**

- **Qué es:** Programas basados en aprendizaje profundo (redes neuronales entrenadas con cientos de miles de imágenes) que analizan radiografías, TC o resonancias y **señalan hallazgos** (una fractura, una vértebra aplastada), **miden** (ángulo de Cobb, edad ósea, densidad del hueso) o **mejoran la propia imagen** (resonancias más rápidas).
- **Qué ha demostrado:** En la detección de fracturas en radiografías, los metaanálisis describen una sensibilidad y especificidad en torno al **90 %**, parecidas a las de los clínicos (Kuo y colaboradores, *Radiology*, 2022), y los estudios de lectura muestran que **con ayuda de la IA los médicos pasan por alto menos fracturas**.
- **Estado actual (diciembre de 2026):** NICE publicó en **enero de 2025** una evaluación temprana (HTE20) que permite usar en el NHS cuatro programas de detección de fracturas en urgencias **mientras se recogen más datos**. En la Unión Europea son productos sanitarios con marcado CE, y el Reglamento europeo de IA (2024) los considera de **alto riesgo**. En España su uso es aún desigual entre hospitales.
- **Qué falta por saber:** Si mejoran los resultados de los pacientes (no solo la precisión), cómo funcionan fuera de los centros donde se entrenaron, su coste-efectividad y cómo evitar que el profesional se fíe en exceso de la máquina.

## Qué es y por qué interesa en traumatología

La traumatología depende muchísimo de la imagen: la [radiografía simple](../../pruebas/radiografia-simple-en-traumatologia/) es la prueba más pedida en urgencias, y la [resonancia](../../pruebas/resonancia-magnetica-del-aparato-locomotor/) y la [tomografía computarizada](../../pruebas/tomografia-computarizada-en-traumatologia/) tienen largas listas de espera. Además, muchas radiografías de urgencias las interpreta de madrugada un médico no radiólogo, cansado y con prisa. Algunas fracturas son famosas por pasar inadvertidas: la del [escafoides](../../lesiones/fractura-de-escafoides/), las fracturas no desplazadas del cuello femoral en la [persona mayor que se ha caído](../../lesiones/fractura-de-cadera-en-la-persona-mayor/), las del codo en niños o las vertebrales que aparecen de forma casual en una radiografía de tórax.

La IA actual se basa en **redes neuronales convolucionales** y, cada vez más, en modelos de tipo *transformer* y modelos fundacionales. Aprenden patrones a partir de imágenes etiquetadas por expertos. No «entienden» la anatomía ni la historia clínica: estiman la probabilidad de que una zona de la imagen se parezca a lo que han visto en el entrenamiento.

## Principales usos y estudios clave

| Uso | Qué hace | Grado de madurez |
|---|---|---|
| **Detección de fracturas en radiografías** | Marca con un recuadro las zonas sospechosas en urgencias | Productos con marcado CE y aprobación FDA; evaluación de NICE (2025) |
| **Fracturas vertebrales «oportunistas»** | Busca aplastamientos vertebrales en TC o radiografías hechas por otro motivo | Productos comercializados; encaja con las [unidades de coordinación de fracturas](../unidades-de-coordinacion-de-fracturas/) |
| **Densidad ósea en TC** | Estima la densidad mineral a partir de TC abdominales o torácicas | En validación; no sustituye a la [densitometría](../../pruebas/densitometria-osea-y-frax/) |
| **Gradación de la artrosis** | Asigna el grado de Kellgren-Lawrence en radiografías de [rodilla](../../enfermedades/artrosis-de-rodilla/) | Buena concordancia con expertos; utilidad clínica limitada |
| **Edad ósea** | Lee la radiografía de mano del niño (Greulich-Pyle) | De las aplicaciones más maduras; en uso desde hace años |
| **Mediciones** | Ángulo de Cobb en la [escoliosis](../../columna/escoliosis-del-adolescente/), alineación de miembros, ángulos de la cadera | Ahorran tiempo y reducen variabilidad entre observadores |
| **Ecografía de cadera infantil** | Ayuda a medir el ángulo alfa en la [displasia de cadera](../../infantil/displasia-del-desarrollo-de-la-cadera/) | En investigación |
| **Resonancia acelerada** | Reconstrucción con aprendizaje profundo que permite adquirir menos datos | Disponible en equipos modernos; resonancia de rodilla en pocos minutos |
| **Planificación quirúrgica** | Plantillas de prótesis, identificación de implantes previos, modelos 3D | Unida a la [cirugía robótica](../cirugia-robotica-en-protesis/) y a la impresión 3D |

### Fracturas: lo que dicen los estudios

- **Metaanálisis de Kuo y colaboradores** (*Radiology*, 2022): reunió estudios de detección de fracturas con IA en radiografías y TC. La sensibilidad y la especificidad combinadas de los algoritmos rondaban el **91-92 %**, sin diferencias claras con los clínicos. Los autores advirtieron de que muchos estudios tenían **alto riesgo de sesgo** y pocos se habían validado en centros externos.
- **Guermazi y colaboradores** (*Radiology*, 2022): estudio multicéntrico retrospectivo en el que 24 lectores (radiólogos, médicos de urgencias, traumatólogos y otros) interpretaron radiografías con y sin ayuda de un algoritmo. Con IA, la **sensibilidad aumentó unos 10 puntos porcentuales**, la especificidad no empeoró y el tiempo de lectura se redujo ligeramente. Quienes más se beneficiaron fueron los lectores menos expertos.
- **Duron y colaboradores** (*Radiology*, 2021): resultados parecidos en médicos de urgencias y radiólogos franceses, con menos falsos negativos.
- **Evaluación de NICE (HTE20, enero de 2025)**: concluyó que la IA puede ayudar a detectar fracturas en urgencias sin aumentar de forma importante los diagnósticos erróneos y recomendó cuatro programas **de forma condicional**, mientras se generan pruebas sobre resultados en pacientes, uso de recursos y costes, idealmente con ensayos aleatorizados. Un quinto programa quedó limitado a investigación.

En niños, la precisión es algo menor: los cartílagos de crecimiento, los núcleos de osificación y las [fracturas propias de la infancia](../../infantil/fracturas-en-los-ninos-y-lesiones-del-cartilago-de-crecimiento/) (en rodete, en tallo verde) se confunden con más facilidad, y algunos productos solo están autorizados a partir de cierta edad. Hay líneas de investigación para ayudar a reconocer patrones de lesión que deben hacer sospechar [maltrato](../../infantil/maltrato-infantil-fracturas-que-hacen-sospechar/), pero esa valoración sigue siendo clínica y multidisciplinar.

### Resonancia más rápida

Las técnicas de reconstrucción con aprendizaje profundo permiten obtener imágenes de calidad diagnóstica con menos datos. En un estudio de intercambiabilidad (Recht y colaboradores, *American Journal of Roentgenology*, 2020) las resonancias de rodilla aceleradas con IA fueron diagnósticamente equivalentes a las convencionales para lesiones de menisco, ligamentos y cartílago. Menos minutos dentro del equipo significan más estudios al día, menos artefactos por movimiento y mejor tolerancia en personas con claustrofobia o dolor.

### Osteoporosis oportunista

Cada año se hacen millones de TC de tórax y abdomen por otros motivos. Los algoritmos pueden detectar en ellas **fracturas vertebrales no diagnosticadas** y estimar la densidad del hueso. Es una oportunidad para captar a personas con [fracturas por fragilidad](../../lesiones/fracturas-por-fragilidad/) o [fracturas vertebrales osteoporóticas](../../columna/fracturas-vertebrales-osteoporoticas/) que nadie había visto, siempre que exista un circuito para actuar después (densitometría, valoración del riesgo, tratamiento).

## Regulación y estado actual (diciembre de 2026)

- **Unión Europea**: estos programas son **productos sanitarios** sujetos al Reglamento (UE) 2017/745 y necesitan marcado CE. El **Reglamento (UE) 2024/1689 de inteligencia artificial**, en vigor desde agosto de 2024, clasifica la IA de uso médico como de **alto riesgo**, con obligaciones de calidad de datos, transparencia, supervisión humana y vigilancia poscomercialización que se aplican de forma escalonada (las de los productos sanitarios, en principio, a partir de agosto de 2027, salvo que se modifique el calendario).
- **Estados Unidos**: la FDA mantiene una lista pública de dispositivos con IA autorizados; supera ya el millar y la mayoría son de radiología.
- **Reino Unido**: evaluación temprana de NICE (HTE20, 2025) para detección de fracturas en urgencias, con plan de generación de evidencia.
- **España**: varios servicios de salud y hospitales han incorporado programas de detección de fracturas, de lectura de radiografías de tórax o de cribado oportunista, sobre todo en proyectos piloto. No hay una evaluación nacional publicada equivalente a la de NICE que conozcamos con seguridad.

**Importante**: la IA en imagen es una **herramienta de apoyo**. El informe y la decisión siguen siendo responsabilidad del profesional, que integra la imagen con la historia clínica y la exploración. Una marca de la IA no es un diagnóstico, y la ausencia de marca no descarta una fractura si la clínica la sugiere (por ejemplo, dolor en la tabaquera anatómica tras una caída sobre la mano).

## Riesgos y límites

| Riesgo | En qué consiste | Cómo se mitiga |
|---|---|---|
| **Sesgo de automatización** | El profesional acepta lo que dice la máquina, incluso cuando se equivoca | Formación, lectura propia antes de mirar la IA, auditorías |
| **Rendimiento fuera de su entorno** | Pierde precisión con otros equipos, poblaciones o protocolos | Validación externa y local antes de implantarla |
| **Sobrediagnóstico** | Detecta hallazgos sin importancia clínica (ver [hallazgos de imagen que no explican el dolor](../../pruebas/hallazgos-de-imagen-que-no-explican-el-dolor/)) | Integrar con la clínica; no tratar imágenes, sino personas |
| **Falsos negativos** | Fracturas ocultas también para la IA | Mantener reglas clínicas y radiografías de control cuando proceda |
| **Caja negra** | No siempre se sabe por qué marca una zona | Mapas de calor, transparencia exigida por el Reglamento europeo |
| **Privacidad** | Uso de imágenes para entrenar o mejorar modelos | Protección de datos, anonimización y bases legales claras |
| **Más pruebas** | Que la facilidad de lectura anime a pedir más imagen | Mantener las [reglas de Ottawa](../../pruebas/reglas-de-ottawa-y-decision-de-pedir-radiografias/) y criterios de petición razonada |

Desde atención primaria interesa recordar que la IA no cambia **cuándo** pedir una radiografía: un esguince de tobillo que no cumple las reglas de Ottawa sigue sin necesitar imagen, y una lumbalgia sin banderas rojas sigue sin necesitar resonancia.

## Qué falta por saber

- **Ensayos aleatorizados** que midan resultados que importan a los pacientes: menos fracturas no diagnosticadas que acaban mal, menos visitas repetidas, tiempos de espera, complicaciones.
- **Coste-efectividad** en sistemas públicos como el español.
- Rendimiento en **niños, personas mayores con osteoporosis y huesos con implantes**.
- Cómo afectará al aprendizaje de residentes y médicos de urgencias.
- El papel de los modelos de lenguaje que redactan borradores de informe y de los modelos fundacionales que combinan imagen y texto.

Ver también [sensores, aplicaciones y rehabilitación digital](../sensores-aplicaciones-y-rehabilitacion-digital/).

## Fuentes

1. Kuo RYL, Harrison C, Curran TA, et al. Artificial intelligence in fracture detection: a systematic review and meta-analysis. *Radiology*. 2022;304:50-62.
2. Guermazi A, Tannoury C, Kompel AJ, et al. Improving radiographic fracture recognition performance and efficiency using artificial intelligence. *Radiology*. 2022;302:627-636.
3. Duron L, Ducarouge A, Gillibert A, et al. Assessment of an AI aid in detection of adult appendicular skeletal fractures by emergency physicians and radiologists: a multicenter cross-sectional diagnostic study. *Radiology*. 2021;300:120-129.
4. National Institute for Health and Care Excellence (NICE). *Artificial intelligence technologies to help detect fractures on X-rays in urgent care: early value assessment* (HTE20). Enero de 2025. [nice.org.uk](https://www.nice.org.uk/guidance/hte20)
5. Recht MP, Zbontar J, Sodickson DK, et al. Using deep learning to accelerate knee MRI at 3 T: results of an interchangeability study. *AJR Am J Roentgenol*. 2020;215:1421-1429.
6. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, por el que se establecen normas armonizadas en materia de inteligencia artificial. *Diario Oficial de la Unión Europea*, 12 de julio de 2024.
7. Reglamento (UE) 2017/745 sobre los productos sanitarios. *Diario Oficial de la Unión Europea*, 5 de mayo de 2017.
8. US Food and Drug Administration. *Artificial Intelligence-Enabled Medical Devices* (lista pública). [fda.gov](https://www.fda.gov)
9. Larson DB, Chen MC, Lungren MP, et al. Performance of a deep-learning neural network model in assessing skeletal maturity on pediatric hand radiographs. *Radiology*. 2018;287:313-322.
10. Tiulpin A, Thevenot J, Rahtu E, et al. Automatic knee osteoarthritis diagnosis from plain radiographs: a deep learning-based approach. *Sci Rep*. 2018;8:1727.
11. Pickhardt PJ, Graffy PM, Zea R, et al. Automated abdominal CT imaging biomarkers for opportunistic prediction of future major osteoporotic fractures in asymptomatic adults. *Radiology*. 2020;297:64-72.
