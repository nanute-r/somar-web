# Estado de la revisión de Grupo SOMAR Properties

## Hito 15 · Casa Chilches

[Capturas ES y EN, Lighthouse móvil y pruebas de interacción](hito-15/README.md) · Base `ba62d7f`

- **Publicación.** La ficha `/proyectos/casa-chilches/` reutiliza la plantilla de proyectos y se genera desde `_build/build.py`. La tarjeta «En obra» aparece en Portada y Proyectos. Se incluyen las preguntas frecuentes, el índice para buscadores y los datos estructurados. La selección municipal de los tres mapas compartidos se sitúa en el recuadro de Andalucía. La ficha no incorpora un mapa.
- **Fuente y alcance.** La ficha de la familia identifica la reforma y ampliación en obra, con dos plantas, tres dormitorios, tres baños y un aseo. El interior de unos 190 m² y la parcela de unos 690 m² son aproximaciones. La piscina privada mide 9 × 2,75 m. Las imágenes son conceptuales. Se muestran diez en la galería principal y trece en la serie «Maqueta». Los dos planos ampliables conservan los rótulos originales en español y se acompañan de una descripción en cada idioma.
- **Visor.** Los dos modelos llevan un único nodo. Las vistas de cada planta se obtienen mediante cortes a partir de los niveles del propio modelo, contrastados con los planos. La planta alta se acota para excluir el tejado lateral. El enlace compartido guarda idioma y planta. Solo pulsar «Explorar en 3D» inicia la carga de Three.js r180, GLTFLoader, MeshoptDecoder y el GLB correspondiente. Los controles funcionan con teclado, ratón y gestos táctiles. Sin WebGL o con ahorro de datos se muestran las imágenes estáticas.
- **Privacidad.** Los 27 originales visuales coinciden por SHA-256 con el material autorizado. Los documentos de referencia se conservan solo en el área local excluida de Git. Se revisaron con `grep` y `strings` los nombres y contenidos del árbol de publicación, incluidos los dos GLB. Se revisaron también el JSON interno, las 52 texturas y los metadatos de las imágenes. No se detectaron identificadores personales ni datos que sitúen la parcela. Las referencias de otros proyectos se contrastaron con la base y se conservaron. Para una sustitución futura, volver a revisar los originales antes de añadirlos.
- **Familia.** No queda ninguna decisión pendiente para esta ficha. La ubicación pública se limita a Chilches, Málaga y la referencia municipal de Vélez-Málaga en el mapa.


## Hito 14 · Proyectos, Los Almendrales y la familia

[Capturas ES y EN, pruebas y Lighthouse móvil](hito-14/README.md) · Base `c77d8f4`

### Criterio de publicación

- **Portada.** Ocho proyectos después de la apertura original. «Cartera» indica el año de generación para los tres proyectos activos, sin atribuirles fecha de inicio o entrega. Los años históricos son los del archivo. En Doña Julia, 2002 corresponde al inicio del proyecto y el estado realizado se refiere a la primera fase.
- **Los Almendrales.** La [edición visual](almendrales/Los-Almendrales-Visual.pdf) reúne cinco exteriores, siete interiores y tres plantas comerciales. El original se conserva solo en la copia de trabajo local, dentro de `docs/almendrales/_privado/`, excluido de Git. Mantener el original en el archivo privado de la familia. La ficha pública se genera a partir de los quince JPEG de `img/almendrales/`. Los planos conservan las leyendas impresas originales. La navegación, las leyendas de la web, la galería y WhatsApp funcionan en ambos idiomas.
- **Mapa.** Portada, Trayectoria e Inversión comparten el selector de 22 proyectos. Primero se muestran los dos actuales y el que está en desarrollo. El resto procede de las seis fichas históricas y las doce imágenes del archivo, más la entrada de Cenes de la Vega. Los dos edificios reservados a filas de archivo siguen fuera del mapa. Los puntos representan municipios y las obras del mismo municipio comparten marca. Los Almendrales solo tiene un rótulo regional. El mapa de situación de Andalucía usa la costa simplificada de Natural Earth 1:10m. Gran Canaria y Cartagena de Indias reutilizan los contornos de las fichas. Cartagena corresponde a Colombia. El archivo consultado no identifica una promoción en Murcia.
- **Nosotros.** Los años se calculan desde el primer hito de 1965. Los otros dos recuentos son los proyectos históricos localizables y sus seis zonas. Se mantienen Pelli y Moneo. Las referencias a Pamasa y Antrasa proceden de `TL` y `COS` en `_build/trayectoria.py`.
- **Alcance.** La apertura y el comportamiento de luz de la portada, las fichas de las tres villas, el 3D y los formularios se mantienen como en la base. Se ejecutaron el generador y la comprobación en cada commit.

### Material y decisiones pendientes de la familia

1. Confirmar si se puede precisar la zona de Los Almendrales. Hasta entonces, solo Costa del Sol. Si se quieren fechas de proyecto en lugar del año de cartera, aportar años y significado para Campanario, Museo y Los Almendrales.
2. Aportar retratos con permiso para web de Eduardo Ramos Guerbós, Borja Ramos y Luis Enrique Ramos. Faltan los cargos de Borja y Luis Enrique y la validación de las reseñas breves basadas en los hitos de 1965, 1992 y 2001. Guardar las fotos en `img/equipo/`, escribir el nombre de cada JPEG en `foto` y completar `cargo` y `texto` en ES y EN en [equipo.json](../_build/equipo.json). Cada perfil requiere foto existente y los cuatro textos. Si no hay perfiles completos se omite la sección.
3. Aportar fuentes de las participaciones en cementeras y constructoras, con el nombre de las empresas y el vínculo de la familia. Se han omitido al no constar en las fuentes indicadas. En `docs/` no hay un dossier de Evemarina para contrastar otras noticias.
4. Cotejar los dos titulares de Prensa con los recortes originales. Ambos medios impidieron el acceso automatizado. Se usan titulares abreviados a partir de los enlaces facilitados, con fecha y medio, sin reproducir el cuerpo de las noticias.

### Cómo activar las fichas en preparación

| Proyecto | Carpeta de imágenes | Archivo que activa la ficha y su tarjeta | Ruta generada |
|---|---|---|---|
| El Limonar | `img/limonar/` | `portada.jpg` | `/proyectos/el-limonar/` |
| Casa Chilches · activada en el hito 15 | `img/casa-chilches/` | `anochecer.jpg` | `/proyectos/casa-chilches/` |

Usar JPEG autorizados y sin metadatos de ubicación. Se pueden añadir `exterior-01.jpg`, `exterior-02.jpg`, `interior-01.jpg`, etc., con dos dígitos, y planos `baja.jpg`, `primera.jpg` y `sotano.jpg`. Preparar los textos y descripciones de imagen en [desarrollo.py](../_build/desarrollo.py) sin dirección particular. Publicar la portada solo cuando se haya aprobado el conjunto. Tras ejecutar `python3 _build/build.py && python3 _build/check.py`, revisar también los WebP generados. Sin portada, el generador retira la ficha y sus referencias públicas.


## Hito 13 · Cada planta en su parcela

[Comparar las 72 capturas antes y después en ES y EN](hito-13/README.md) · Base `9a4bff4`

