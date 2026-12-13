# PROMPT.md — Objetivo de la mejora con GPT-6.3 Astra

## Objetivo
Llevar gruposomarproperties.com al nivel de las mejores webs de promotoras e inmobiliarias de lujo europeas: que transmita una casa familiar seria, con tres generaciones de oficio, y que se note un trabajo de diseño muy cuidado en cada detalle.
Públicos, por orden: compradores internacionales de las villas, propietarios y socios potenciales (family offices, otras familias), y prensa o colaboradores.

## Lo que sí queremos
- Más impacto visual sin perder sobriedad: fotografía a gran tamaño, ritmo editorial, tipografía trabajada como elemento de diseño, transiciones entre páginas cuidadas.
- Interacciones que respondan al usuario: el plano de villas, el mapa de la Costa del Sol, la galería con zoom y teclado, las comparativas de villas.
- Páginas de villa que vendan: recorrido por estancias, plano interactivo, «qué hay cerca» con tiempos, ficha descargable si ya existe el dossier.
- Detalle técnico impecable: carga rápida (LCP < 2,5 s en móvil), imágenes responsive, foco visible, uso con teclado, textos alternativos, metadatos y datos estructurados correctos.
- Todo en español e inglés.

## Lo que no queremos (no-objetivos)
- Nada de lo que prohíbe `AGENTS.md` → «Decisiones cerradas». Esas decisiones mandan sobre este documento.
- No rediseñar la marca: se mantienen tipografías, paleta y logotipo.
- Ni plantillas genéricas de «landing SaaS», ni estética de «hecho con IA» (etiquetas en mayúsculas, numeraciones decorativas, tarjetas idénticas con sombra, degradados de adorno).
- Ni frameworks, ni CDNs, ni contenido inventado.

## Entregables
- Una pull request por hito (ver `docs/PLAN.md`), con capturas antes y después a 390 y 1440 px y la tabla de Lighthouse.
- `docs/STATUS.md` actualizado al final de cada hito.

## Hecho cuando
- `python3 _build/build.py && python3 _build/check.py` termina en `OK`.
- Lighthouse móvil en portada, villa y trayectoria: rendimiento ≥ 90, accesibilidad ≥ 95, buenas prácticas ≥ 95, SEO 100.
- Consola sin errores en Chrome y Safari, en escritorio y en móvil.
- Ninguna decisión cerrada de `AGENTS.md` se ha roto (el check lo comprueba).
