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
    levels = [("Conjunto", "All floors"), ("Sótano", "Basement"), ("Baja", "Ground"), ("Primera", "First")]
    buttons = "".join(
        f'<button type="button" data-floor="{i}" aria-pressed="{str(i == 1).lower()}">{t(*pair)}</button>'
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
    <p hidden class="studio-fallback">{t("Vista 3D no disponible en este dispositivo.", "3D view unavailable on this device.")} <a href="#planos">{t("Ver planos", "View floor plans")}</a></p>
    <canvas tabindex="0" hidden aria-describedby="studio-help" {attr("aria-label", (f"Maqueta 3D de la Villa {n}", f"3D model of Villa {n}"))}></canvas>
    <span class="studio-tip" aria-hidden="true" hidden></span>
  </div>
  <div class="room-action" hidden>
    <span role="status"></span>
    <button type="button" hidden aria-haspopup="dialog">{t("Ver imagen", "View image")}</button>
  </div>
  <div class="studio-tools" hidden>
    <label class="spread">{t("Separar plantas", "Separate floors")}<input type="range" min="0" max="100" value="0"></label>
    <select hidden aria-hidden="true" tabindex="-1"></select>
    <div class="magnify">
      <button type="button" data-zoom="out" {attr("aria-label", ("Alejar", "Zoom out"))}>−</button>
      <button type="button" data-zoom="reset">{t("Centrar", "Reset")}</button>
      <button type="button" data-zoom="in" {attr("aria-label", ("Acercar", "Zoom in"))}>+</button>
    </div>
  </div>
  <p id="studio-help">{t("Arrastra para girar y toca una estancia para ver su superficie.", "Drag to rotate and tap a room to see its area.")}
    <span class="sr">{t("Usa Re Pág y Av Pág para elegir estancia y las flechas para girar, + y − para acercar o alejar e Inicio para centrar.", "Use Page Up and Page Down to select a room and arrow keys to rotate, + and − to zoom and Home to reset.")}</span>
  </p>
  <p class="studio-caption">{t("Modelo orientativo a partir de los planos del proyecto", "Illustrative model based on the project plans")}</p>
  <template>{names}<span data-room="choose">{t("Ver estancias", "Browse rooms")}</span></template>
</dialog>'''
