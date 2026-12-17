# Los Almendrales · Fase 2

Montes de Málaga · Imágenes conceptuales

## Vistas de la web

Capturas de Chromium a 390 × 844 y 1440 × 900 px. En la primera fila se muestra la ficha hasta el pie de página.

| Vista | 390 ES | 390 EN | 1440 ES | 1440 EN |
| --- | --- | --- | --- | --- |
| Ficha completa | [390 ES](ficha-390-es.jpg) | [390 EN](ficha-390-en.jpg) | [1440 ES](ficha-1440-es.jpg) | [1440 EN](ficha-1440-en.jpg) |
| Casa completa | [390 ES](casa-390-es.jpg) | [390 EN](casa-390-en.jpg) | [1440 ES](casa-1440-es.jpg) | [1440 EN](casa-1440-en.jpg) |
| Sótano | [390 ES](sotano-390-es.jpg) | [390 EN](sotano-390-en.jpg) | [1440 ES](sotano-1440-es.jpg) | [1440 EN](sotano-1440-en.jpg) |
| Planta baja | [390 ES](baja-390-es.jpg) | [390 EN](baja-390-en.jpg) | [1440 ES](baja-1440-es.jpg) | [1440 EN](baja-1440-en.jpg) |
| Planta alta | [390 ES](alta-390-es.jpg) | [390 EN](alta-390-en.jpg) | [1440 ES](alta-1440-es.jpg) | [1440 EN](alta-1440-en.jpg) |

## Imágenes del proyecto

| Exteriores | Interiores y planos |
| --- | --- |
| [Vista aérea](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/aerea.jpg) · [Colinas al atardecer](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/horizonte.jpg) | [Salón](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/salon.jpg) |
| [Llegada por el camino](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/acceso.jpg) · [Terraza y piscina](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/piscina.jpg) | [Cocina y comedor](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/cocina.jpg) |
| [Porche al anochecer](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/porche.jpg) · [Fachada sur](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/noche.jpg) | [Dormitorio principal](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/dormitorio.jpg) |
| [Pista de pádel](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/padel.jpg) | [Implantación](https://github.com/nanute-r/somar-web/blob/378f30d99dce3a87eb2b4d33dd2d9df2c0b056f1/img/almendrales/implantacion.jpg) |

## Escena y referencias

Las diez imágenes se renderizaron en Blender Cycles a 2560 × 1582 px. Los huecos de las tres estancias dan al mismo modelo de la ladera que se ve en los exteriores. La terraza se iluminó con el sol del 15 de octubre a las 18:05, hora local. La vista del porche corresponde al anochecer.

La pista mide 10 × 20 m. Las líneas de saque quedan a 6,95 m de la red, con una línea central en cada campo. El vidrio cubre los fondos y los primeros 2 m de los laterales. El resto del cerramiento es de malla metálica.

El relieve y la visibilidad conservan las limitaciones del [estudio de implantación](../FASE1.md). Se usó SRTM GL1 para las lomas. La vegetación y los bancales lejanos son interpretativos. La posible franja de mar hacia el sur y el sur-suroeste requiere confirmación desde la finca. No se dispone de fotos de campo ni de topografía de detalle.

## Comprobaciones locales

| Lighthouse móvil | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP | CLS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 12.8.2 | 98 | 100 | 100 | 100 | 2,18 s | 0,000 |

Perfil móvil simulado en Chromium, ficha local servida con gzip, antes de pulsar «Explorar en 3D». El rendimiento en producción puede variar con la red y el dispositivo.

El visor descarga un único GLB al abrirlo. La versión de escritorio ocupa 7,53 MB y la móvil 3,42 MB. Sin WebGL se muestran el render aéreo y las tres plantas comerciales.