- **Baja.** Se dibujan los mismos triángulos de terreno, césped, caminos, accesos y muros y las mismas instancias de vegetación que en «Casa completa». Se conservan la piscina, los porches y los solados de la sección que ya coincidían en planta. Las tumbonas y la mesa exterior pasan de una vista a otra sin copias. En las villas 4 y 8 el acceso rodado se ve en esta planta.
- **Sótano.** La línea de parcela sirve para situar el corte. Los muros de los dos patios de la Villa 4 y los tres de la Villa 8 siguen la página 3 de sus [planos](planos/). La página 1 de la Villa 5 sitúa el patio tras el ventanal y el umbral del garaje junto a la calle Somontano. El [render de calle](../img/r5-002.webp) confirma la posición del portón. Se muestra el acceso directo con el primer tramo de escalera peatonal. El plano no acota una rampa ni rotula la superficie del patio, así que se ha omitido la pendiente y el patio solo lleva nombre.
- **Primera.** La planta se sitúa sobre la parcela con el registro del hito 12. El jardín, los pavimentos y la piscina se aclaran en conjunto. En baja y primera se dibuja la sección sobre el exterior para que las copas se recorten contra el interior al girar.
- **Encuadre.** La cámara proyecta el contorno, la planta y el espacio que ocupan las copas sobre los dos ejes del lienzo. El margen mínimo observado dentro del lienzo en el encuadre inicial fue de 12,6 px a 360, 13,3 px a 390, 31,9 px a 768 y 24,4 px a 1440. Se mantiene el zoom manual para inspeccionar detalles.

### Comprobaciones del hito 13

- `python3 _build/build.py && python3 _build/check.py` antes de cada commit. Las únicas diferencias en los HTML generados son las versiones de caché de CSS y JS. Sin cambios en los datos comerciales, los controles o los enlaces a imágenes.
- Comparación de los triángulos y las coordenadas del atlas de «Casa completa» con la base, y de las matrices del arbolado. Las once piezas de cada piscina mantienen sus coordenadas entre ambas vistas.
- Chromium 156 con capturas de las 19 páginas a 390, 768 y 1440 px en ambos idiomas. Prueba adicional del visor a 360 × 780, incluida la vista cenital. 148 selecciones por toque o ratón y 20 aperturas de la galería con retorno a la misma estancia. Se probaron también teclado, zoom, compartir, enlace directo, movimiento reducido y respaldo sin WebGL. Cero errores de consola en las pruebas.
- WebKitGTK 2.52.6 mostró el modelo interactivo y Firefox ESR 153.8.0 sin pantalla usó los WebP. Los tamaños móviles se emularon en escritorio.

Lighthouse móvil 12.8.2 sobre la generación local servida con gzip. Las puntuaciones corresponden a la carga de la ficha. El visor se descarga al abrirlo. La última columna suma los recursos comprimidos del visor tras recorrer las cuatro vistas, incluidas las miniaturas.

| Villa | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP | CLS | Visor |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 99 | 100 | 100 | 100 | 2,257 s | 0,00011 | 709 674 B |
| 5 | 99 | 100 | 100 | 100 | 2,031 s | 0,00011 | 701 484 B |
| 8 | 99 | 100 | 100 | 100 | 2,034 s | 0,00011 | 654 270 B |

## Hito 12 · Casa completa

[Comparar las 48 capturas con el dossier](hito-12/README.md) · [Cómo se calcula la luz](../tools/iluminacion/README.md)

Base `80cd3e5`, con el hito 11 integrado. «Casa completa» / «Whole house» abre desde el jardín. La vista cenital muestra el perímetro. Se conserva el valor compartido `planta=-1`. Las tres secciones interiores se preparan al elegirlas y conservan los enlaces a las estancias y a sus imágenes. La transición se omite con movimiento reducido. En la portada y las demás páginas ajenas al visor solo se han actualizado los identificadores de caché de CSS y JS. No hay cambios de datos comerciales.

### Procedencia y precisión

Las coordenadas de planta proceden de las láminas a escala 1:100 de [docs/planos](planos/). La baja fija el origen. Los desplazamientos de la tabla están en puntos de la hoja orientada, con X hacia la derecha y Z hacia abajo. Se ajustan con las esquinas comunes de muros, patios y escaleras. El ajuste de registro solo se aplica al montaje exterior.

| Villa | Páginas del PDF en orden sótano, baja, primera | Sótano a baja | Primera a baja | Plano del jardín |
|---|---|---|---|---|
| 4 | 3, 2, 1 | −15, +18 | 0, 0 | [plan4-14](../img/plan4-14.jpg) |
| 5 | 1, 2, 3 | +14, +27 | +52, +40 | [plan5-14](../img/plan5-14.jpg) |
| 8 | 3, 1, 2, revisión del 21-10-2026 | −78, −16 | −66, +12 | [plan8-14](../img/plan8-14.jpg) |

| Elementos | Referencia que se ha utilizado |
|---|---|
| Losas, muros, retranqueos, ventanas, porches, terrazas, patios de luz y piscina única de cada villa | Perímetros y huecos de las láminas anteriores. Las plantas bajas fijan los vasos y las zonas pavimentadas. Las imágenes 000 y 002 guían el acabado de las coronaciones. |
| Villa 4 | [Jardín](../img/r4-000.webp), [frente](../img/r4-002.webp) y [acceso](../img/r4-004.webp). Pilares claros, canto oscuro corrido, peto blanco con tramos de vidrio, lamas y madera de la entrada. Se trata como opaco el paño del vestidor de la primera. Las dos tumbonas corresponden a la planta baja. |
| Villa 5 | [Jardín](../img/r5-000.webp), [calle](../img/r5-002.webp) y [lateral](../img/r5-004.webp). Volumen inferior en piedra, vidrio en esquina, vuelo oscuro en L, barandillas y carpintería superior. El portón, el muro hacia Somontano y la escalera de tres tramos siguen las láminas 1 y 2. |
| Villa 8 | [Porche](../img/r8-000.webp), [piscina](../img/r8-002.webp) y [acceso](../img/r8-004.webp). Volumen blanco sobre el porche, peto opaco lateral y vidrio frontal, lamas, ciprés y comedor exterior. La baja de la revisión acotada prevalece sobre el plano de jardín para la piscina y las dos tumbonas. |
| Césped, caminos, aparcamiento, muros de piedra, setos y arbolado | Los planos de jardín completan las zonas que quedan fuera de los PDF. La esquina exterior del aparcamiento de la Villa 4 se obtiene prolongando los bordes visibles. Las copas sitúan los ejemplares. Palmeras, olivos, setos y arbustos se interpretan con los exteriores 000, 002, 004 y 014 de cada dossier. Especies, alturas y densidades son orientativas. |
| Luz y materiales | La caliza, el enfoscado, los cantos antracita, la madera, el vidrio, el agua y la cubierta plana se interpretan a partir de los mismos exteriores. La iluminación de tarde es artística. Se precalculan el sol y la oclusión de contacto en un atlas por villa. El shader calcula la respuesta especular y un reflejo aproximado del entorno. |

**Pendiente de contrastar con alzados y levantamiento de parcela.** Los PDF no incluyen secciones verticales acotadas. Para representar las plantas unidas se han tomado como hipótesis 2,95 m del sótano a la baja y 3,22 m de la baja a la primera. Los espesores, remates de cubierta, alturas de huecos, petos y desniveles son interpretaciones visuales. La maqueta es orientativa.

El área del contorno dibujado resulta aproximadamente 680,21 m², 567,55 m² y 411,72 m² para las villas 4, 5 y 8. Las superficies de parcela de la web se mantienen en 680,93 m², 567,32 m² y 419,37 m². En la Villa 8 la diferencia gráfica es del 1,8 %. Se ha respetado el trazado sin deformar las coordenadas para ajustar el área.

### Verificación

