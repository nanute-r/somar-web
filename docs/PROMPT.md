# PROMPT.md — Objetivo de la mejora con GPT-6.3 Astra

## Objetivo
Que gruposomarproperties.com sea **mejor que la web de cualquier promotora de lujo de Europa**: la sensación tiene que ser de un estudio digital muy caro que ha pasado meses en ella. Experiencia inmersiva, 3D y animación de primer nivel, **manteniendo la simplicidad, la elegancia y una lectura cómoda en ordenador y móvil**.
Públicos, por orden: compradores internacionales de las villas, socios potenciales (family offices, otras familias), prensa y colaboradores.

## Principios
- Lujo silencioso: mucho aire, poca cosa a la vez, cada detalle hecho a mano. La espectacularidad está en la calidad, no en la cantidad de efectos.
- Cada animación cuenta algo del lugar o de la arquitectura: la luz del sol sobre las villas, el paso del tiempo en la trayectoria, la costa en el mapa.
- El contenido manda: titulares y textos se leen al instante, sin esperar a animaciones ni a cargas.
- Móvil de primera: en el móvil la experiencia es igual de cuidada, adaptada (gestos táctiles, versiones más ligeras del 3D), nunca una versión rota o recortada.

## Momentos firma (lo que debe hacer que la web impresione)
1. **Portada «La luz de la Costa del Sol»:** escena 3D en tiempo real de una villa de Campanario (modelo arquitectónico estilizado, acabado tipo maqueta blanca o materiales sobrios) construido a partir de los planos de `img/` y las infografías. Al hacer scroll el sol recorre el día hasta el atardecer y la luz y las sombras cambian sobre la arquitectura. Debajo, el titular y el acceso a las villas, siempre legibles.
2. **Plano 3D interactivo de Campanario Golf Villas:** las 8 parcelas en 3D sobre el golf; al pasar o tocar una villa se eleva y muestra su estado (disponible / reservada / vendida) y «precio a consultar»; clic para ir a su ficha. Alternativa accesible en lista.
3. **Fichas de villa como recorrido:** transición cinematográfica entre estancias (galería a pantalla completa con cambios suaves, profundidad en las infografías), plano interactivo por planta, «qué hay cerca» con tiempos.
4. **Trayectoria como relato:** cronología que avanza con el scroll (horizontal en ordenador, vertical en móvil), fotografías de archivo que pasan de blanco y negro a color, contador de años.
5. **Mapa de la Costa del Sol:** el mapa actual llevado a un nivel superior (relieve sutil, cámara que se desplaza de un proyecto a otro, líneas que se dibujan), sin perder la ficha y el filtro.
6. **Transiciones entre páginas** suaves (View Transitions), con la imagen de la tarjeta que se expande hasta la cabecera de la página siguiente.
7. **Microdetalles:** cursor sutil en escritorio sobre imágenes, botones magnéticos discretos, tipografía que entra palabra a palabra solo en los titulares principales, números que cuentan.

## Lo que no queremos
- Nada de lo que prohíbe `AGENTS.md` → «Decisiones cerradas»: esas decisiones mandan sobre este documento.
- No cambiar la marca: tipografías, paleta y logotipo se mantienen.
- Nada de estética de plantilla o «hecho con IA»: etiquetas en mayúsculas, numeraciones decorativas, tarjetas idénticas con sombra, degradados de adorno, efecto de aparecer deslizando en cada bloque.
- Nada de scroll secuestrado que impida leer o volver atrás, ni pantallas de carga, ni sonido automático.
- Nada de contenido inventado.

## Hecho cuando
- `python3 _build/build.py && python3 _build/check.py` termina en `OK`.
- Lighthouse móvil en portada, Campanario, una villa y trayectoria: rendimiento ≥ 85 (con 3D), accesibilidad ≥ 95, buenas prácticas ≥ 95, SEO 100.
- El 3D va a 60 fps en un portátil normal y a ≥ 30 fps en un móvil de gama media; con `prefers-reduced-motion` o sin WebGL se ve la versión estática.
- Consola sin errores en Chrome, Safari y Firefox, escritorio y móvil.
- Ninguna decisión cerrada de `AGENTS.md` se ha roto.
