# Iluminación de las villas

Los doce WebP de `assets/villas/light/` se incluyen en la web. La publicación y `python3 _build/build.py` no ejecutan estas herramientas. Solo hace falta recalcular la iluminación si se cambia la geometría o el orden de sus vértices.

## Regenerar los recursos de arte

Desde la raíz del repositorio, en un equipo Linux con Node 24, un compilador C++ con OpenMP, Embree 4 y libwebp instalados, se puede reproducir el cálculo local.

```sh
g++ -O3 -fopenmp tools/iluminacion/bake.cpp -o /tmp/somar-bake -lembree4 -lwebp
BAKE=/tmp/somar-bake node tools/iluminacion/scene.mjs
```

Para una sola planta se puede pasar una clave al final, por ejemplo `5-1` para la planta baja de Villa 5. El exportador de Node obtiene los triángulos del mismo módulo de Three.js que usa la página y comprueba sus coordenadas y normales. La sección de cada planta se ilumina por separado, con su propia entrada de luz.

Los primeros 1024 × 1024 píxeles guardan luz y oclusión del pavimento en coordenadas locales. En las filas siguientes hay una muestra por vértice de la malla opaca. El visor lee la textura como datos lineales y reconstruye la intensidad. La dirección es artística y no representa un estudio de soleamiento.

Tras cambiar el modelo conviene revisar también las vistas estáticas de `assets/villas/views/`. Proceden del mismo lienzo WebGL, encuadrado con fondo transparente por planta y en conjunto.

## Casa completa

Los archivos `4-house.webp`, `5-house.webp` y `8-house.webp` contienen los atlas de exterior, independientes de las nueve secciones. Se generan con la misma geometría de fachada, parcela, vegetación y muebles de la vista de escritorio. El vidrio deja pasar la luz. Los muebles y la vegetación proyectan sombra sobre los pavimentos.

```sh
g++ -O3 -fopenmp tools/iluminacion/exterior.cpp -o /tmp/somar-exterior -lembree4 -lwebp
BAKE=/tmp/somar-exterior node tools/iluminacion/exterior.mjs
```

Se pueden indicar las villas al final del comando, por ejemplo `4 8`. El módulo `envelope.js` asigna a cada cara opaca una región en una imagen de 1536 × 1536 con margen para filtrado bilineal. El canal rojo guarda la fracción de luz ambiental tras calcular la oclusión de contacto. El verde mide la fracción visible del disco solar. El shader calcula aparte el ángulo de incidencia, la rugosidad, el reflejo especular y el color. Los canales son datos lineales sin pérdidas.

Si se modifica la geometría, el orden de las caras, la posición de las plantas o la dirección de la luz hay que regenerar el atlas correspondiente. Las vistas de respaldo `N-all.webp` se obtienen del lienzo de Casa completa una vez cargada la luz.