- Generación y comprobación antes de cada commit con `python3 _build/build.py && python3 _build/check.py`. El comprobador también verifica la existencia de los tres atlas nuevos.
- Chromium 156 a 390, 768 y 1440 px en español e inglés. Se revisaron las cuatro vistas en cada combinación y las 19 páginas regeneradas. Cero errores de consola en las pruebas. Se verificaron vista cenital, zoom, selección por teclado, vuelta de la galería, enlace compartido y apertura directa de estancia.
- WebKitGTK 2.52.6 mostró las cuatro vistas interactivas. Firefox ESR 153.8.0 sin pantalla utilizó el respaldo estático. Se probaron también las cuatro vistas en Chromium con WebGL desactivado. No se probó Safari en un iPhone físico.
- En una visita ordinaria no se descargan módulos ni texturas del visor antes de pulsar el botón. Un enlace compartido con planta abre directamente el visor. Con 2–4 GB declarados se reducen los polígonos de vegetación, las sombras superpuestas y la resolución máxima. Con ahorro de datos, recursos mínimos o sin WebGL se ofrecen las vistas WebP.

Los pesos proceden de `encodedBodySize` en Chromium con caché vacía y gzip local. El total incluye Three.js, módulos, mapas de luz y miniaturas de las cuatro vistas. Se excluyen las imágenes grandes de la galería. El conjunto de todos los módulos, Three.js, los doce atlas y los doce respaldos de las tres villas ocupa 2,83 MB comprimidos.

| Villa | Al abrir | Tras recorrer las cuatro vistas | Triángulos de Casa completa | Triángulos con 4 GB |
|---|---:|---:|---:|---:|
| 4 | 541 332 B | 707 332 B | 65 350 | 40 787 |
| 5 | 524 219 B | 698 041 B | 64 128 | 42 164 |
| 8 | 495 242 B | 650 506 B | 51 217 | 36 009 |

Lighthouse móvil 12.8.2 en el servidor local, antes de la interacción. El giro se midió por separado en Chromium con ventana de 1440 × 900 y avance continuo por teclado. Solo se contaron fotogramas con llamadas de dibujo WebGL.

| Villa | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP | FPS de Casa completa | FPS de baja |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 98 | 100 | 100 | 100 | 2,33 s | 13,9 | 22,7 |
| 5 | 99 | 100 | 100 | 100 | 2,11 s | 13,2 | 20,7 |
| 8 | 99 | 100 | 100 | 100 | 2,11 s | 14,8 | 23,7 |

**Queda pendiente validar los 50 fps en un portátil medio.** El entorno de prueba carece de GPU física. Chromium utilizó SwiftShader por CPU, con resolución adaptativa de 518 × 247 durante el giro. En reposo se recupera la resolución de detalle y se suspende el dibujo continuo.

## Hito 11 · Visor de las villas 4, 5 y 8

Sobre `a212253`. Se conserva la portada sin control de hora. Se mantienen el plano de las ocho parcelas, los planos de cada villa, las superficies y los datos comerciales.

### Vistas del visor

| Villa | Baja móvil | Conjunto móvil | Baja escritorio | Conjunto escritorio |
|---|---|---|---|---|
| 4 | [390 px](hito-11/v4-390-es-baja.webp) | [390 px](hito-11/v4-390-es-conjunto.webp) | [1440 px](hito-11/v4-1440-es-baja.webp) | [1440 px](hito-11/v4-1440-es-conjunto.webp) |
| 5 | [390 px](hito-11/v5-390-es-baja.webp) | [390 px](hito-11/v5-390-es-conjunto.webp) | [1440 px](hito-11/v5-1440-es-baja.webp) | [1440 px](hito-11/v5-1440-es-conjunto.webp) |
| 8 | [390 px](hito-11/v8-390-es-baja.webp) | [390 px](hito-11/v8-390-es-conjunto.webp) | [1440 px](hito-11/v8-1440-es-baja.webp) | [1440 px](hito-11/v8-1440-es-conjunto.webp) |

- «Conjunto» calculaba la separación a partir del primer campo del diálogo. Tras añadir «Compartir», ese campo era de texto y su valor numérico era `NaN`. La vista quedaba vacía sin emitir errores. Ahora el visor mide la proyección de cada planta y calcula el espacio entre ellas al girar y al cambiar el tamaño de la pantalla. Se han retirado el deslizador de separación y el selector oculto.
- La vista cenital permite leer el plano desde arriba. Se puede desplazar con el dedo o con Mayús y flechas. El zoom sigue el puntero o el centro de la pinza. «Centrar» e Inicio restablecen el encuadre. En la ficha móvil se reserva el espacio de los cuatro accesos desde el primer dibujo.
- Las miniaturas permiten abrir los renders existentes de la planta y volver a la misma cámara. Se mantienen las diez correspondencias de estancias del hito 10. La vista 012 se ofrece para el sótano completo en cada villa. Los baños de las villas 5 y 8 siguen sin asociación individual.
- Las maquetas incorporan tapicerías, textiles, carpintería, encimeras, vidrio, tarima, pavimento, vegetación y agua con reflejos. El mobiliario, la decoración y la luz son ilustrativos. Para los salones de ocio de las villas 4 y 5 se han usado como referencia los renders 012. La iluminación se ha calculado por trazado de rayos y se guarda por planta. [Preparación opcional de las texturas](../tools/iluminacion/README.md).
- El visor se carga al solicitarlo, también desde enlaces compartidos. Se dibuja bajo demanda, se reduce la resolución durante el gesto y se simplifican los materiales si el equipo tarda en dibujar. Sin WebGL, con ahorro de datos o con recursos muy limitados, se pueden ver las cuatro vistas estáticas y abrir los planos. La preferencia de movimiento reducido omite la transición de separación.

### Verificación

- Generación con `python3 _build/build.py` y `python3 _build/check.py` antes de cada commit. El comprobador también revisa las cuatro vistas, la presencia de los mapas de luz y las referencias a la galería.
- Chromium, ES y EN, 390, 768 y 1440 px. Se capturaron las 19 rutas sin errores de consola ni de recursos. En las 18 combinaciones de villa, idioma y ancho se comprobaron píxeles de cada planta, pulsación, teclado, enlaces compartidos y vuelta desde la galería. Se simuló la llamada al menú nativo de compartir. Se probó también la pérdida del contexto gráfico, la ausencia de WebGL y el ahorro de datos.
- WebKitGTK 2.52.6 mostró el modelo interactivo en las tres villas. Firefox ESR 153.8 sin pantalla mostró la alternativa estática. Se comprobó el cambio entre las cuatro vistas en ambos motores. Queda sin medir la experiencia en Safari de iPhone y en un portátil con GPU física.
- Medición local orientativa en Chromium a 1440 px, Villa 5, con renderizado por software SwiftShader. El giro dio 14,6 fps en baja y 13,0 en conjunto. El zoom dio 14,8 y 13,1 fps. El objetivo de 60 fps en hardware con aceleración gráfica sigue pendiente de verificación.

Lighthouse móvil 12.8.2 en servidor local con gzip. Al reservar el espacio de las acciones, el CLS de las tres fichas pasó de 0,138 a menos de 0,001.

| Ficha | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP |
|---|---:|---:|---:|---:|---:|
| Villa 4 | 95 | 100 | 100 | 100 | 2,34 s |
| Villa 5 | 99 | 100 | 100 | 100 | 2,04 s |
| Villa 8 | 98 | 100 | 100 | 100 | 2,04 s |

## Hito 10 · Compartir la visita y recorrer los proyectos

Rama `mejora/hito-10` a partir de `11cb330`. Se mantienen los dormitorios publicados de las villas 4, 5 y 8 (4, 3 y 5 respectivamente), los precios a consultar y el resto de datos comerciales. Todas las páginas se generan con `_build/build.py`. [Capturas comparadas de las 19 rutas](hito-10/README.md).

### Visita de las villas

