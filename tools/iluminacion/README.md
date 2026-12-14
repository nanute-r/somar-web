# Iluminación de las villas

Los nueve WebP de `assets/villas/light/` se incluyen en la web. La publicación y `python3 _build/build.py` no ejecutan estas herramientas. Solo hace falta recalcular la iluminación si se cambia la geometría o el orden de sus vértices.

## Regenerar los recursos de arte

Desde la raíz del repositorio, en un equipo Linux con Node 24, un compilador C++ con OpenMP, Embree 4 y libwebp instalados, se puede reproducir el cálculo local.

```sh
g++ -O3 -fopenmp tools/iluminacion/bake.cpp -o /tmp/somar-bake -lembree4 -lwebp
BAKE=/tmp/somar-bake node tools/iluminacion/scene.mjs
```

Para una sola planta se puede pasar una clave al final, por ejemplo `5-1` para la planta baja de Villa 5. El exportador de Node obtiene los triángulos del mismo módulo de Three.js que usa la página y comprueba sus coordenadas y normales. El cálculo de luz se realiza por separado para que al mostrar el conjunto unas plantas no oscurezcan otras.

Los primeros 1024 × 1024 píxeles guardan luz y oclusión del pavimento en coordenadas locales. En las filas siguientes hay una muestra por vértice de la malla opaca. El visor lee la textura como datos lineales y reconstruye la intensidad. La dirección es artística y no representa un estudio de soleamiento.

Tras cambiar el modelo conviene revisar también las vistas estáticas de `assets/villas/views/`. Proceden del mismo lienzo WebGL, encuadrado con fondo transparente por planta y en conjunto.
