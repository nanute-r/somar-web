# AGENTS.md — Grupo SOMAR Properties (web)

Instrucciones para cualquier agente (Codex, GPT-6.3 Astra, Claude) que trabaje en este repositorio.
Léelo entero antes de tocar nada. Las secciones «Decisiones cerradas» son órdenes del cliente: no se discuten ni se revierten.

## Cómo funciona el proyecto
- Web estática publicada con GitHub Pages en https://www.gruposomarproperties.com (rama `main`, archivo `CNAME`).
- **Todo el HTML se genera** con `python3 _build/build.py`. Nunca edites a mano los `index.html` generados: edita `_build/*.py`, `assets/site.css` o `assets/site.js` y vuelve a generar.
  - `_build/build.py`: plantilla, portada, proyectos, villas, nosotros, contacto, datos (FAQ), sitemap, llms.txt.
  - `_build/trayectoria.py`: página de trayectoria (cronología TL, destacados FEAT, archivo ARCH, empresas COS).
  - `_build/historia_proyectos.py`: fichas históricas (lista HP; un dict = una página `/trayectoria/<slug>/`).
  - `_build/inversores.py`: página de inversión. `_build/mapa.py`: mapa SVG interactivo de la Costa del Sol.
- Bilingüe: todo texto visible va con `t("español", "English")`. El idioma lo cambia `assets/site.js`.
- Imágenes en `img/`; `build.py` genera variantes WebP solo. Fuentes propias en `fonts/` (Cormorant Garamond + Jost).
- **Puerta de calidad obligatoria:** `python3 _build/check.py` tiene que terminar en `OK` antes de cada commit.

## Decisiones cerradas (no revertir)
Marca y contenido
1. Nunca usar el nombre «ATTA» ni «Atta Villas». Las villas son **Campanario Golf Villas** (El Campanario Golf, Estepona).
2. Precios siempre **«precio a consultar» / «price on request»**. No publicar cifras de precio.
3. La sede de la empresa es **Marbella** (pie, contacto, datos estructurados). Estepona solo como ubicación de las villas.
4. **Nada negativo** en ningún sitio. Siguen excluidos crisis, concurso, deuda, obras paradas o abandonadas y el hotel Conrad. No recuperar la ficha «Park Hyatt Casares». Las menciones a Hyatt y 2008 se limitan a la excepción de Prensa de la decisión 6. No publicar 2009.
5. Sin cifras antiguas de Evemarina: ni «+10.000 viviendas», ni «164 M€», ni «200 empleados».
6. En Prensa de Trayectoria se permiten los dos enlaces del 30 de enero de 2008 sobre la venta del hotel Hyatt por Grupo Evemarina. Solo titular, medio, fecha y enlace. Sin reproducir los artículos. Se permiten Pamasa, Antrasa y Ramos y Ramos Arquitectos con datos documentados.
7. Fundador del estudio: **Eduardo Ramos Guerbós** (con tilde). El hito de 1965 dice «en toda la provincia de Málaga, de la costa a Ronda».
8. En Trayectoria: «Detrás de cada **hogar** hay seis décadas de oficio» (no «villa»).
9. Edificio Bahía y Edificio San Juan Bosco: solo como filas del archivo, sin ficha propia (relación familiar sin confirmar).
10. Nada inventado: ni personas, ni testimonios, ni reseñas, ni cifras sin fuente. Los datos de mercado llevan fuente al pie. La página de inversión lleva el aviso «no constituye una oferta de inversión».
10b. Los Almendrales figura en desarrollo, con «Imágenes conceptuales» y ubicación limitada a Costa del Sol. No publicar presupuestos, instrucciones creativas, notas familiares, coordenadas de la finca ni el dossier privado. No publicar la dirección de la vivienda unifamiliar.

Inversión (tono discreto)
11. No debe notarse que se buscan inversores: en el menú se llama **«Inversión»**; no hay tarjeta de inversión en la portada; no usar «Invierte junto a la familia» ni «Solicitar presentación».
12. En /proyectos/ el orden es: Campanario Golf Villas, Edificio Museo, proyectos en desarrollo con portada (Los Almendrales primero), Trayectoria y, **al final**, Próximo proyecto (también en los filtros).

Diseño
13. Identidad: titulares en Cormorant Garamond, texto en Jost. Fondo blanco #fafaf9, grafito #0e1317, acento champán #b08d57 / #d9bf90. Nada de turquesa, Geist ni fuentes monoespaciadas. Nada de fondo crema #F4F1EA ni acento terracota.
14. Sin etiquetas pequeñas en mayúsculas encima de cada título, sin numeración «01 / 02» decorativa (solo en la cronología y en el proceso), sin coordenadas ni «HUD», sin flechas dentro de los botones.
14b. Se permiten y se buscan 3D, WebGL y animación de nivel estudio (ver `docs/PROMPT.md` → «Momentos firma»), pero cada movimiento tiene que contar algo (la luz, el lugar, la arquitectura, el tiempo). Prohibido el efecto genérico de «aparecer deslizando» en cada bloque. El texto siempre se lee sin esperar a ninguna animación.
15. Portada: el carrusel de fotos pasa solo; **no hay botón de pausa/play**.
16. No hay botón «llms.txt» en ninguna página (el archivo `llms.txt` se mantiene para buscadores e IA).

Contacto
17. Bloque de contacto en lista (`.cways`): teléfono y email **en una sola línea**, también en móvil.
18. Formulario: botón **«Enviar por email» a la izquierda** (envío directo con FormSubmit por AJAX, sin abrir el programa de correo, mensaje «✓ Enviado correctamente…») y **«Enviar por WhatsApp» a la derecha**. No añadir `mailto:` como alternativa.
19. Cuidado con las clases ya usadas: `.wa` es el botón flotante de WhatsApp, `.ways` son las tarjetas de inversión, `.cways` es la lista de contacto.

## Reglas de trabajo
- Trabaja en una rama y abre una pull request; no hagas push directo a `main`.
- Commits pequeños y explicados. Antes de cada commit: `python3 _build/build.py && python3 _build/check.py`.
- Revisa cada página cambiada con capturas a 390, 768 y 1440 px, en español y en inglés.
- Sin frameworks de aplicación (React, Vue…) ni pasos de compilación obligatorios. Se permiten librerías de gráficos y animación (por ejemplo three.js o GSAP) **copiadas al repositorio** en `assets/vendor/` (sin CDN), cargadas solo en las páginas que las usan y después de que se vea la primera imagen.
- Presupuesto: el texto y la imagen principal aparecen en < 2,5 s en móvil 4G; el 3D se carga después, va a 60 fps en un portátil normal, limita la resolución en pantallas de alta densidad, se pausa fuera de pantalla y tiene versión estática para móviles modestos y para `prefers-reduced-motion`.
- Rendimiento y accesibilidad: Lighthouse móvil ≥ 90 en rendimiento y ≥ 95 en accesibilidad, buenas prácticas y SEO. Consola sin errores. Respeta `prefers-reduced-motion`.
- Si una decisión cerrada te parece mejorable, no la cambies: anótala en `docs/STATUS.md` como propuesta.
