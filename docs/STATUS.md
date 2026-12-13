# Estado de la revisión de Grupo SOMAR Properties

## Estado

**Hito 7 de 8 completado.** Siguiente paso, hito 8. Cada PR parte de la anterior para que se pueda revisar un único hito a la vez. La primera parte de `main`. Integrar en orden, conservando los commits comunes.

## Decisiones tomadas con el cliente

Rige [AGENTS.md](../AGENTS.md). Se aplica el umbral más exigente de los dos documentos para las páginas públicas. Rendimiento ≥ 90, accesibilidad y buenas prácticas ≥ 95, SEO 100, LCP inferior a 2,5 s. La 404 debe conservar `noindex`.

## Preguntas para la familia

- ¿Se ha confirmado el enlace de activación de FormSubmit en el buzón de info@? Solo el titular puede confirmar la recepción. Las pruebas del formulario usan respuestas simuladas para evitar consultas de prueba a la familia.
- ¿Existe un modelo arquitectónico aprobado para publicación? Mientras tanto se usará una maqueta interpretativa de los planos y renders del repositorio, identificada como tal. Se mantienen los estados publicados sin deducir reservas.
- ¿Qué referencia municipal queréis enlazar para la medida urbanística citada en Edificio Museo? Hasta disponer de la fuente, evitar conclusiones de rentabilidad o revalorización sin respaldo.

## Método

Se sirve la raíz en el puerto 8765 con `python3 -m http.server`. Capturas del primer encuadre y de la página completa, tras recorrerla, en 390 × 844, 768 × 1024 y 1440 × 900. ES y EN se comprueban por separado. Los identificadores de evidencia siguen el patrón página-ancho-idioma. La variante completa lleva el sufijo `-full`.

Lighthouse 12.8.2 móvil en Chromium 156, simulación 4G predeterminada, servidor local con gzip para HTML, CSS y JS. Las cifras son de laboratorio. La cadencia se mide con `requestAnimationFrame` durante 1,8 s de desplazamiento continuo en Chromium, con ventanas de 390 y 1440 px. Las ventanas estrechas emulan el tamaño y el tacto, sin certificar hardware físico.

## Hito 1 · Auditoría inicial

Puerta de calidad superada. Se revisaron 19 rutas × 3 anchuras × 2 idiomas, con 114 encuadres y 114 vistas completas. Sin errores de página ni recursos rotos. Prioridad P0 para confianza y funcionamiento, P1 para acceso y lectura, P2 para refinamiento visual.

