# PLAN.md — Hitos

Regla: no se pasa al siguiente hito hasta que el anterior pasa sus comprobaciones. Si algo falla, se arregla antes de seguir.
Comprobación base de cada hito: `python3 _build/build.py && python3 _build/check.py` + capturas a 390 / 768 / 1440 px en ES y EN.

## Hito 1 — Auditoría (sin cambios)
- Recorre todas las páginas y escribe en `docs/STATUS.md` una lista priorizada de problemas: visuales, de usabilidad, de rendimiento y de accesibilidad.
- Acepta: lista con al menos 20 puntos concretos, cada uno con página, captura o medida, y propuesta de arreglo.

## Hito 2 — Base técnica
- Imágenes: tamaños y `srcset` correctos, `fetchpriority` en la imagen principal, carga diferida en el resto.
- CSS: elimina reglas muertas y duplicadas, ordena por capas (base, componentes, páginas), sin cambiar el aspecto.
- Accesibilidad: foco visible, orden de tabulación, menú móvil con teclado, galería con teclado y Escape.
- Acepta: Lighthouse ≥ objetivos de `PROMPT.md`; capturas antes y después iguales salvo mejoras intencionadas.

## Hito 3 — Portada
- Portada con más presencia: entrada orquestada (una sola), jerarquía tipográfica más rica, transición suave entre fotos.
- Acepta: carga en < 2,5 s (LCP) en móvil 4G simulado; ningún efecto se repite en cada sección.

## Hito 4 — Villas (Campanario Golf Villas y fichas de villa)
- Plano interactivo más claro (estado de cada villa con «precio a consultar»), comparativa de villas, galería por estancias, «qué hay cerca».
- Acepta: se puede elegir y comparar villas solo con teclado; nada muestra precios.

## Hito 5 — Trayectoria y fichas históricas
- Ritmo editorial: cronología más visual, galerías con proporciones variadas, paso entre fichas.
- Acepta: se respetan las decisiones 4 a 9 de `AGENTS.md`.

## Hito 6 — Inversión, Nosotros, Contacto, Datos
- Refinar maquetación y lectura; mantener el tono discreto (decisiones 11 y 12) y el formulario (decisiones 17 y 18).
- Acepta: el formulario envía por email sin abrir el correo y muestra «Enviado correctamente».

## Hito 7 — Pulido final
- Microinteracciones solo cuando las provoca el usuario, transiciones entre páginas, revisión de textos ES/EN (erratas, coherencia), 404 cuidada.
- Acepta: todas las comprobaciones verdes y `docs/STATUS.md` cerrado con resumen.

## Notas de decisión
- Cuando dudes entre dos opciones, elige la más sobria y anótalo aquí para no volver a cambiarlo.
