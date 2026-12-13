# PLAN.md — Hitos

Regla: no se pasa al siguiente hito hasta que el anterior pasa sus comprobaciones. Si algo falla, se arregla antes de seguir.
Comprobación base de cada hito: `python3 _build/build.py && python3 _build/check.py` + capturas a 390 / 768 / 1440 px en ES y EN.

## Hito 1 — Auditoría (sin cambios)
- Recorre todas las páginas y escribe en `docs/STATUS.md` una lista priorizada de problemas: visuales, de usabilidad, de rendimiento y de accesibilidad.
- Acepta: lista con al menos 20 puntos concretos, cada uno con página, captura o medida, y propuesta de arreglo.

## Hito 2 — Base técnica (antes de los efectos)
- Imágenes: tamaños y `srcset` correctos, `fetchpriority` en la imagen principal, carga diferida en el resto.
- CSS: elimina reglas muertas y duplicadas, ordena por capas (base, componentes, páginas), sin cambiar el aspecto.
- Accesibilidad: foco visible, orden de tabulación, menú móvil con teclado, galería con teclado y Escape.
- Acepta: Lighthouse ≥ objetivos de `PROMPT.md`; capturas antes y después iguales salvo mejoras intencionadas.

## Hito 3 — Sistema de movimiento
- Define en `assets/` un sistema común: curvas y duraciones, transiciones entre páginas (View Transitions), entrada de titulares, imagen que se expande de tarjeta a cabecera. Respeta `prefers-reduced-motion`.
- Acepta: ningún bloque usa el efecto genérico de aparecer deslizando; navegar entre páginas se siente continuo en Chrome y Safari.

## Hito 4 — Portada 3D «La luz de la Costa del Sol» (momento firma 1)
- Modelo 3D estilizado de una villa a partir de los planos e infografías; luz solar ligada al scroll; versión estática de respaldo.
- Acepta: LCP < 2,5 s (el 3D se carga después), 60 fps en portátil, ≥ 30 fps en móvil medio, respaldo correcto sin WebGL.

## Hito 5 — Campanario Golf Villas en 3D y fichas de villa (momentos firma 2 y 3)
- Plano 3D interactivo de las 8 villas con estado y «precio a consultar»; fichas de villa como recorrido; lista accesible alternativa.
- Acepta: se puede elegir villa con teclado y con el dedo; nunca aparece un precio.

## Hito 6 — Trayectoria y mapa (momentos firma 4 y 5)
- Cronología narrativa con scroll; archivo de blanco y negro a color; mapa con relieve y cámara.
- Acepta: se respetan las decisiones 4 a 9 de `AGENTS.md`; el texto se lee sin esperar a la animación.

## Hito 7 — Inversión, Nosotros, Contacto, Datos
- Llevar estas páginas al mismo nivel visual sin perder el tono discreto (decisiones 11 y 12) ni el formulario (17 y 18).
- Acepta: el formulario envía por email sin abrir el correo y muestra «Enviado correctamente».

## Hito 8 — Pulido de estudio
- Microdetalles, revisión de textos ES/EN, 404 cuidada, pruebas en Chrome, Safari y Firefox, escritorio y móvil.
- Acepta: todas las comprobaciones verdes y `docs/STATUS.md` cerrado con resumen y capturas.

## Notas de decisión
- Cuando dudes entre dos opciones, elige la más sobria y anótalo aquí para no volver a cambiarlo.