| Prioridad | Página y evidencia | Problema y propuesta |
|:--|:--|:--|
| P0 | Contacto · simulación de HTTP 200 con HTML | El formulario muestra éxito y vacía los campos sin confirmación del proveedor. Exigir un JSON de éxito explícito y conservar los datos si falla. |
| P0 | Villas 4, 5 y 8 · 3 objetos de vivienda | El municipio del inmueble en JSON-LD coincide con la sede en vez de con el proyecto. Separar organización de inmueble y comprobar ambos. |
| P0 | Inicio, Inversión, Trayectoria, Hoyo, Mazas y Ciudad de la Salud · 6 HTML y llms.txt | Se publican fechas excluidas por la decisión 4. Omitir esas fechas en fichas, mapa, textos, metadatos y resumen, sin sustituirlas por otras. |
| P0 | Edificio Museo · museo-1440-es-full | El cierre pide explícitamente coinversión y el bloque de mercado no lleva fuente al pie. Centrar la consulta en el edificio y la gestión acreditada. |
| P0 | Contacto · contacto-390-es-full | Los dos envíos comienzan en x=43, a alturas 1094 y 1158. Mantener email a la izquierda y WhatsApp a la derecha en una fila adaptable. |
| P1 | Inicio · inicio-390-es | El botón flotante invade el segundo enlace de cabecera en un rectángulo de 41 × 17 px. Reservar espacio en el primer encuadre. |
| P1 | Menú de inicio · 390 px, ocho pulsaciones de Tab | El foco sale del menú y Escape deja el panel abierto. Cerrar al salir, devolver el foco al disparador con Escape y vigilar la altura disponible. |
| P1 | Inicio e Inversión · 390 px, accesibilidad 96 y 97 | Dos marcadores de Málaga distan 7 px y sus áreas miden 26 px. Separar áreas de interacción y dar acceso por nombre. |
| P1 | Inicio · filtro de trayectoria | Quedan dos enlaces atenuados en la tabulación y la ficha sigue en Campanario. Actualizar ficha y foco con los resultados. |
| P1 | Inversión · inversion-390-en-full | El mapa pide usar el ratón y mantiene el rótulo del mar en español. Ofrecer selección táctil y traducción completa. |
| P1 | Proyectos · proyectos-390-es | La imagen principal de 328 px llega con carga diferida y recurso de 800 px. Darle prioridad y ajustar los tamaños. |
| P1 | Campanario · campanario-390-es-full y EN | La comparativa ocupa 393 y 371 px dentro de 350. Usar cabeceras compactas, cifras tabulares y unidades compartidas. |
| P1 | Campanario · campanario-390-es-full | Dos parcelas distan 32 px entre centros de 34 px. Separar controles, mostrar estado antes de navegar y enlazar comparativa y lista. |
| P1 | Villas 4, 5 y 8 · LCP 3,15 / 2,70 / 2,86 s | La portada compite con el mosaico. Reducir encuadres verticales y servir miniaturas ajustadas al ancho real. |
| P1 | Villa 5 · visor a 390 px | El plano ampliado mide solo 226 × 109 px. Sacar las flechas de los lados, permitir cambiar de planta y ampliar el dibujo. |
| P1 | Villa 8 · villa-8-390-en-full | El visor de ocho estancias sustituye la foto antes de decodificar la siguiente. Mantener la anterior hasta que esté lista y admitir gestos. |
| P1 | Doña Julia y Cartagena · LCP 3,38 y 3,00 s | Las fotografías de archivo compiten con las galerías. Precargar solo el encuadre principal y reducir miniaturas. |
| P1 | Datos · Lighthouse 98 en accesibilidad | Se salta del título principal a preguntas de nivel 3. Introducir un título de sección real. |
| P1 | Inversión · 390 px | Las cuatro pestañas miden 686 px en ES y 669 en EN. Mostrar todas sin obligar a descubrir un carril invisible. |
| P1 | Contacto · contacto-390-en | El selector mezcla ambos idiomas y el flotante se superpone al campo. Localizar las opciones y despejar el formulario. |
| P2 | Portada · inicio-1440-es | La misma foto abre Inicio y Campanario. Dar identidad a la portada con luz sobre la maqueta y conservar el carrusel automático. |
| P2 | Proyectos · proyectos-1440-es-full | El último proyecto queda solo, junto a media fila vacía. Resolver el cierre en una franja editorial con dibujo propio. |
| P2 | Campanario · campanario-1440-en-full | Seis prestaciones ocupan cuatro columnas y dejan dos huecos. Formar dos filas de tres. |
| P2 | Trayectoria · trayectoria-390-es-full | El recorrido alcanza 11.255 px y los nueve hitos tienen el mismo peso. Relacionar año y relato sin bloquear el desplazamiento. |
| P2 | Trayectoria · trayectoria-768-en-full | Las doce imágenes de archivo solo recuperan el color al pasar el ratón. Activarlas también en lectura táctil y foco. |
| P2 | Nosotros e Inversión · 1440 px | Ambas páginas abren con la misma foto y encuadre. Diferenciar el relato familiar y el patrimonial con material existente. |
| P2 | Datos · datos-1440-en-full | Siete datos compiten en una única fila y el contacto queda sin enlace. Agrupar información y activar el contacto. |
| P2 | 404 · 404-390-es y 404-1440-en | Una sola salida en un espacio vacío de 70 vh. Proponer inicio y proyectos con una imagen existente y conservar la exclusión de buscadores. |