- **Compartir** en la ficha y el visor conserva el idioma y, tras explorar, la planta y la estancia seleccionadas. Por ejemplo, `?lang=en&planta=1&estancia=1-living-1` abre directamente el salón de la planta baja. Los niveles −1, 0, 1 y 2 representan conjunto, sótano, baja y primera. El comparador recupera la parcela mediante `?lang=es&parcela=5#masterplan`. En móvil se usa la función de compartir del sistema cuando está disponible. En escritorio se copia la URL y, si se deniega el portapapeles, se ofrece el enlace para copiarlo.
- El acceso a WhatsApp de cada villa ofrece información, visita privada y videollamada con el nombre de la villa y un mensaje en el idioma activo. El destinatario es +34 617 44 30 29.
- Tocar, hacer clic o recorrer las estancias con Av Pág y Re Pág permite seleccionar una. «Ver imagen» abre la galería encima de la maqueta. Al cerrar, la cámara, la planta y la estancia siguen en el visor.

### Correspondencia entre planos e imágenes

Se han usado los planos del proyecto, las estancias de `assets/villas/`, los renders y los textos de la galería. El salón, el comedor y la cocina forman un único espacio en cada planta baja. La vista exterior muestra la fachada y la piscina junto a la terraza o porche.

| Estancia | Villa 4 | Villa 5 | Villa 8 |
|---|---|---|---|
| Salón, comedor y cocina de la planta baja | `r4-006.webp` | `r5-006.webp` | `r8-006.webp` |
| Dormitorio principal de la primera planta | `r4-008.webp` | `r5-008.webp` | `r8-008.webp` |
| Exterior de la planta baja | Terraza de 37,75 m² · `r4-000.webp` | Terraza de 37,50 m² · `r5-000.webp` | Porche de 19,80 m² · `r8-000.webp` |
| Baño de la primera planta | 5,40 m² junto al vestidor · `r4-010.webp` | — | — |

En Villa 4 la distribución de la ducha y el lavabo doble permite identificar el baño. Los renders `r5-010` y `r8-010` siguen en sus galerías. Para enlazarlos hace falta confirmar a qué baño corresponden. El resto de las estancias, incluidas las terrazas superiores y los sótanos, queda sin enlace por falta de correspondencia inequívoca.

### Seguimiento de P1 y P2

