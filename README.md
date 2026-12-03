# Web de Zentra Consulting (zentraconsulting.es)

- `src/template.html`: la página principal, con marcadores {{...}}.
- `src/icons.json`, `src/LOGO_*.txt`, `src/FAV.txt`: iconos y logos en línea.
- `build.py`: genera `public/index.html` (incluye el FAQ y sus datos estructurados FAQPage) y las páginas legales.
- `public/`: lo que se publica en Netlify (imágenes, tipografías, sitemap, robots, llms.txt).

Para cambiar algo: editar `src/template.html` o el FAQ en `build.py`, ejecutar `python3 build.py` y subir también `public/`.
Netlify publica la carpeta `public/` tal cual (no hay comando de build).