### Mediciones de partida

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS |
|:--|--:|--:|--:|--:|--:|--:|
| inicio | 100 | 96 | 100 | 100 | 1,88 | 0,000 |
| proyectos | 100 | 100 | 100 | 100 | 1,74 | 0,017 |
| campanario | 99 | 100 | 100 | 100 | 2,03 | 0,030 |
| villa-4 | 94 | 100 | 100 | 100 | 3,15 | 0,000 |
| villa-5 | 96 | 100 | 100 | 100 | 2,70 | 0,000 |
| villa-8 | 96 | 100 | 100 | 100 | 2,86 | 0,000 |
| museo | 99 | 100 | 100 | 100 | 1,81 | 0,000 |
| nosotros | 100 | 100 | 100 | 100 | 1,89 | 0,000 |
| julia | 91 | 100 | 100 | 100 | 3,38 | 0,002 |
| hoyo | 99 | 100 | 100 | 100 | 1,95 | 0,000 |
| palmas | 100 | 100 | 100 | 100 | 1,88 | 0,002 |
| cartagena | 95 | 100 | 100 | 100 | 3,00 | 0,016 |
| mazas | 99 | 100 | 100 | 100 | 2,25 | 0,000 |
| salud | 100 | 100 | 100 | 100 | 1,36 | 0,005 |
| trayectoria | 100 | 100 | 100 | 100 | 1,36 | 0,012 |
| inversion | 99 | 97 | 100 | 100 | 1,95 | 0,000 |
| contacto | 100 | 100 | 100 | 100 | 1,36 | 0,018 |
| datos | 100 | 98 | 100 | 100 | 1,36 | 0,005 |
| 404 | 100 | 100 | 100 | 63 | 1,36 | 0,000 |

| Desplazamiento | 390 px | 1440 px |
|:--|--:|--:|
| inicio | 58,3 | 60 |
| campanario | 60 | 60 |
| villa-5 | 59,5 | 56,7 |
| trayectoria | 60 | 58,9 |

## Hito 2 · Base técnica

- Se comparten los tamaños y recortes de WebP entre la imagen prioritaria y su precarga. Las miniaturas salen del JPEG original y mantienen el tamaño intrínseco en el HTML. Se comprobaron en disco los anchos declarados, enlaces, anclas y referencias de accesibilidad de las 19 páginas.
- Se consolidó la cascada en base, componentes, páginas y movimiento. Las diferencias deliberadas en las capturas incluyen el contraste sobre foto, el símbolo de WhatsApp, los objetivos táctiles, la disposición de formularios y pestañas y las franjas que dejaban huecos. Sin efectos de entrada de bloques ni dependencia de JS para verlos.
- El menú responde a Escape y se cierra al salir con Tab. El visor devuelve el foco, admite Inicio, Fin y flechas y usa el ancho del móvil. La tabla mantiene las tres columnas a 320 px. El filtro del mapa actualiza la ficha y excluye del teclado los puntos filtrados.
- El formulario comprueba la respuesta JSON de FormSubmit y conserva el texto ante un error o caducidad. Se interceptaron las peticiones, las aperturas de WhatsApp y los casos de error. En 320, 390, 768, 1024 y 1440 px se verificaron orden, alineación y datos de contacto.
- Se distinguió la sede de Marbella de los inmuebles de Estepona, con validación de ambos tipos en JSON-LD. Se retiraron las fechas excluidas, las llamadas a captar capital y la afirmación de mercado pendiente de fuente. La FAQ, el texto visible y el resumen para buscadores comparten datos.
- Se compararon las 114 combinaciones de capturas con la referencia. Se probaron navegación, idiomas, visor, filtros, formulario y lectura sin JS en Chrome. Se hicieron pruebas adicionales de navegación y teclado en Firefox y de navegación en WebKitGTK 2.52.6. En WebKitGTK a 390 px se usa un marco de esa anchura porque la barra de MiniBrowser fija un ancho mínimo mayor.

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS |
|:--|--:|--:|--:|--:|--:|--:|
| inicio | 99 | 100 | 100 | 100 | 1,67 | 0,000 |
| campanario | 100 | 100 | 100 | 100 | 1,82 | 0,033 |
| villa-5 | 100 | 100 | 100 | 100 | 1,81 | 0,000 |
| trayectoria | 100 | 100 | 100 | 100 | 1,51 | 0,012 |
| inversion | 100 | 100 | 100 | 100 | 1,58 | 0,000 |
| contacto | 100 | 100 | 100 | 100 | 1,36 | 0,000 |
| datos | 100 | 100 | 100 | 100 | 1,51 | 0,000 |

