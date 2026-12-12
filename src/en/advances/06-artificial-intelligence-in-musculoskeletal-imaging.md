---
title: Artificial intelligence in musculoskeletal imaging
desc: AI software that flags fractures on X-rays, grades osteoarthritis, measures bone age or speeds up MRI. How accurate it is according to the studies, what NICE has recommended, how it is regulated in Europe and the UK, and the risks worth knowing.
img: noveda-inteligencia-artificial-en-
img_alt: Wrist X-ray with an area highlighted by a computer program
img_pie: AI software highlights suspicious areas, but the final decision rests with the clinician.
health: si
grupo: Recent advances
rel: pruebas/radiografia-simple-en-traumatologia, pruebas/resonancia-magnetica-del-aparato-locomotor, lesiones/fractura-de-escafoides, pruebas/densitometria-osea-y-frax, pruebas/hallazgos-de-imagen-que-no-explican-el-dolor, novedades/unidades-de-coordinacion-de-fracturas
---
**In brief**

- **What it is:** Software based on deep learning (neural networks trained on hundreds of thousands of images) that analyses X-rays, CT or MRI and **flags findings** (a fracture, a collapsed vertebra), **takes measurements** (Cobb angle, bone age, bone density) or **improves the image itself** (faster MRI).
- **What it has shown:** For fracture detection on X-rays, meta-analyses report sensitivity and specificity of around **90%**, similar to clinicians (Kuo and colleagues, *Radiology*, 2022), and reader studies show that **with AI support, clinicians miss fewer fractures**.
- **Current status (December 2026):** In **January 2025** NICE published an early value assessment (HTE20) allowing four fracture detection tools to be used in NHS urgent care **while more evidence is collected**. In the European Union they are CE-marked medical devices, and the EU AI Act (2024) classes them as **high risk**. In Spain their use still varies widely between hospitals.
- **What we still need to know:** Whether they improve patient outcomes (not just accuracy), how they perform outside the centres where they were trained, their cost-effectiveness, and how to stop clinicians over-trusting the machine.

## What it is and why it matters in orthopaedics

Trauma and orthopaedics depend heavily on imaging: the [plain X-ray](../../pruebas/radiografia-simple-en-traumatologia/) is the most requested test in A&E, and [MRI](../../pruebas/resonancia-magnetica-del-aparato-locomotor/) and [CT](../../pruebas/tomografia-computarizada-en-traumatologia/) have long waiting lists. Moreover, many emergency X-rays are interpreted in the small hours by a non-radiologist who is tired and pressed for time. Some fractures are notorious for being missed: the [scaphoid](../../lesiones/fractura-de-escafoides/), undisplaced femoral neck fractures in an [older person who has fallen](../../lesiones/fractura-de-cadera-en-la-persona-mayor/), elbow fractures in children, or vertebral fractures that appear incidentally on a chest X-ray.

Current AI is built on **convolutional neural networks** and, increasingly, on transformer-type and foundation models. They learn patterns from images labelled by experts. They do not "understand" anatomy or the clinical history: they estimate the probability that an area of the image resembles what they saw during training.

## Main uses and key studies

| Use | What it does | Maturity |
|---|---|---|
| **Fracture detection on X-rays** | Draws a box around suspicious areas in urgent care | CE-marked and FDA-cleared products; NICE assessment (2025) |
| **"Opportunistic" vertebral fractures** | Looks for vertebral compression on CT or X-rays done for other reasons | Commercially available; fits with [fracture liaison services](../unidades-de-coordinacion-de-fracturas/) |
| **Bone density on CT** | Estimates mineral density from abdominal or chest CT | Being validated; does not replace [DXA](../../pruebas/densitometria-osea-y-frax/) |
| **Osteoarthritis grading** | Assigns the Kellgren-Lawrence grade on [knee](../../enfermedades/artrosis-de-rodilla/) X-rays | Good agreement with experts; limited clinical usefulness |
| **Bone age** | Reads the child's hand X-ray (Greulich-Pyle) | Among the most mature applications; in use for years |
| **Measurements** | Cobb angle in [scoliosis](../../columna/escoliosis-del-adolescente/), limb alignment, hip angles | Save time and reduce inter-observer variability |
| **Infant hip ultrasound** | Helps measure the alpha angle in [hip dysplasia](../../infantil/displasia-del-desarrollo-de-la-cadera/) | Research stage |
| **Accelerated MRI** | Deep-learning reconstruction that allows less data to be acquired | Available on modern scanners; knee MRI in a few minutes |
| **Surgical planning** | Joint replacement templating, identification of existing implants, 3D models | Linked to [robotic surgery](../cirugia-robotica-en-protesis/) and 3D printing |

