"""Interfaz de la maqueta, común a las tres fichas de Campanario."""

ROOM_NAMES = {
    "bed": ("Dormitorio", "Bedroom"),
    "main": ("Dormitorio principal", "Main bedroom"),
    "closet": ("Vestidor", "Dressing room"),
    "study": ("Despacho", "Study"),
    "hall": ("Distribuidor", "Hall"),
    "bath": ("Baño", "Bathroom"),
    "wc": ("Aseo", "WC"),
    "living": ("Salón, comedor y cocina", "Living, dining and kitchen"),
    "lounge": ("Sala con cocina", "Lounge with kitchen"),
    "garage": ("Garaje", "Garage"),
    "room": ("Estancia", "Room"),
    "utility": ("Zona de servicio", "Utility area"),
    "laundry": ("Lavadero", "Laundry"),
    "stairs": ("Escalera", "Stairs"),
    "plant": ("Cuarto de máquinas", "Plant room"),
    "patio": ("Patio", "Courtyard"),
    "terrace": ("Terraza", "Terrace"),
    "porch": ("Porche", "Porch"),
    "pool": ("Piscina", "Pool"),
}


def explorer(n, pool, t, attr):
    names = "".join(f'<span data-room="{key}">{t(*pair)}</span>' for key, pair in ROOM_NAMES.items())
    # Una imagen del sótano ilustra la planta completa, sin asignarla a
    # una estancia. Las demás claves coinciden con los enlaces compartidos.
    previews = [
        (0, "", "012", ("Sótano", "Basement")),
        (1, "1-living-1", "006", ("Salón y cocina", "Living and kitchen")),
        (1, "1-porch-2", "000", ("Porche", "Porch")) if n == 8 else
        (1, "1-terrace-1", "000", ("Terraza", "Terrace")),
        (2, "2-main-1", "008", ("Dormitorio principal", "Main bedroom")),
    ]
    if n == 4:
        previews.append((2, "2-bath-2", "010", ("Baño", "Bathroom")))
    photos = "".join(
        f'<button type="button" hidden aria-haspopup="dialog" data-storey="{floor}" '
        f'data-target="{key}" data-image="r{n}-{stem}"><img alt="" width="54" height="36">{t(*pair)}</button>'
        for floor, key, stem, pair in previews
    )
    levels = [("Casa completa", "Whole house"), ("Sótano", "Basement"), ("Baja", "Ground"), ("Primera", "First")]
    buttons = "".join(
        f'<button type="button" data-floor="{i}" aria-pressed="{str(i == -1).lower()}">{t(*pair)}</button>'
        for i, pair in enumerate(levels, -1)
    )
    return f'''
<dialog class="studio" id="studio" aria-labelledby="studio-title" data-villa="{n}" data-pool="{pool}">
  <div class="studio-head">
    <div class="studio-title"><h2 id="studio-title">Villa {n}</h2>{share_link()}</div>
    <div class="studio-levels" role="group" {attr("aria-label", ("Planta", "Floor"))}>{buttons}</div>
    <button type="button" class="studio-close" autofocus {attr("aria-label", ("Cerrar", "Close"))}>×</button>
  </div>
  <div class="model-space">
    <p role="status">{t("Preparando la maqueta…", "Preparing the model…")}</p>
    <img hidden class="studio-still" alt="" data-base="{{P}}assets/villas/views/{n}-">
    <canvas tabindex="0" hidden aria-describedby="studio-help" {attr("aria-label", (f"Maqueta 3D de la Villa {n}", f"3D model of Villa {n}"))}></canvas>
    <span class="studio-tip" aria-hidden="true" hidden></span>
  </div>
  <div class="studio-tools" hidden>
    <button type="button" class="overhead" aria-pressed="false">
      <svg width="19" height="19" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M2 2h16v16H2z M8 2v7H2 M8 18v-4 M13 10h5"/></svg>
      {t("Vista cenital", "Top view")}
    </button>
    <div class="studio-images">{photos}</div>
    <div class="room-action" hidden>
      <span role="status"></span>
      <button type="button" hidden aria-haspopup="dialog">{t("Ver imagen", "View image")}</button>
    </div>
    <div class="magnify">
      <button type="button" data-zoom="out" {attr("aria-label", ("Alejar", "Zoom out"))}>−</button>
      <button type="button" data-zoom="reset">{t("Centrar", "Reset")}</button>
      <button type="button" data-zoom="in" {attr("aria-label", ("Acercar", "Zoom in"))}>+</button>
    </div>
  </div>
  <p hidden class="studio-fallback">{t("Vista estática", "Static view")} · <a href="#planos">{t("Ver planos", "View floor plans")}</a></p>
  <p id="studio-help">
    <span data-outside>{t("Arrastra para girar. Elige una planta para ver el interior.", "Drag to rotate. Choose a floor to look inside.")}</span>
    <span data-inside hidden>{t("Arrastra para girar y toca una estancia para ver su superficie.", "Drag to rotate and tap a room to see its area.")}</span>
    <span class="sr">{t("Re Pág y Av Pág eligen estancia. Usa las flechas para girar, Mayús y flechas para desplazar, + y − para el zoom e Inicio para centrar.", "Use Page Up and Page Down to select a room, arrows to rotate, Shift and arrows to pan, + and − for zoom and Home to reset.")}</span>
  </p>
  <p class="studio-caption">{t("Modelo orientativo a partir de los planos del proyecto", "Illustrative model based on the project plans")}</p>
  <template>{names}</template>
</dialog>'''