| Desplazamiento | 390 px | 1440 px |
|:--|--:|--:|
| inicio | 56,7 | 55 |
| campanario | 58,9 | 57,2 |
| villa-5 | 59,5 | 60 |
| trayectoria | 57,8 | 57,2 |

## Hito 3 · Movimiento y continuidad

- Se unifican ritmo, curvas, pulsación y foco. Solo el titular principal entra palabra a palabra. El texto y sus espacios están presentes desde el HTML y se puede leer el primer fotograma. Ningún bloque depende de entrar en pantalla.
- La fotografía de la tarjeta acompaña la navegación a la ficha y el retorno. Campanario usa el mismo render en ambos extremos. Se aplaza el cambio de recorte hasta el final de la ampliación para evitar dos contornos. La navegación y el contacto permanecen estables.
- Se eligió View Transitions nativo para mantener los enlaces, el historial y el desplazamiento del navegador. Sin soporte se navega de forma convencional. Con movimiento reducido se omiten el despiece del titular, las animaciones y la transición de página.
- Verificación con 114 combinaciones de página, anchura e idioma. Doce recorridos de ida y vuelta en Chrome, seis cambios de ficha en WebKitGTK y navegación en Firefox. Revisión del fotograma intermedio y de la limpieza de estilos. WebKitGTK comprueba el motor, queda pendiente probar Safari en hardware Apple.

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS |
|:--|--:|--:|--:|--:|--:|--:|
| inicio | 100 | 100 | 100 | 100 | 1,65 | 0,000 |
| campanario | 98 | 100 | 100 | 100 | 2,26 | 0,033 |
| villa-5 | 99 | 100 | 100 | 100 | 1,88 | 0,000 |
| trayectoria | 99 | 100 | 100 | 100 | 1,43 | 0,012 |

| Desplazamiento | 390 px | 1440 px |
|:--|--:|--:|
| inicio | 59,4 | 55,6 |
| campanario | 59,5 | 58,3 |
| villa-5 | 60 | 57,2 |
| trayectoria | 58,4 | 60 |

## Hito 4 · La luz de la Costa del Sol

- Maqueta de estudio de la Villa 5. Las plantas `plan5-14` y `plan5-15` orientan los volúmenes, el porche y la posición de la piscina. Los renders exteriores de la villa guían los vuelos, la piedra, las pérgolas y el vidrio. Es una interpretación visual de la luz, sin pretensión de cálculo solar ni valor contractual.
- El encuadre inicial se sirve como imagen (33 KB en móvil). Tras pintarse se incorpora WebGL 2. Un hilo de trabajo dedicado, donde está disponible, calcula la luz directa y el mapa de sombras sobre la malla. La textura de oclusión de esta misma maqueta recoge el rebote ambiental. Al mover el sol se simplifica la sombra de las hojas. En reposo se recupera el detalle y se deja de renderizar.
- El desplazamiento ordinario recorre el día. La barra táctil y de teclado permite elegir la luz sin desplazarse. El texto está en HTML y el acceso a las villas queda bajo la maqueta. El carrusel se mantiene automático en la fotografía de Campanario. En pantallas bajas se elimina la fijación.
- En Chrome 159 con Mesa llvmpipe, se contaron los fotogramas devueltos por el hilo de renderizado durante dos recorridos de 2,5 s. A 1440 px se midieron 59,9 y 60,3 fps. A 390 px, 60,2 y 59,8 fps. El cuadro inferior mide otra cosa, el desplazamiento de la página durante 1,8 s, incluyendo salida del encuadre. Hay variación entre pasadas en este servidor sin GPU dedicada. Queda por contrastar en equipos físicos.
- 114 combinaciones y seis encuadres adicionales al atardecer. Se probaron movimiento reducido, ahorro de datos, memoria limitada, ausencia de WebGL, pérdida y recuperación del contexto, controles táctiles, Inicio y Fin, pausa al salir de pantalla y carrusel. Chrome, Firefox y WebKitGTK sin errores en los recorridos probados.