### Fractures: what the studies show

- **Meta-analysis by Kuo and colleagues** (*Radiology*, 2022): pooled studies of AI fracture detection on X-rays and CT. Pooled sensitivity and specificity of the algorithms were around **91-92%**, with no clear difference from clinicians. The authors warned that many studies were at **high risk of bias** and few had been validated in external centres.
- **Guermazi and colleagues** (*Radiology*, 2022): a retrospective multicentre study in which 24 readers (radiologists, emergency physicians, orthopaedic surgeons and others) interpreted X-rays with and without an algorithm. With AI, **sensitivity rose by about 10 percentage points**, specificity did not worsen and reading time fell slightly. Less experienced readers benefited most.
- **Duron and colleagues** (*Radiology*, 2021): similar results among French emergency physicians and radiologists, with fewer false negatives.
- **NICE assessment (HTE20, January 2025)**: concluded that AI may help detect fractures in urgent care without substantially increasing misdiagnoses and recommended four products **conditionally**, while evidence is generated on patient outcomes, resource use and costs, ideally through randomised trials. A fifth product was limited to research use.

In children, accuracy is somewhat lower: growth plates, ossification centres and [fractures typical of childhood](../../infantil/fracturas-en-los-ninos-y-lesiones-del-cartilago-de-crecimiento/) (buckle, greenstick) are more easily confused, and some products are only licensed above a certain age. There is research on helping to recognise injury patterns that should raise suspicion of [abuse](../../infantil/maltrato-infantil-fracturas-que-hacen-sospechar/), but that assessment remains clinical and multidisciplinary.

### Faster MRI

Deep-learning reconstruction allows diagnostic-quality images to be obtained from less data. In an interchangeability study (Recht and colleagues, *American Journal of Roentgenology*, 2020), AI-accelerated knee MRI was diagnostically equivalent to conventional imaging for meniscal, ligament and cartilage lesions. Fewer minutes in the scanner mean more scans per day, fewer motion artefacts and better tolerance for people with claustrophobia or pain.

### Opportunistic osteoporosis detection

Millions of chest and abdominal CT scans are done every year for other reasons. Algorithms can detect **undiagnosed vertebral fractures** on them and estimate bone density. This is an opportunity to identify people with [fragility fractures](../../lesiones/fracturas-por-fragilidad/) or [osteoporotic vertebral fractures](../../columna/fracturas-vertebrales-osteoporoticas/) that nobody had noticed, provided there is a pathway to act afterwards (DXA, risk assessment, treatment).

## Regulation and current status (December 2026)

- **European Union**: these tools are **medical devices** under Regulation (EU) 2017/745 and need a CE mark. **Regulation (EU) 2024/1689 on artificial intelligence**, in force since August 2024, classes medical AI as **high risk**, with obligations on data quality, transparency, human oversight and post-market surveillance that apply in stages (those for medical devices, in principle, from August 2027, unless the timetable is changed).
- **United Kingdom**: medical device software is regulated by the MHRA (UKCA or recognised CE marking); NICE's early value assessment (HTE20, 2025) covers fracture detection in urgent care, with an evidence generation plan.
- **United States**: the FDA keeps a public list of authorised AI-enabled devices; it now exceeds a thousand and most are in radiology.
- **Spain**: several regional health services and hospitals have introduced fracture detection, chest X-ray reading or opportunistic screening software, mostly as pilot projects. We are not aware of a published national assessment equivalent to NICE's.

