# laristizabal1.github.io

Source of [laristizabal1.github.io](https://laristizabal1.github.io), the personal site of Luis Aristizabal.

A static page in English, `index.html`, and its Spanish version, `es/index.html`, plus images in `img/` and videos in `media/`.

Edit `index.html` only. The Spanish page is generated from it: update the matching text in `tools/es_text.py`, then run `python3 tools/build_es.py`. The build stops if any text is left in English. GitHub Pages serves it straight from the `main` branch.