![Portada por la mañana y al atardecer, escritorio ES y móvil EN](../img/revision/luz.webp)

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS |
|:--|--:|--:|--:|--:|--:|--:|
| inicio | 99 | 100 | 100 | 100 | 2,06 | 0,002 |
| campanario | 99 | 100 | 100 | 100 | 2,25 | 0,033 |
| villa-5 | 100 | 100 | 100 | 100 | 1,81 | 0,000 |
| trayectoria | 100 | 100 | 100 | 100 | 1,43 | 0,012 |

| Desplazamiento | 390 px | 1440 px |
|:--|--:|--:|
| inicio | 42,9 | 55,6 |
| campanario | 52,8 | 58,4 |
| villa-5 | 56,7 | 59,5 |
| trayectoria | 57,8 | 59,5 |

## Hito 5 · De la parcela al interior

- Maqueta interactiva de las ocho parcelas a partir del plano de implantación. La forma de cada parcela alimenta tanto el modelo como su área táctil. Las volumetrías y el paisaje son orientativos. El plano original sigue disponible junto al listado.
- Los estados y las seis superficies que se comparan salen de la misma fuente que las fichas. Siguen disponibles las villas 4, 5 y 8. Las demás conservan su estado de vendidas. Un primer toque muestra la información. El segundo toque o el enlace de la selección abre la ficha. También funcionan Tab, las flechas, Inicio, Fin y Escape. La tabla y la lista mantienen la selección sin depender de WebGL.
- El recorrido de cada villa agrupa ocho imágenes. Incorpora un fundido entre estancias, un ligero cambio de profundidad, miniaturas, gesto horizontal, ampliación y arrastre. En vertical se puede alternar el encuadre y la foto entera. Las tres plantas tienen texto propio y un punto de ampliación por plano. Al cerrar se conserva la última planta consultada. Sin JavaScript se muestran todas y cada imagen enlaza a su original.
- Los cuatro tiempos aproximados se comparten con la página del conjunto. La barra móvil enlaza con WhatsApp en el idioma elegido y nombra la villa. Revisión de las 24 superficies de las fichas frente a la versión de partida. La comprobación de importes detecta ahora también el símbolo al final de frase y los precios numéricos en JSON-LD.
- El plano se detiene tras cada elevación. En Chrome 159 con Mesa llvmpipe se contaron fotogramas recibidos durante dos recorridos de 2,5 s cambiando la selección cada 250 ms. A 390 px dio 60,1 y 59,6 fps, a 768 px 59,8 y 60,2, y a 1440 px 60,4 y 59,3. Se evitó recalcular el desenfoque del menú y el color de cada celda durante toda la animación. En el visor, al recorrer las ocho imágenes en 4,2 s, la página registró 53,6, 58,3 y 56 fps a esos mismos anchos. La tabla de abajo mide el desplazamiento general de la página.
- 114 combinaciones de página, idioma y ancho. Pruebas adicionales a 320 px, en horizontal, con movimiento reducido, sin JavaScript y sin WebGL. Chrome, Firefox y WebKitGTK pasaron la navegación por las parcelas, las galerías y el cambio de planta. Se probaron también las ventanas de la galería y del plano y el listado abierto con axe en ambos idiomas y los tres anchos. Se corrigió el nombre accesible de la barra móvil y se comprobó su inclusión en el contenido principal. El motor WebKit de Linux no cubre Safari ni los gestos de un iPhone físico.

![Parcela elegida y columna correspondiente, escritorio ES y móvil EN](../img/revision/parcelas.webp)

