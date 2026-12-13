# IMPLEMENT.md — Cómo trabajar

1. Lee `AGENTS.md`, `docs/PROMPT.md` y `docs/PLAN.md`. `PLAN.md` manda en el orden; `AGENTS.md` manda en todo lo demás.
2. Crea una rama por hito (`mejora/hito-N`) y abre una pull request al terminarlo.
3. Edita solo `_build/*.py`, `assets/` e `img/`. Genera con `python3 _build/build.py`.
4. Después de cada cambio: `python3 _build/check.py`. Si falla, arréglalo antes de seguir.
5. Capturas: sirve la carpeta con `python3 -m http.server 8765` y revisa a 390, 768 y 1440 px en ES y EN.
6. Mantén los diffs pequeños y explicados. No mezcles hitos en una PR.
7. Al terminar cada hito, actualiza `docs/STATUS.md`: qué se hizo, qué se decidió y por qué, problemas pendientes.
8. Si necesitas una decisión del cliente, déjala escrita en `docs/STATUS.md` → «Preguntas para la familia» y sigue con lo demás.