- **Trayectoria** conserva los nueve hitos. En móvil destacan 1965, Doña Julia y la actualidad. Los otros seis se pueden desplegar, al igual que el archivo tras sus cuatro primeras fotografías. Sin JavaScript se lee todo. La altura inicial a 390 px pasa de 13.174 a 8.308 px en ES y de 13.228 a 8.405 px en EN. Las fotos recuperan el color al entrar en pantalla o al recibir el foco.
- **Fichas históricas** incorporan la ubicación y la navegación anterior y siguiente con nombres y relaciones de enlace. Cuatro reutilizan el mapa de la Costa del Sol. Las Palmas y Cartagena de Indias quedan fuera de su extensión y muestran la ciudad de referencia sobre contornos simplificados de [Natural Earth 1:10m](https://www.naturalearthdata.com/), capas de costa y ciudades. Todos los mapas son locales y las posiciones son orientativas.
- **Doña Julia y Cartagena** mantienen una única precarga de imagen activa por ancho y añaden 15 miniaturas móviles WebP. Las imágenes completas se conservan en el visor. La base actual ya cumplía el objetivo de LCP en este entorno (2,11 s y 2,03 s). Las nuevas medidas se recogen abajo.
- **Edificio Museo** incluye un esquema SVG de los tiempos a pie ya publicados, 2 minutos al Museo Picasso, 3 a la Alcazaba y 5 a la Catedral. El enlace de Soho Boutique identifica el destino tanto en portada como junto al esquema.
- **Campanario** extiende la distribución de seis prestaciones en dos filas de tres a partir de 701 px. En pantallas estrechas se mantiene la lectura en una columna.
- **Ya resuelto en la base y verificado**. A 390 px Contacto ofrece solo las opciones del idioma activo y deja el formulario libre del flotante. Inversión muestra las cuatro pestañas en dos filas. Nosotros abre con `r5-000` e Inversión con `r4-014`. El último proyecto cierra el catálogo a todo el ancho. Datos incluye el título de segundo nivel «Preguntas frecuentes» y alcanza 100 en accesibilidad. Se conservan las salidas y la exclusión de buscadores de la página 404.

### Comprobaciones

Generación y comprobación de las 19 páginas antes de cada commit. Chromium con Playwright a 390, 768 y 1440 px, ES y EN. Las 114 vistas finales no dieron errores de consola, excepciones, respuestas HTTP de error ni desbordamiento horizontal. Se guardan las comparativas a 390 y 1440 px y ejemplos de los controles abiertos.

Se comprobaron las tres villas en las seis combinaciones de ancho e idioma, la selección del comparador, el portapapeles en escritorio, los diez enlaces a imágenes y la vuelta desde la galería. También se probó la pulsación táctil simulada sobre el salón de Villa 5. En móvil se interceptó `navigator.share` para comprobar la URL. No se abrió la hoja nativa en un teléfono físico ni se enviaron mensajes. Se comprobaron las pestañas, el selector de contacto, el foco del archivo, los desplegables, la precarga y la navegación histórica.

### Lighthouse móvil

Lighthouse 12.8.2 con perfil móvil simulado, servidor local con gzip y una medición por ruta. Los resultados son de laboratorio. La página 404 mantiene `noindex` deliberadamente, de ahí su puntuación de SEO.

| Ruta | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP (s) |
|---|---:|---:|---:|---:|---:|
| `/` | 98 | 100 | 100 | 100 | 2,33 |
| `/proyectos/` | 99 | 100 | 100 | 100 | 2,03 |
| `/proyectos/campanario-golf-villas/` | 99 | 100 | 100 | 100 | 2,18 |
| `/proyectos/campanario-golf-villas/villa-4/` | 99 | 100 | 100 | 100 | 2,26 |
| `/proyectos/campanario-golf-villas/villa-5/` | 99 | 100 | 100 | 100 | 2,03 |
| `/proyectos/campanario-golf-villas/villa-8/` | 97 | 100 | 100 | 100 | 2,04 |
| `/proyectos/edificio-museo/` | 98 | 100 | 100 | 100 | 1,97 |
| `/nosotros/` | 100 | 100 | 100 | 100 | 1,58 |
| `/trayectoria/dona-julia-golf-resort/` | 99 | 100 | 100 | 100 | 2,11 |
| `/trayectoria/hoyo-de-esparteros/` | 100 | 100 | 100 | 100 | 1,89 |
| `/trayectoria/edificio-evemarina-las-palmas/` | 99 | 100 | 100 | 100 | 1,95 |
| `/trayectoria/town-center-cartagena-golf/` | 99 | 100 | 100 | 100 | 2,11 |
| `/trayectoria/cortijo-de-mazas/` | 99 | 100 | 100 | 100 | 2,03 |
| `/trayectoria/ciudad-de-la-salud/` | 100 | 100 | 100 | 100 | 1,58 |
| `/trayectoria/` | 98 | 100 | 100 | 100 | 2,33 |
| `/inversores/` | 99 | 100 | 100 | 100 | 2,03 |
| `/contacto/` | 100 | 100 | 100 | 100 | 1,50 |
| `/datos/` | 100 | 100 | 100 | 100 | 1,51 |
| `/404.html` | 99 | 100 | 100 | 66 | 1,81 |

## Hito 9 · Portada y visita en 3D

La portada usa el render exterior original de la Villa 5. El desplazamiento acerca la cámara y cambia la luz sobre ese mismo encuadre. El control manual permite comparar mañana y atardecer. Con movimiento reducido, ahorro de datos, conexión lenta o recursos limitados se conserva la imagen fija. El formulario mantiene sus dos canales de envío.

En las tres fichas, **Explorar en 3D** abre la planta baja. **Conjunto** muestra la relación entre las tres plantas. Se puede ajustar su separación, girar la maqueta, ampliar y consultar cada estancia con el puntero, el dedo o la lista. Con el foco en el dibujo se usan las flechas, +, − e Inicio. Escape cierra el visor. Three.js 0.180.0 se sirve desde `assets/vendor/` solo al abrirlo. Si falta WebGL 2 se ofrece el enlace a los planos.

### Capturas

Cada lámina reúne español a la izquierda e inglés a la derecha. En portada se ven mañana y atardecer. Las filas de cada villa muestran la ficha, el conjunto, el sótano, la baja y la primera.

| Página | Móvil | Tableta | Escritorio |
| --- | --- | --- | --- |
| Portada | [390](hito-9/portada-390.webp) | [768](hito-9/portada-768.webp) | [1440](hito-9/portada-1440.webp) |
| Villa 4 | [390](hito-9/villa-4-390.webp) | [768](hito-9/villa-4-768.webp) | [1440](hito-9/villa-4-1440.webp) |
| Villa 5 | [390](hito-9/villa-5-390.webp) | [768](hito-9/villa-5-768.webp) | [1440](hito-9/villa-5-1440.webp) |
| Villa 8 | [390](hito-9/villa-8-390.webp) | [768](hito-9/villa-8-768.webp) | [1440](hito-9/villa-8-1440.webp) |

### Mediciones

Lighthouse 12.8.2, perfil móvil con red simulada, servidor local con compresión. Las notas corresponden a la carga inicial con el visor cerrado.

| Página | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP |
| --- | ---: | ---: | ---: | ---: | ---: |
| Portada | 97 | 100 | 100 | 100 | 2393 ms |
| Villa 4 | 99 | 100 | 100 | 100 | 2255 ms |
| Villa 5 | 99 | 100 | 100 | 100 | 2039 ms |
| Villa 8 | 99 | 100 | 100 | 100 | 2111 ms |
| Contacto | 100 | 100 | 100 | 100 | 1505 ms |

Chrome 159, WebGL 2 sobre Mesa llvmpipe, sin GPU física. El giro se midió durante 94 intervalos de animación por vista tras el calentamiento. La mediana fue de 60 fps en las doce series. Las medias reflejan las variaciones durante el giro. La maqueta deja de dibujar en reposo y recupera la resolución completa al finalizar la interacción.

| Villa | 390 px emulados · baja / conjunto (fps medios) | 1440 px · baja / conjunto (fps medios) |
| --- | ---: | ---: |
| 4 | 58,1 / 58,8 | 57,6 / 53,7 |
| 5 | 60,0 / 58,8 | 51,3 / 60,0 |
| 8 | 59,4 / 60,0 | 54,2 / 60,0 |

Se revisaron en español e inglés la portada, las tres fichas y el contacto. Chrome 159 a 390, 768 y 1440 px y Firefox 153 ESR a 390 y 1440 px registraron cero errores de consola. Se comprobó también la apertura en WebKitGTK 2.52.6 a los tres anchos. No se probó Safari en un dispositivo físico. En Chromium se verificaron la carga diferida, las rutas de movimiento reducido y móvil modesto, el enlace alternativo sin WebGL, los controles de teclado y tacto y la presencia de las ocho parcelas en el plano original.

### Cómo se interpretan los dibujos

Los vértices de `assets/villas/{4,5,8}.js` se leen sobre la lámina orientada y se convierten de puntos a metros a escala 1:100. Por ejemplo, 6,00 m de piscina en la 8 corresponden a unos 170,08 puntos. Las plantas se alinean en la escalera. La altura de corte de los muros, las carpinterías, el mobiliario y la separación vertical son recursos de visualización. Los PDF aportan plantas acotadas, sin alzados. Las etiquetas de estancias reproducen las áreas impresas. En la piscina se mantiene la cifra comercial, incluso cuando difiere del rectángulo acotado.

### Contraste con los planos acotados

Los [tres PDF originales](planos/) contienen tres láminas por villa. Se conservan todas las cifras comerciales de `VILLAS` en `_build/build.py`, los planos ya publicados y el comparador. Las medidas de la maqueta proceden de estas láminas. No sustituyen la ficha de venta.

| Villa | Dormitorios en la web | Lectura de las láminas | Para confirmar con la familia |
| --- | ---: | --- | --- |
| [4](planos/VILLA%204%20PLANOS%20REALES%20ACOTADOS.pdf) | 4 | Tres camas dobles en primera y una en la estancia de 12,35 m² del sótano ampliado. En baja se dibuja una mesa de trabajo en 7,75 m². | El recuento encaja si se incluye el dormitorio del sótano. La sala de 77,45 m² incluye una cocina. |
| [5](planos/VILLA%205%20PLANOS%20REALES%20ACOTADOS.pdf) | 4 | Tres dormitorios amueblados en primera. En baja se dibuja una mesa en 8,00 m². En el sótano ampliado hay una estancia de 18,10 m² sin uso rotulado y una sala de 52,05 m² con cocina. | Identificar qué estancia se computa como cuarto dormitorio. En el modelo la de 18,10 m² se identifica como estancia. |
| [8](planos/VILLA%208%20PLANOS%20REALES%20ACOTADOS.pdf) | 4 | **21-10-2026. Cinco dormitorios rotulados**. En primera hay tres (9,55, 9,30 y 19,00 m²) y en el sótano ampliado otros dos (9,60 m² cada uno), además de pasillo, salón, cocina y comedor (30,90 m²), baño, lavadero y cuarto de máquinas. El despacho de 8,60 m² está en baja. | Confirmar si la distribución de la tercera lámina se ofrece de serie o como variante y qué cómputo comercial corresponde. |

### Superficies en m²

| Villa | Web · construido / sótano / total construido | Suma de rótulos interiores del plano · sótano / baja / primera | Web · terrazas / cubierta | Rótulos exteriores del plano · baja / primera | Piscina web / rectángulo del plano |
| --- | --- | --- | --- | --- | --- |
| 4 | 347,64 / 157,82 / 529,56 | 126,00 / 88,45 / 67,10 | 121,35 / 47,40 | 3,90 + 37,75 / 5,00 + 57,60 | 18,73 / ≈18,75 |
| 5 | 372,15 / 174,96 / 525,97 | 143,45 / 85,60 / 76,35 | 106,20 / 44,97 | 37,50 / 10,35 + 37,55 | 18,75 / ≈18,75 |
| 8 | 254,40 / 92,05 / 362,70 | 62,50 / 63,25 / 58,40 | 79,65 / 24,06 | 3,60 + 19,80 / 27,15 | 13,62 / **15,00** |

- Se suman solo los rótulos interiores de cada planta, incluidas las escaleras cuando tienen cifra propia y el garaje en la 5. Los patios se cuentan aparte (4, de 5,50 y 6,65 m², y 8, de 1,80, 2,70 y 3,05 m²). Las láminas carecen de cuadro de superficies construidas y de desglose completo de terrazas cubiertas, descubiertas y porches. La diferencia entre estos subtotales y las fichas no equivale a un error de superficie.
- La plaza doble de la 5 figura como garaje de 48,65 m² en el sótano. La ficha recoge 43,16 m² de aparcamiento. Confirmar perímetros y criterio de cómputo. Las parcelas (680,93 / 567,32 / 419,37) y los aparcamientos de 4 y 8 (94,30 / 39,62) carecen de un total directamente cotejable en estas láminas.
- El vaso de la 8 está acotado a 6,00 × 2,50 m. El rectángulo supera en 1,38 m² la cifra publicada. Confirmar si se descuenta la escalera o se mide otra superficie. En 4 y 5 se estima el rectángulo a escala (≈7,50 × 2,50 m). Son referencias geométricas, sin descontar peldaños.


## Estado al cierre del hito 8

**Hito 8 de 8 completado.** Las ocho ramas están listas para revisión. La primera se creó sobre `main` y las siguientes se encadenaron para que cada PR muestre solo su hito. No se ha modificado la rama de publicación.

## Recorrido de revisión del hito 8

[Ver la luz sobre la maqueta de la Villa 5](../img/revision/dia-en-campanario.webp). Esta secuencia de 4,56 segundos reúne 51 capturas del control de luz a 1440 px y solo se carga al abrir el enlace. En la web, la escena y las sombras se calculan en tiempo real.

[De la parcela a la consulta en la Villa 5](../img/revision/consulta-villa-5.webp). Las dos filas muestran el plano, el salón, la planta baja y el formulario en español e inglés a 390 px.

Las [viviendas, la portada y el contacto](../img/revision/capturas-proyectos.webp) y la [trayectoria, la inversión y las páginas de consulta](../img/revision/capturas-trayectoria.webp) se muestran a 390, 768 y 1440 px. Cada lámina coloca el español y el inglés uno al lado del otro. Las imágenes de esta sección recogen la versión final. Las de cada hito documentan ese punto del trabajo.

| Dónde probarlo | Qué hacer |
|:--|:--|
| Inicio | Recorrer el día sobre la maqueta de la Villa 5 al desplazarse o mover el control de luz. El carrusel sigue en la fotografía de Campanario. |
| Proyectos | Cambiar de filtro, abrir una tarjeta y volver. La fotografía acompaña el cambio de página cuando el navegador admite la transición. |
| Campanario | Seleccionar una de las ocho parcelas. La lista y la tabla siguen la selección. Las fichas disponibles son las de las villas 4, 5 y 8. |
| Ficha de villa | Recorrer las estancias, cambiar de planta y ampliar los planos. En móvil se puede consultar por WhatsApp desde la barra inferior. |
| Trayectoria | Elegir un año y seguir leyendo hasta el archivo. En móvil la historia avanza en vertical. Las fotografías recuperan el color durante la lectura. |
| Inicio e Inversión | Filtrar el mapa y elegir un proyecto, abrir su ficha y volver al mismo punto de la costa. |
| Nosotros y Contacto | Comparar el dibujo con la infografía. Abrir la consulta de suelo y comprobar el motivo seleccionado. |

El puntero, los botones, la entrada de palabras y los recuentos responden a la configuración de movimiento del equipo. Se pueden consultar las viviendas y sus planos sin WebGL. La web sigue siendo estática y utiliza JavaScript, CSS y WebGL propios, sin nuevas dependencias de publicación.

### Orden de revisión

[Auditoría #4](https://github.com/nanute-r/somar-web/pull/4) · [Base técnica #5](https://github.com/nanute-r/somar-web/pull/5) · [Transiciones #6](https://github.com/nanute-r/somar-web/pull/6) · [Portada 3D #7](https://github.com/nanute-r/somar-web/pull/7) · [Campanario y villas #8](https://github.com/nanute-r/somar-web/pull/8) · [Trayectoria y mapa #9](https://github.com/nanute-r/somar-web/pull/9) · [Páginas corporativas #10](https://github.com/nanute-r/somar-web/pull/10) · [Pulido y comprobaciones](https://github.com/nanute-r/somar-web/tree/mejora/hito-8)

Para integrar las ramas, empezar por la PR #4 y conservar los commits mediante una fusión. Tras cada fusión, cambiar la base de la siguiente PR a `main`, revisar que solo muestre su hito y repetir el proceso. Mantener la rama de origen hasta que la siguiente PR apunte a `main`. Evitar `squash` y `rebase` para que GitHub reconozca el historial compartido.

## Criterios y decisiones del proyecto

Rige [AGENTS.md](../AGENTS.md). Se aplica el umbral más exigente de los dos documentos para las páginas públicas. Rendimiento ≥ 90, accesibilidad y buenas prácticas ≥ 95, SEO 100, LCP inferior a 2,5 s. La 404 debe conservar `noindex`.

## Preguntas para la familia

- ¿Está activado FormSubmit y llegan las solicitudes a info@gruposomarproperties.com? Solo el titular puede confirmar la recepción. Las pruebas del formulario usan respuestas simuladas para evitar consultas de prueba a la familia.
- ¿Existe un modelo arquitectónico aprobado para publicación? Mientras tanto se usa una maqueta interpretativa de los planos y renders del repositorio, identificada como tal. Se mantienen los estados publicados sin deducir reservas.
- Si se desea recuperar la referencia urbanística de la antigua ficha de Edificio Museo, ¿qué documento municipal podemos citar? La ficha actual se centra en la ubicación, los apartamentos y la gestión de Soho Boutique Hotels. Se ha omitido la afirmación sobre una posible revalorización.
- ¿Cómo distingue el dossier comercial «Construido» de «Total construido»? La Villa 5 encabeza la primera fila y la Villa 4 la segunda. Se han conservado las dos medidas y se ha evitado un superlativo ambiguo en la tarjeta y la ficha.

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

## Hito 8 · Revisión final

### Detalles de lectura e interacción

- La entrada del titular mantiene el orden de las palabras al pasar a cursiva. El puntero nativo se acompaña de un aro discreto sobre fotografías enlazadas. Solo los botones de escritorio que apuntan a una página se desplazan unos píxeles. No se altera la zona de pulsación en pantallas táctiles.
- Los recuentos usan la cifra que ya figura en la página. La animación temporal queda fuera del nombre accesible. El año de fundación permanece fijo. Se probaron el movimiento reducido, los colores forzados y el cambio de preferencia con la página abierta. Se comprobó el atajo para saltar al contenido en 38 visitas con alto contraste, con foco visible en 114 controles de teclado.
- El catálogo conserva sus filtros y el orden aprobado. «Próximo proyecto» se cierra con un dibujo original. En caso de enlace roto se puede volver a Inicio, abrir Proyectos o acceder a Campanario desde una perspectiva de la fachada. [Catálogo y 404](../img/revision/enlaces.webp).
- Se revisaron los textos en español e inglés, los botones y las descripciones de imágenes. Se probaron 268 combinaciones de ancho e idioma en las cabeceras y 280 en el catálogo. Las 24 superficies originales mantienen el valor y la precisión, con coma decimal en español y punto en inglés. En la Villa 5 se identifica el sótano con luz natural y el garaje para dos coches. Así se distinguen los atributos de la vivienda de las dos superficies construidas.
- El acceso flotante a WhatsApp se aparta si va a cubrir texto o controles y se puede alcanzar con el teclado. En 4.248 posiciones de 320 a 1440 px, el botón se apartó 280 veces. Sin JavaScript el enlace aparece antes del pie. La barra de las villas se mantiene fija en móvil.
- El selector de idioma y el menú se generan a partir de `assets/navigation.js`, integrado en el HTML para que funcionen incluso si falla la descarga del resto de scripts. Con JavaScript desactivado se mantienen las fichas, los enlaces a los planos y el contacto directo. La página evita ofrecer un envío AJAX que en ese caso sería imposible.
- El visor devuelve el foco al cerrar, en el mismo gesto. Antes, un evento diferido podía devolverlo a la foto después de pasar a los planos. Se verificaron 72 secuencias rápidas en Chrome, 72 en Firefox y 24 en WebKitGTK, entre las tres viviendas y ambos idiomas.
- El plano interactivo reserva la máxima calidad para el final de la selección. Al mover el puntero entre viviendas se evitan dibujos de alta resolución que quedarían inmediatamente obsoletos.

### Balance de los 28 hallazgos iniciales

| Prioridad | Resultado de la revisión | Hitos |
|:--|:--|:--|
| 5 de confianza y funcionamiento | Envío por email condicionado a una confirmación explícita, dos vías de contacto en una fila, municipios separados, cronología revisada y cierre de Edificio Museo centrado en la gestión. | 2, 6 y 7 |
| 15 de acceso y lectura | Menú y mapa por teclado, filtros coherentes, botón de contacto sin solapes, fotos de portada prioritarias, tabla de villas adaptable, parcelas enlazadas, planos ampliables y galería por gestos. Se corrigieron también la jerarquía de Datos, las opciones de Inversión y el idioma del formulario. | 2, 5, 6, 7 y 8 |
| 8 de diseño | Portada y catálogo diferenciados, seis prestaciones en dos filas en escritorio, cronología con imágenes, archivo en color al leer, cabeceras propias para Nosotros e Inversión, Datos agrupados y 404 con rutas de salida. | 4, 5, 6, 7 y 8 |

La página de Trayectoria en español a 390 px pasa de 11.255 a 13.174 px al incluir imágenes para los nueve hitos. Se optó por conservar el tamaño de lectura y dar acceso directo al archivo desde la cabecera. El usuario controla el desplazamiento y puede saltarse el recorrido.

### Comprobaciones

- Se comprobaron 312 capturas de las 19 rutas en español e inglés. En 390, 768 y 1440 px se revisaron 114 encuadres, 114 páginas completas y seis vistas al atardecer. La pasada a 1280 px añadió otras 78 capturas. Los espacios detrás de las secciones fijas en una captura de página completa corresponden al recorrido del sol y a la cronología. Se revisaron también en movimiento.
- En las 16 rutas que abren con una imagen se ensayaron 32 visitas con caché vacía, una por idioma en Chrome a 390 px y densidad 2×. Con 1,6 Mb/s de bajada y 150 ms de latencia, cada imagen principal se solicitó una sola vez y coincidió con la precarga. La de mayor tamaño pesó 65,9 kB. En Inicio y Campanario se midió que el código 3D se solicitaba después de recibir la imagen correspondiente. Este ensayo comprueba el orden de las peticiones y se suma a Lighthouse.
- Se hicieron 18 recorridos completos desde Inicio hasta Contacto, uno por villa disponible, ancho e idioma. En cada caso se verificaron el teléfono, el texto de la petición de dossier, los tres enlaces para visitar la vivienda y la selección de la villa en el formulario. No se enviaron mensajes ni se hicieron peticiones a servicios externos.
- Las 301 comprobaciones de idioma incluyeron 12 viajes reales de vuelta desde la caché de navegación y bloqueo de almacenamiento local. Se comprobaron los títulos de las pestañas, los nombres accesibles, las opciones y los enlaces de consulta. La 404 se probó desde una ruta profunda con respuesta HTTP 404, tanto en la raíz del dominio como bajo `/somar-web/`.
- El verificador comprueba los títulos, las descripciones, las URL canónicas, Open Graph, el mapa del sitio, robots y los recursos de las imágenes. Se verificaron 15 alteraciones en memoria. En las pruebas locales de Schema.org se contrastaron 177 objetos y 560 propiedades con el vocabulario, las jerarquías de tipos y los valores admitidos. No se enviaron páginas sin publicar a validadores externos.
- Chrome 159, Firefox ESR 153.8 y WebKitGTK 2.52.6 en Linux. Se probaron los tres anchos en ambos idiomas, incluidos 38 encuadres adicionales a 390 × 844 en una ventana de WebKit sin barras. Consola sin errores en los recorridos. Axe no detectó infracciones en 114 vistas ni en 138 comprobaciones adicionales del visor, los planos, la lista, el mapa, la cronología y las páginas corporativas. Se comprobó la navegación en 114 vistas con los scripts externos bloqueados. Otras 114 pruebas cubrieron la lectura de las 19 páginas, con JavaScript desactivado y con los archivos externos bloqueados, en los tres anchos. Quedan por contrastar Safari en un dispositivo Apple y el rendimiento en teléfonos y portátiles físicos.
- Se partió de una copia sin HTML ni imágenes derivadas y se ejecutó el generador dos veces. Los 19 HTML, `sitemap.xml` y `llms.txt` coinciden byte por byte con la entrega. De los 295 WebP regenerados, 76 imágenes heredadas de `main` presentan otra compresión con la misma resolución y encuadre. Se conservaron los archivos aprobados. Los tamaños indicados en el HTML y los recursos de todas las páginas se verificaron también en una copia limpia.
- El sitio se mantiene en HTML estático. Las capturas son material de revisión y no se solicitan al visitar la web. Para reconstruir se ejecuta `python3 _build/build.py && python3 _build/check.py` desde la raíz con Python y Pillow. Para revisar la rama completa en local se sirve la misma carpeta con `python3 -m http.server 8765`.

### Comparativas

Las imágenes superiores corresponden al estado inicial. Las inferiores son las del cierre del hito 8. A la izquierda se ven los 1440 px y a la derecha los 390 px.

[Inicio](../img/revision/antes-despues-inicio.webp) · [Campanario Golf Villas](../img/revision/antes-despues-campanario.webp) · [Villa 5](../img/revision/antes-despues-villa-5.webp) · [Edificio Museo](../img/revision/antes-despues-museo.webp)

### Pruebas de movimiento

Se midieron los fotogramas entregados por el hilo de renderizado en Chrome 159 con Mesa llvmpipe. Cada valor de las dos primeras filas es la mediana de seis recorridos de 2,5 s, tres en cada sentido. Entre paréntesis figura el intervalo observado. El mapa y el visor se midieron con el reloj de animación del navegador.

| Prueba en fps | 390 px | 768 px | 1440 px |
|:--|--:|--:|--:|
| Luz sobre la Villa 5 | 59,4 (56,1–59,8) | 52,0 (47,6–59,0) | 56,2 (45,6–59,4) |
| Selección de parcelas | 60,1 (59,3–60,8) | 59,5 (59,3–60,7) | 59,3 (57,8–60,7) |
| Cámara del mapa | 58,3 | 59,3 | 58,5 |
| Recorrido por ocho imágenes | 58,6 | 60,0 | 59,3 |

Prueba adicional con densidad 3×. Intervalo de ida y vuelta en dos recorridos de 3,8 s. La resolución interna se limita durante el movimiento. Al detenerse se dibuja la imagen de detalle y se para el renderizado.

| Prueba a 3× en fps | 390 px | 768 px | 1440 px |
|:--|--:|--:|--:|
| Luz | 59,6–60,0 | 49,6–56,4 | 56,0–58,2 |
| Parcelas | 54,6–55,1 | 53,4–54,3 | 49,0–54,4 |

El ordenador de pruebas utiliza renderizado por software en Linux. Las anchuras y densidades simulan ventanas y pantallas. Estas cifras no certifican la tasa en un portátil físico o un teléfono real.

### Ventanas de portátil

Otras 24 pruebas con seis recorridos de 2,5 s por escena y tamaño. Cada celda recoge la mediana y, entre paréntesis, los extremos. El navegador y el renderizador por software son los mismos que en la prueba anterior.

| Prueba en fps | 1280 × 800 | 1366 × 768 |
|:--|--:|--:|
| Luz | 58,3 (55,9–60,3) | 58,0 (56,2–58,9) |
| Parcelas | 60,2 (54,5–60,6) | 59,9 (58,5–60,5) |

La luz quedó cerca del objetivo de 60 fps en las ventanas de portátil, con variaciones entre recorridos. En escritorio de 1440 px el primer recorrido llegó a 45,6 fps. A 390 px se superaron los 30 fps en todos los recorridos medidos. Queda por confirmar la cadencia en equipos con GPU física.

### Lighthouse móvil y desplazamiento

**76 mediciones de Lighthouse móvil** en las 19 páginas, tres pasadas por ruta en inglés y una en español. Las 18 páginas indexables obtuvieron 98–100 en rendimiento para la mediana en inglés y 98–100 en el pase en español. En sus 72 mediciones se registraron 100 en accesibilidad, 100 en buenas prácticas y 100 en SEO. La 404 conserva `noindex` y se muestra aparte en las tablas con 66 en SEO.

El mayor LCP de partida fue de 3,38 s. La mayor mediana final en inglés fue de 2,255 s. En las 72 pruebas de páginas indexables, los máximos observados fueron 1,66 s para la primera pintura con contenido, 2,26 s para el LCP y 0,00041 para el CLS.

En Campanario, las tres pasadas en inglés dieron 92 / 99 / 99 en rendimiento, con tiempos totales de bloqueo de 295 / 48 / 0 ms, respectivamente. La primera pasó el umbral de 90 de `AGENTS.md` y quedó por debajo del objetivo adicional de 95. La última columna de la comparativa muestra las tres puntuaciones de cada página.

Antes y después de los ocho hitos con el navegador en inglés. La primera cifra corresponde a la auditoría inicial. La segunda es la mediana de tres pasadas móviles por página. Si la puntuación coincide se muestra una sola vez. La 404 conserva `noindex`.

| Página | Rend. | Acces. | Prácticas | SEO | LCP (s) | CLS final | Tres pasadas EN |
|:--|--:|--:|--:|--:|--:|--:|--:|
| Inicio | 100 → 98 | 96 → 100 | 100 | 100 | 1,88 → 2,25 | 0,000 | 98 / 98 / 98 |
| Proyectos | 100 → 99 | 100 | 100 | 100 | 1,74 → 2,03 | 0,000 | 99 / 99 / 99 |
| Campanario Golf Villas | 99 | 100 | 100 | 100 | 2,03 → 2,18 | <0,001 | 92 / 99 / 99 |
| Villa 4 | 94 → 99 | 100 | 100 | 100 | 3,15 → 2,18 | <0,001 | 99 / 98 / 99 |
| Villa 5 | 96 → 99 | 100 | 100 | 100 | 2,70 → 2,03 | <0,001 | 99 / 99 / 99 |
| Villa 8 | 96 → 99 | 100 | 100 | 100 | 2,86 → 2,04 | <0,001 | 99 / 99 / 99 |
| Edificio Museo | 99 | 100 | 100 | 100 | 1,81 → 1,96 | <0,001 | 99 / 100 / 99 |
| Nosotros | 100 | 100 | 100 | 100 | 1,89 → 1,81 | <0,001 | 99 / 100 / 100 |
| Doña Julia | 91 → 99 | 100 | 100 | 100 | 3,38 → 2,11 | <0,001 | 99 / 99 / 99 |
| Hoyo de Esparteros | 99 → 100 | 100 | 100 | 100 | 1,95 → 1,81 | <0,001 | 100 / 100 / 100 |
| Edificio Evemarina | 100 | 100 | 100 | 100 | 1,88 → 1,88 | <0,001 | 100 / 100 / 100 |
| Cartagena Golf | 95 → 99 | 100 | 100 | 100 | 3,00 → 2,03 | <0,001 | 99 / 99 / 99 |
| Cortijo de Mazas | 99 | 100 | 100 | 100 | 2,25 → 2,03 | <0,001 | 99 / 99 / 99 |
| Ciudad de la Salud | 100 | 100 | 100 | 100 | 1,36 → 1,51 | <0,001 | 100 / 99 / 100 |
| Trayectoria | 100 → 99 | 100 | 100 | 100 | 1,36 → 2,10 | <0,001 | 99 / 99 / 95 |
| Inversión | 99 | 97 → 100 | 100 | 100 | 1,95 → 2,03 | <0,001 | 99 / 99 / 99 |
| Contacto | 100 | 100 | 100 | 100 | 1,36 → 1,51 | 0,000 | 100 / 100 / 100 |
| Datos | 100 | 98 → 100 | 100 | 100 | 1,36 → 1,51 | 0,000 | 100 / 100 / 100 |
| 404 · noindex | 100 → 99 | 100 | 100 | 63 → 66 | 1,36 → 1,80 | 0,007 | 99 / 99 / 99 |

### Versión en español y fluidez de ambas versiones

Comprobación adicional de Lighthouse con el navegador en español. Los fotogramas por segundo de las últimas cuatro columnas corresponden al desplazamiento de la página. El rendimiento del modelo 3D se mide por separado.

| Página | Rend. ES | Acces. ES | Prácticas ES | SEO ES | LCP ES (s) | FPS ES 390 | FPS ES 1440 | FPS EN 390 | FPS EN 1440 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Inicio | 98 | 100 | 100 | 100 | 2,25 | 57,8 | 54,5 | 57,2 | 58,4 |
| Proyectos | 99 | 100 | 100 | 100 | 2,03 | 58,9 | 55,6 | 53,9 | 60 |
| Campanario Golf Villas | 99 | 100 | 100 | 100 | 2,18 | 58,9 | 60 | 60 | 60 |
| Villa 4 | 99 | 100 | 100 | 100 | 2,18 | 57,8 | 60 | 60 | 58,3 |
| Villa 5 | 99 | 100 | 100 | 100 | 2,03 | 58,9 | 59,5 | 60 | 60 |
| Villa 8 | 99 | 100 | 100 | 100 | 2,04 | 58,4 | 57,8 | 59,5 | 60 |
| Edificio Museo | 99 | 100 | 100 | 100 | 1,96 | 57,8 | 58,9 | 60 | 58,9 |
| Nosotros | 99 | 100 | 100 | 100 | 1,81 | 60 | 60 | 60 | 60 |
| Doña Julia | 99 | 100 | 100 | 100 | 2,11 | 58,4 | 58,9 | 60 | 60 |
| Hoyo de Esparteros | 100 | 100 | 100 | 100 | 1,88 | 59,5 | 58,9 | 60 | 59,5 |
| Edificio Evemarina | 100 | 100 | 100 | 100 | 1,89 | 59,5 | 57,2 | 60 | 60 |
| Cartagena Golf | 99 | 100 | 100 | 100 | 2,10 | 60 | 60 | 60 | 60 |
| Cortijo de Mazas | 99 | 100 | 100 | 100 | 2,03 | 60 | 56,1 | 60 | 60 |
| Ciudad de la Salud | 100 | 100 | 100 | 100 | 1,51 | 60 | 60 | 60 | 60 |
| Trayectoria | 99 | 100 | 100 | 100 | 2,11 | 60 | 51,2 | 60 | 50,6 |
| Inversión | 99 | 100 | 100 | 100 | 2,10 | 60 | 59,5 | 59,5 | 58,9 |
| Contacto | 100 | 100 | 100 | 100 | 1,51 | 60 | 58,4 | 60 | 60 |
| Datos | 100 | 100 | 100 | 100 | 1,50 | 60 | 56,7 | 60 | 59,5 |
| 404 · noindex | 99 | 100 | 100 | 66 | 1,80 | 57,8 | 60 | 60 | 58,9 |
