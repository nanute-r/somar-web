# Grupo SOMAR Properties · web

Web estática (HTML + CSS + JS, sin dependencias ni compilación) de la empresa familiar SOMAR.
Se publica en https://www.gruposomarproperties.com con GitHub Pages (archivo `CNAME`).

- `index.html`: toda la web (ES/EN con un botón; textos en `<span lang="es|en">`, datos de villas y proyectos en el `<script>` final).
- `img/`: fotos de los dossiers de las villas y del edificio de Málaga.
- `og.jpg`, `favicon.svg`, `robots.txt`, `sitemap.xml`: compartir en redes y Google.

Reglas de contenido: no usar el nombre "ATTA" (el proyecto se llama "Campanario Golf Villas"); precios "a consultar"; contacto por WhatsApp +34 617 44 30 29 e info@gruposomarproperties.com.

## v2 (dic 2026): web con subpáginas
- Las páginas HTML se generan con `python3 _build/build.py` (requiere Pillow). Edita textos y datos en ese archivo, no en los index.html generados.
- Estilos y scripts compartidos en `assets/`. Tipografías Geist y Geist Mono en `fonts/` (licencia OFL).
- Páginas: inicio, /proyectos/, /proyectos/campanario-golf-villas/ (+ villa-4, villa-5, villa-8), /proyectos/edificio-museo/, /nosotros/, /contacto/, 404.
