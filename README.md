# Traumatolopedia

Código fuente de [traumatolopedia.com](https://traumatolopedia.com), enciclopedia bilingüe (castellano e inglés) de traumatología y cirugía ortopédica, con fisioterapia, rehabilitación y ortopedia técnica, de la red Medpedia.

- Rama `main`: la web generada (`dist/`), que Hostinger despliega en `public_html`.
- Rama `claude/project-thread-t33kt6`: el código fuente (generador `build.py` y `build_extra.py`, fichas en `src/`, estilos en `assets/`, herramientas en `tools/`).
- Generar: `pip install markdown pillow` (Python 3.12 o posterior) y `python3 build.py` (escribe `dist/`). Comprobar fichas: `python3 tools/check.py`. Enlaces: `python3 tools/checklinks.py dist`. Publicar: `bash tools/publicar-trauma.sh "mensaje"`.
- Guía de redacción: `GUIA.md`. Catálogo de fichas: `CATALOGO.txt` (se genera con `tools/catalogo_trauma.py`).
- Láminas anatómicas: `assets/img/lamina-<región>-es|en.<ext>` descritas en `tools/ilustraciones/laminas.json`; si faltan, la web se genera igual, sin galería ni figuras.
- Exámenes: mientras no exista el banco de preguntas (`src/examenes.ok` y `tools/exam/out/lote1`), «Exámenes» enlaza a Medpedia (`banco=traumatologia`).
