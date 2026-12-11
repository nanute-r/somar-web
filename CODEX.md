# Encargo para Codex: revisión antes de publicar

Eres revisor de una web estática ya terminada (lee README.md). No la rediseñes: el diseño, los textos y la marca están aprobados.
Haz una sola pull request con cambios pequeños y explicados, uno por commit:

1. Errores: revisa el JavaScript de `index.html` (consola limpia, galería, plano de villas, cambio ES/EN, formulario a WhatsApp) en Chrome, Safari y Firefox, escritorio y móvil (360 px).
2. Velocidad: objetivo Lighthouse móvil ≥ 90 en rendimiento. Convierte las fotos de `img/` a WebP con `<picture>` y respaldo JPEG, añade `width`/`height` a las imágenes y `srcset` donde ayude. No bajes la calidad visible.
3. Google: revisa metadatos, `og:*`, datos estructurados JSON-LD y `sitemap.xml`. Valídalos y corrige lo que falle.
4. Accesibilidad: contraste, foco visible, textos alternativos, uso con teclado del visor de fotos. Objetivo Lighthouse ≥ 95.

No cambies: nombres de proyectos, precios ("a consultar"), teléfono, email, colores ni tipografías. No añadas librerías, frameworks ni pasos de compilación.
En la descripción de la PR pon una tabla con las puntuaciones de Lighthouse antes y después.
