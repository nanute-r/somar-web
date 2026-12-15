# Hito 15 · Casa Chilches

Capturas de Chromium a 390 × 844 y 1440 × 900. Las vistas de página completa se extienden hasta el pie. Se revisaron también las dos versiones a 768 × 1024. La captura del mapa muestra el recuadro de Andalucía con el municipio seleccionado.

| Página o detalle | 390 ES | 390 EN | 1440 ES | 1440 EN |
|---|---|---|---|---|
| Casa Chilches | [ES · 390](chilches-390-es.webp) | [EN · 390](chilches-390-en.webp) | [ES · 1440](chilches-1440-es.webp) | [EN · 1440](chilches-1440-en.webp) |
| Portada | [ES · 390](inicio-390-es.webp) | [EN · 390](inicio-390-en.webp) | [ES · 1440](inicio-1440-es.webp) | [EN · 1440](inicio-1440-en.webp) |
| Proyectos | [ES · 390](proyectos-390-es.webp) | [EN · 390](proyectos-390-en.webp) | [ES · 1440](proyectos-1440-es.webp) | [EN · 1440](proyectos-1440-en.webp) |
| Trayectoria | [ES · 390](trayectoria-390-es.webp) | [EN · 390](trayectoria-390-en.webp) | [ES · 1440](trayectoria-1440-es.webp) | [EN · 1440](trayectoria-1440-en.webp) |
| Inversión | [ES · 390](inversores-390-es.webp) | [EN · 390](inversores-390-en.webp) | [ES · 1440](inversores-1440-es.webp) | [EN · 1440](inversores-1440-en.webp) |
| Datos | [ES · 390](datos-390-es.webp) | [EN · 390](datos-390-en.webp) | [ES · 1440](datos-1440-es.webp) | [EN · 1440](datos-1440-en.webp) |
| Casa completa | [ES · 390](casa-390-es.webp) | [EN · 390](casa-390-en.webp) | [ES · 1440](casa-1440-es.webp) | [EN · 1440](casa-1440-en.webp) |
| Planta baja | [ES · 390](baja-390-es.webp) | [EN · 390](baja-390-en.webp) | [ES · 1440](baja-1440-es.webp) | [EN · 1440](baja-1440-en.webp) |
| Planta alta | [ES · 390](alta-390-es.webp) | [EN · 390](alta-390-en.webp) | [ES · 1440](alta-1440-es.webp) | [EN · 1440](alta-1440-en.webp) |
| Galería principal | [ES · 390](concept-390-es.webp) | [EN · 390](concept-390-en.webp) | [ES · 1440](concept-1440-es.webp) | [EN · 1440](concept-1440-en.webp) |
| Serie Maqueta | [ES · 390](maqueta-390-es.webp) | [EN · 390](maqueta-390-en.webp) | [ES · 1440](maqueta-1440-es.webp) | [EN · 1440](maqueta-1440-en.webp) |
| Plano ampliable | [ES · 390](plano-390-es.webp) | [EN · 390](plano-390-en.webp) | [ES · 1440](plano-1440-es.webp) | [EN · 1440](plano-1440-en.webp) |
| Referencia municipal | [ES · 390](mapa-390-es.webp) | [EN · 390](mapa-390-en.webp) | [ES · 1440](mapa-1440-es.webp) | [EN · 1440](mapa-1440-en.webp) |

## Lighthouse móvil

Lighthouse 12.8.2 en Chromium 156, servidor local con gzip y perfil móvil simulado. Última medición de cada URL sin parámetros, antes de abrir el visor. El rendimiento en producción depende del dispositivo y la conexión.

| Página | Rendimiento | Accesibilidad | Buenas prácticas | SEO | LCP | CLS |
|---|---:|---:|---:|---:|---:|---:|
| Casa Chilches | 99 | 100 | 100 | 100 | 2,11 s | 0,0213 |
| Portada | 97 | 100 | 100 | 100 | 2,48 s | 0,0008 |

## Visor en movimiento

| Ancho | Modelo | Casa completa | Planta baja | Planta alta |
|---|---|---:|---:|---:|
| 390 px | Móvil · 2,82 MB | 60,0 fps | 60,0 fps | 60,0 fps |
| 1440 px | Escritorio · 7,52 MB | 60,0 fps | 58,8 fps | 59,4 fps |

Giro sostenido mediante flechas de teclado en Chromium con SwiftShader. Se contaron los fotogramas con llamadas de dibujo WebGL durante 100 ciclos, tras 12 de calentamiento. Las cifras corresponden al modo adaptativo durante el gesto. Si el equipo pierde fluidez, usa una malla simplificada derivada del mismo GLB y reduce la resolución. Al parar vuelve a los materiales y las sombras completos. En reposo no hay un bucle continuo. La prueba utiliza renderizado por software y tamaños de pantalla simulados. No mide un teléfono físico ni el coste inicial de decodificación.

## Comprobaciones de uso

- Una copia limpia sin los documentos de referencia regeneró los mismos archivos y superó la comprobación del proyecto.
- 21 páginas, tres anchos y dos idiomas. Cero errores de consola, respuestas HTTP de error o desbordamientos horizontales en el recorrido local.
- Cero peticiones del GLB o sus dependencias antes del clic, incluso desde un enlace compartido. Se verificaron las dos versiones del modelo, incluida la móvil en una ventana de 1440 px con 2 GB de memoria simulada.
- Probados el giro, el zoom, la vista cenital, el centrado, el teclado, el enlace copiado con idioma y planta, la cancelación y la reapertura. La alternativa estática cubre las tres vistas sin WebGL y al perder el contexto.
- Se simularon arrastre y pinza a 390 px. Tras centrar, el contorno recuperó el encuadre con un píxel de diferencia en el borde derecho. Se comprobó el enlace enviado a la función de compartir simulada, sin abrir una aplicación externa.
- Se recorrieron las 10 imágenes principales y las 13 vistas de Maqueta. Se probó el zoom en los dos planos y se comprobaron los tres mensajes de WhatsApp sin enviarlos.
- Se verificaron el filtro de obra y la selección municipal de Casa Chilches en Portada, Trayectoria e Inversión.

[Notas de publicación y privacidad](../STATUS.md)