**Important**: AI in imaging is a **support tool**. The report and the decision remain the clinician's responsibility, combining the image with the history and examination. An AI flag is not a diagnosis, and the absence of a flag does not rule out a fracture if the clinical picture suggests one (for example, anatomical snuffbox tenderness after a fall on the outstretched hand).

## Risks and limitations

| Risk | What it means | How it is mitigated |
|---|---|---|
| **Automation bias** | The clinician accepts what the machine says, even when it is wrong | Training, reading the image first before looking at the AI, audits |
| **Performance outside its setting** | Accuracy drops with other scanners, populations or protocols | External and local validation before deployment |
| **Overdiagnosis** | Detects findings of no clinical importance (see [imaging findings that do not explain pain](../../pruebas/hallazgos-de-imagen-que-no-explican-el-dolor/)) | Integrate with the clinical picture; treat people, not images |
| **False negatives** | Fractures that are occult to AI too | Keep clinical rules and repeat X-rays when appropriate |
| **Black box** | It is not always clear why an area is flagged | Heat maps; transparency required by the EU AI Act |
| **Privacy** | Use of images to train or improve models | Data protection, anonymisation and clear legal bases |
| **More testing** | Easier reading may encourage more imaging | Keep the [Ottawa rules](../../pruebas/reglas-de-ottawa-y-decision-de-pedir-radiografias/) and reasoned requesting criteria |

From a primary care perspective, it is worth remembering that AI does not change **when** to request an X-ray: an ankle sprain that does not meet the Ottawa rules still needs no imaging, and low back pain without red flags still needs no MRI.

## What we still need to know

- **Randomised trials** measuring outcomes that matter to patients: fewer missed fractures with poor outcomes, fewer repeat attendances, waiting times, complications.
- **Cost-effectiveness** in public systems such as the Spanish health service and the NHS.
- Performance in **children, older people with osteoporosis and bones with implants**.
- How it will affect training of residents and emergency doctors.
- The role of language models that draft reports and of foundation models combining image and text.

See also [sensors, apps and digital rehabilitation](../sensores-aplicaciones-y-rehabilitacion-digital/).

## Sources

1. Kuo RYL, Harrison C, Curran TA, et al. Artificial intelligence in fracture detection: a systematic review and meta-analysis. *Radiology*. 2022;304:50-62.
2. Guermazi A, Tannoury C, Kompel AJ, et al. Improving radiographic fracture recognition performance and efficiency using artificial intelligence. *Radiology*. 2022;302:627-636.
3. Duron L, Ducarouge A, Gillibert A, et al. Assessment of an AI aid in detection of adult appendicular skeletal fractures by emergency physicians and radiologists: a multicenter cross-sectional diagnostic study. *Radiology*. 2021;300:120-129.
4. National Institute for Health and Care Excellence (NICE). *Artificial intelligence technologies to help detect fractures on X-rays in urgent care: early value assessment* (HTE20). January 2025. [nice.org.uk](https://www.nice.org.uk/guidance/hte20)
5. Recht MP, Zbontar J, Sodickson DK, et al. Using deep learning to accelerate knee MRI at 3 T: results of an interchangeability study. *AJR Am J Roentgenol*. 2020;215:1421-1429.
6. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*, 12 July 2024.
7. Regulation (EU) 2017/745 on medical devices. *Official Journal of the European Union*, 5 May 2017.
8. US Food and Drug Administration. *Artificial Intelligence-Enabled Medical Devices* (public list). [fda.gov](https://www.fda.gov)
9. Larson DB, Chen MC, Lungren MP, et al. Performance of a deep-learning neural network model in assessing skeletal maturity on pediatric hand radiographs. *Radiology*. 2018;287:313-322.
10. Tiulpin A, Thevenot J, Rahtu E, et al. Automatic knee osteoarthritis diagnosis from plain radiographs: a deep learning-based approach. *Sci Rep*. 2018;8:1727.
11. Pickhardt PJ, Graffy PM, Zea R, et al. Automated abdominal CT imaging biomarkers for opportunistic prediction of future major osteoporotic fractures in asymptomatic adults. *Radiology*. 2020;297:64-72.
