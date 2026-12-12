# Blog de Traumatolopedia: entradas nuevas periódicas

Mismo sistema que el resto de webs de la red Medpedia: el blog sale en la portada y se actualiza añadiendo entradas, guardando el histórico. La frecuencia la decide Alex.

## Repos y ramas
- Código fuente: https://github.com/sosarme-hue/traumatolopedia, rama `claude/project-thread-t33kt6` (build.py, build_extra.py, src/, assets/, tools/, _img/). Clónala en /home/user/traumatolopedia.
- Web generada: rama `main` del mismo repo (solo dist). tools/publicar-trauma.sh la clona en /home/user/trauma-web (o la crea si el repo aún está vacío), copia dist y hace push.
- pip install markdown pillow (Python 3.12 o posterior)

## Entrada nueva (solo se añade; nunca se borra ni se edita una entrada antigua)
- `src/blog/es/AAAA-MM-DD-slug.md` y `src/blog/en/AAAA-MM-DD-slug-en.md`, con la fecha de hoy.
- Cabecera ES: `title`, `desc`, `health: si`. Cabecera EN: lo mismo + `es: <slug español sin fecha>`.
- 900-1.300 palabras, castellano de España (la EN en inglés británico). Estilo: las entradas del 2026-12-12.
- Enlaces internos relativos a fichas del catálogo: `../../<sección-es>/<slug-es>/` (también en la EN: build.py los traduce). Comprueba los slugs en CATALOGO.txt y que existen en src/es.
- Final «## Fuentes» / «## Sources» con referencias reales (guías SECOT, NICE, AAOS, Cochrane, ensayos y revisiones); no inventes cifras, DOI ni URL.
- Sin dosis, pautas ni programas de ejercicio individuales; signos de alarma y 112 cuando toque. Revisa los temas ya publicados en src/blog/es para no repetir.

## Generar, comprobar y publicar
1. `python3 tools/check.py` (0 errores) y `python3 build.py`.
2. Comprueba que existen dist/blog/<slug>/ y dist/en/blog/<slug-en>/, que la portada (dist/index.html y dist/en/index.html) muestra la entrada nueva en el bloque Blog y que `python3 tools/checklinks.py dist` no da enlaces rotos nuevos.
3. `bash tools/publicar-trauma.sh "Blog: <título>"` (genera con GX_REMOTO=1 y hace push a main).
4. Commit de los .md nuevos en la rama `claude/project-thread-t33kt6` y push (nunca force push).
5. Hostinger: `hosting_git_deploy-website-repository` (domain traumatolopedia.com, repository_url https://github.com/sosarme-hue/traumatolopedia.git, branch main, directory ""). Verifica con `hosting_files_list-website-and-directories` que aparece blog/<slug>/: el deploy puede decir «up to date» aunque sí haya hecho pull.
6. Nunca: borrar public_html ni assets/img del servidor (las fotos se descargan allí y no están en el repo), usar hosting_websites_deploy-static-site-archive, force push.