![Visor, planta y acceso a WhatsApp de la Villa 5 a 1440, 768 y 390 px](../img/revision/recorrido.webp)

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS |
|:--|--:|--:|--:|--:|--:|--:|
| inicio | 99 | 100 | 100 | 100 | 2,11 | 0,000 |
| campanario | 99 | 100 | 100 | 100 | 2,18 | 0,033 |
| villa-4 | 99 | 100 | 100 | 100 | 2,26 | 0,001 |
| villa-5 | 99 | 100 | 100 | 100 | 1,96 | 0,001 |
| villa-8 | 99 | 100 | 100 | 100 | 1,96 | 0,001 |
| museo | 100 | 100 | 100 | 100 | 1,80 | 0,000 |
| trayectoria | 100 | 100 | 100 | 100 | 1,51 | 0,012 |

| Desplazamiento | 390 px | 1440 px |
|:--|--:|--:|
| inicio | 58,4 | 52,8 |
| campanario | 58,9 | 60 |
| villa-4 | 60 | 59,5 |
| villa-5 | 59,5 | 57,8 |
| villa-8 | 57,2 | 58,9 |
| trayectoria | 60 | 59,5 |

## Hito 6 · La historia y el territorio

- [Trayectoria a tres anchos](../img/revision/historia.webp). La cabecera utiliza una axonometría de la Villa 5. Los primeros hitos se ilustran con láminas de dibujo, obra civil y arquitectura. Después aparecen imágenes del archivo. La fotografía recupera el color al llegar a la zona de lectura.
- Los nueve hitos se recorren con el desplazamiento normal de la página. En escritorio se pueden elegir años con Tab, flechas, Inicio y Fin o saltar a las obras. En móvil, con poca altura, con movimiento reducido o sin JS, la cronología es vertical. El contador utiliza solo las fechas publicadas.
- [Mapa en Inicio e Inversión](../img/revision/costa.webp). La línea de costa y el sombreado se han trazado a partir de Copernicus DEM GLO-90, servido por [Vershiny](https://github.com/agran/vershiny-dem). Se usaron las seis teselas del nivel global 0, columnas 349 a 351 y filas 106 y 107. El relieve viaja como WebP local de 6 a 49 KB. La atribución está junto al mapa. Se conservan las ocho ubicaciones orientativas del generador.
- La cámara se mueve al elegir un punto o un nombre. Escape vuelve a la vista general. Las fichas y los filtros comparten selección y al regresar se conserva la posición de lectura. Sin movimiento se puede seleccionar igualmente. Sin JS las ocho fichas son enlaces en el documento.
- Comprobaciones en ES y EN con 114 pares de capturas. Se probaron las nueve posiciones de cámara en 70 anchuras entre 320 y 2200 px. Sin solapes entre controles ni rótulos recortados. Recorridos táctiles y de teclado, cambios de idioma y seis viajes de ida y vuelta con transición de imagen. Pruebas en Chrome, Firefox y WebKitGTK. Axe sin incidencias en las páginas del hito.
- La puerta de calidad comprueba el fundador, el alcance geográfico de 1965, la frase sobre el hogar y las dos entradas sin ficha. Se verificó que rechaza seis alteraciones de prueba en memoria.
- Las fotos de las fichas se cargan al elegirlas. Se conserva el mismo contenido sin JS. En la comparación del mismo mapa antes y después de diferir las fotos, Lighthouse midió una bajada de 854 a 422 KB en Inicio y de 790 a 312 KB en Inversión. Se probaron con y sin JavaScript las ocho fotos a los tres anchos. Además de las páginas completas, axe revisó 48 estados de la cronología y del mapa en ambos idiomas.
- En Chrome con renderizado por software, cuatro desplazamientos de cámara durante cuatro segundos dieron 56,8 fps a 390 px, 59,8 a 768 px y 57,3 a 1440 px. La tabla inferior mide el desplazamiento de la página por separado.

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS |
|:--|--:|--:|--:|--:|--:|--:|
| inicio | 98 | 100 | 100 | 100 | 2,18 | 0,000 |
| campanario | 99 | 100 | 100 | 100 | 2,18 | 0,033 |
| villa-5 | 99 | 100 | 100 | 100 | 1,96 | 0,001 |
| trayectoria | 98 | 100 | 100 | 100 | 2,18 | 0,006 |
| inversion | 99 | 100 | 100 | 100 | 1,98 | 0,000 |

| Desplazamiento | 390 px | 1440 px |
|:--|--:|--:|
| inicio | 57,2 | 57,8 |
| campanario | 58,4 | 60 |
| villa-5 | 60 | 60 |
| trayectoria | 57,2 | 53,4 |
| inversion | 57,8 | 58,9 |

## Hito 7 · La familia, la inversión y el contacto

- [Nosotros y Contacto](../img/revision/familia.webp). La perspectiva de la Villa 5 se puede recorrer del dibujo a la infografía con el dedo, ratón o teclado. El dibujo es un SVG propio trazado a partir de la vista de fachada del repositorio. Se conserva la infografía si no carga el dibujo o falta JS. Prueba de arrastre y extremos del control en 12 anchos de 320 a 1920 px.
- Contacto conserva el origen de la consulta, con una opción general al entrar desde el menú. Email a la izquierda, WhatsApp a la derecha y datos completos en una línea. Se comprobaron 92 combinaciones de idioma y ancho de formulario y 81 posiciones del pie con el botón flotante. Se corrigió un solapamiento con Marbella que solo se veía al final del desplazamiento.
- Se probó la petición POST a FormSubmit mediante interceptación local. Hubo nueve casos de error, una caducidad a los 15 segundos, doble envío, cambio de idioma durante la petición, envío con Intro, comprobaciones de datos y respuesta positiva. Solo se reinicia el formulario al recibir confirmación válida. También se comprobó la apertura simulada de WhatsApp. La captura de éxito corresponde a una respuesta simulada. Queda pendiente confirmar el buzón con la familia.
- [Inversión y Datos](../img/revision/consultas.webp). Las estrategias de inversión enlazan a obras concretas y se pueden leer sin JavaScript. Se mantienen las fuentes de 2025 y el aviso legal literal. Se probaron 34 anchuras en los dos idiomas y 60 interacciones con teclado. Los doce apartados de preguntas usan la misma información en página, datos estructurados y llms.txt. La respuesta de disponibilidad reutiliza las superficies del generador.
- El comprobador rechaza cambios que rompan los canales de contacto, sus etiquetas, la confirmación de envío, los enlaces con motivo de consulta, el aviso de inversión o sus fuentes. Se verificó con 13 alteraciones en memoria.
- Se comprobaron las 19 páginas a 390, 768 y 1440 px en los dos idiomas. Las cuatro páginas del hito se probaron en Chrome, Firefox y WebKitGTK, incluidas la confirmación simulada y la recuperación de un error. Axe comprobó además 60 estados interactivos en los tres anchos, en ambos idiomas, sin incidencias. La medición de rendimiento cubre esas cuatro páginas y las cuatro principales.

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS |
|:--|--:|--:|--:|--:|--:|--:|
| inicio | 98 | 100 | 100 | 100 | 2,33 | 0,000 |
| campanario | 99 | 100 | 100 | 100 | 2,18 | 0,033 |
| villa-5 | 99 | 100 | 100 | 100 | 2,03 | 0,001 |
| nosotros | 99 | 100 | 100 | 100 | 1,80 | 0,000 |
| trayectoria | 98 | 100 | 100 | 100 | 2,18 | 0,006 |
| inversion | 99 | 100 | 100 | 100 | 1,99 | 0,024 |
| contacto | 100 | 100 | 100 | 100 | 1,51 | 0,000 |
| datos | 100 | 100 | 100 | 100 | 1,51 | 0,000 |

| Desplazamiento | 390 px | 1440 px |
|:--|--:|--:|
| inicio | 57,8 | 56,7 |
| campanario | 59,4 | 60 |
| villa-5 | 57,2 | 58,4 |
| nosotros | 60 | 60 |
| trayectoria | 60 | 52,3 |
| inversion | 60 | 59,5 |
| contacto | 59,4 | 60 |
| datos | 60 | 60 |
