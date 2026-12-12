# Láminas anatómicas de traumatología

Láminas de anatomía regional para las fichas `anatomia/*`, en versión ES y EN, guardadas en `assets/img/`. Los metadatos que lee la web están en `laminas.json`: ficha, archivos, alt, título, crédito, licencia, URL de origen, w, h y peso. Los créditos solos están en `creditos.json`.

## Archivos

| Región (ficha) | Archivo ES / EN | Px | Peso | Origen | Licencia |
|---|---|---|---|---|---|
| rodilla | lamina-rodilla-es/en.jpg | 2000×1429 | 215/211 KB | OpenStax A&P fig. 9.17 (917 Knee Joint.jpg) | CC BY 3.0 |
| rodilla (2.ª vista) | lamina-rodilla2-es/en.svg | 1600×1389 | 27 KB | Knee diagram.svg (Mysid, según Gray) | Dominio público |
| hombro | lamina-hombro-es/en.jpg | 1900×1278 | 244/236 KB | OpenStax fig. 9.14 | CC BY 3.0 |
| hombro (2.ª vista) | lamina-hombro2-es/en.svg | 1700×1544 | 67 KB | Shoulder joint.svg (NIAMS/NIH) | Dominio público |
| columna lumbar | lamina-lumbar-es/en.svg | 2000×696 | 227 KB | 716 Intervertebral Disk.svg (Jmarchn, según OpenStax) + añadidos propios | CC BY-SA 3.0 |
| columna cervical | lamina-cervical-es/en.svg | 1700×1429 | 26 KB | ACDF oblique annotated spanish.svg (debivort, Anuskafm) | CC BY-SA 3.0 |
| codo | lamina-codo-es/en.jpg | 2000×1496 | 205/203 KB | OpenStax fig. 9.15 | CC BY 3.0 |
| pelvis y cadera | lamina-cadera-es/en.jpg | 1202×2000 | 180/177 KB | OpenStax fig. 9.16 | CC BY 3.0 (**ver dudas**) |
| tobillo y pie | lamina-tobillo-es/en.jpg | 1960×2000 | 238/227 KB | OpenStax fig. 9.19 | CC BY 3.0 |
| muñeca y carpo | lamina-carpo-es/en.jpg | 2000×1532 | 277/279 KB | OpenStax fig. 8.6 | CC BY 3.0 |
| muñeca (2.ª vista) | lamina-carpo2-es/en.svg | 2000×1222 | 584 KB | Carpal-Tunnel.svg (DoPhotoShop, según Gray fig. 422) | CC BY-SA 3.0 |

Notas:
- Mano: no lleva lámina propia. `lamina-carpo` muestra el esqueleto completo de la mano y sirve para la ficha `anatomia/anatomia-de-la-mano`.
- Las licencias se comprobaron con la API de Commons (extmetadata LicenseShortName y wikitexto).
- Las láminas de hematología que ya había en `assets/img` (`lamina-*.svg`) no se han tocado.

## Cómo se hicieron

- **Láminas raster (OpenStax), con `rotular.py`:**
  - Se parte de la miniatura de Commons (960, 1280 o 1920 px) o del original.
  - Se borran los rótulos ingleses originales rellenando cada caja con el color mediano del fondo, y se conservan las líneas guía originales.
  - Se rotula de nuevo en Inter, en castellano (Terminologia Anatomica en su forma española habitual) o en inglés británico.
  - Se salva en JPEG progresivo con calidad 84 y lado mayor de unos 2000 px.
  - De paso se corrigen erratas del original ("branchialis", "long heed", "tronchanter", "Trapeziod").
- **Láminas SVG, con `svg_rotular.py`:**
  - Se eliminan todo el `<text>` original (y el texto convertido a trazados), los metadatos y los atributos de Inkscape y sodipodi.
  - Se añaden rótulos y guías propios.
  - Se redondean los decimales y se pone un comentario de crédito y licencia al principio.
  - No llevan scripts.
- **Configuración:** cada lámina tiene su archivo `cfg_<region>.py` con las cajas que se borran y la posición de cada rótulo.
- **Regenerar:** `python3 generar_laminas_trauma.py <carpeta_fuentes>`. La carpeta debe contener las fuentes de Commons con su nombre original (miniaturas: 1920px-917_Knee_Joint.jpg, 1280px-914_Shoulder_Joint.jpg, 1920px-915_Elbow_Joint.jpg, 960px-916_Hip_Joint.jpg, 1280px-919_Ankle_Feet_Joints.jpg, 806_Hand_and_Wrist.jpg, y los SVG: ACDF oblique annotated spanish.svg, 716 Intervertebral Disk.svg, Carpal-Tunnel.svg, Shoulder joint.svg, Knee diagram.svg). Los nombres exactos que se esperan están en cada cfg.

## Dudas y limitaciones

1. **Licencia de la cadera (916 Hip Joint.jpg):** en Commons la ficha lleva la plantilla «CC-BY-NC-SA.» y la API no devuelve licencia. Seguramente es un error de quien la subió, porque el libro de OpenStax y el resto de figuras de la serie son CC BY 3.0. No se pudo confirmar en openstax.org porque el proxy lo bloquea. En el JSON va marcada con `licencia_verificada: false`. Antes de publicar hay que confirmarla o sustituirla; la alternativa libre más clara es «Hip anatomy.svg» de InjuryMap (CC BY-SA 4.0), que es más esquemática.
2. **Codo:** no aparecen el nervio cubital ni la cabeza del radio rotulada. Tampoco está rotulado el epicóndilo medial, porque la vista medial del original no lo muestra con claridad.
3. **Tobillo:** no aparecen el tendón de Aquiles ni la fascia plantar, y el astrágalo no lleva rótulo propio. Sí están rotulados el ligamento peroneoastragalino anterior, el peroneocalcáneo, el deltoideo y la sindesmosis.
4. **Rodilla:** en la lámina principal los cruzados aparecen en el corte sagital y como inserciones en la meseta. La vista 2 los muestra in situ junto con los colaterales.
5. **Lumbar:** el saco dural, la cola de caballo, las raíces en el receso lateral y el ligamento amarillo son un dibujo esquemático propio añadido sobre el original.
6. **Cervical:** la estructura azul del original se rotula como médula y nervios espinales. No muestra ligamentos.
7. **Hombro:** la lámina principal solo rotula el supraespinoso del manguito. La vista 2 (NIAMS) muestra el manguito, salvo el infraespinoso, que queda por detrás.
8. **Terminología:** se usan en castellano los nombres clínicos aceptados que siguen la TA, por ejemplo «tendón rotuliano» en lugar de «ligamento rotuliano». En inglés se usa grafía británica: «fibular».
