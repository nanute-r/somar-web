"""Trazado interpretativo del plano de implantación, referido a sus 800 píxeles
de ancho. Las superficies comerciales y la disponibilidad salen de VILLAS.
Cada fila contiene contorno de parcela, posición de la marca, cuerpos de
edificio y piscina. Los cuerpos usan el giro común de la alineación."""
import math

# x, z, ancho y fondo de los cuerpos. Los solapes reflejan la huella en L.
LOTS = {
    1: ([(178,153),(228,35),(236,26),(246,26),(251,35),(293,195)],
        (238,63), [(208,103,47,29),(224,86,25,46),(210,128,41,19)], None),
    2: ([(148,230),(178,154),(293,197),(318,258),(270,279)],
        (176,206), [(242,196,44,51),(214,205,39,27)], (187,176,55,14)),
    3: ([(114,311),(148,231),(271,280),(319,260),(339,305),(231,354)],
        (145,277), [(208,272,43,54),(175,294,72,19)], (131,282,43,13)),
    4: ([(84,382),(114,312),(231,355),(339,307),(363,356),(252,399),(239,438)],
        (131,356), [(205,362,47,48),(165,347,57,46)], (115,362,36,12)),
    5: ([(56,451),(84,383),(239,439),(206,534),(66,469),(56,464)],
        (100,432), [(180,439,42,63),(149,427,76,40)], (106,460,44,13)),
    6: ([(207,534),(255,400),(364,358),(388,404),(334,424),(285,559)],
        (252,514), [(270,414,47,62),(277,428,47,49)], None),
    7: ([(286,559),(336,425),(390,406),(423,451),(373,582)],
        (336,544), [(346,454,56,30),(346,454,24,55)], None),
    8: ([(374,582),(425,453),(479,519),(540,586),(539,596),(523,599),(471,598)],
        (495,572), [(421,500,25,63),(437,513,20,53)], (456,544,29,25)),
}

# Misma proyección ortográfica para el lienzo y las áreas de pulsación HTML.
VIEW = dict(center=[323, 0, 311], eye=[-.15, 1.7, 1], width=580, height=596)

def project(x, z):
    a, b, _ = VIEW["eye"]
    scale = math.hypot(1, a)
    dx, dz = x - VIEW["center"][0], z - VIEW["center"][2]
    u = (dx - a * dz) / scale
    v = (a * dx + dz) * b / scale / math.hypot(scale, b)
    return round(u + VIEW["width"] / 2, 2), round(v + VIEW["height"] / 2, 2)


def plot_geometry():
    return html.escape(json.dumps(dict(view=VIEW, plots=LOTS), separators=(",", ":")), quote=True)


def plot_targets():
    areas, markers = [], []
    for n, (outline, point, *_) in LOTS.items():
        path = " ".join(",".join(map(str, project(*p))) for p in outline)
        areas.append(f'<polygon points="{path}" data-area="{n}"/>')
        x, y = project(*point)
        position = f'left:{x / VIEW["width"]:.3%};top:{y / VIEW["height"]:.3%}'
        available = n in VILLAS
        status = ("disponible", "available") if available else ("vendida", "sold")
        label = localized_attr("aria-label", (f"Villa {n}, {status[0]}", f"Villa {n}, {status[1]}"))
        target = f'data-lot="{n}" style="{position}" {label} aria-controls="selected-villa"'
        if available:
            markers.append(f'<a class="pin av" href="villa-{n}/" {target}>{n}</a>')
        else:
            markers.append(f'<a class="pin" href="#estado-{n}" {target}>{n}</a>')
    return (f'<svg viewBox="0 0 {VIEW["width"]} {VIEW["height"]}" aria-hidden="true" focusable="false">{"".join(areas)}</svg>'
            + "".join(markers))


def plot_list():
    def row(n):
        name = f'<a href="villa-{n}/">Villa {n}</a>' if n in VILLAS else f'Villa {n}'
        state = t("Disponible", "Available") if n in VILLAS else t("Vendida", "Sold")
        return f'<li id="estado-{n}" data-listing="{n}"><span>{name}</span><span>{state}</span></li>'
    return "".join(row(n) for n in LOTS)


def comparison():
    def row(label, values):
        cells = "".join(f'<td data-column="{n}">{value}</td>' for n, value in values)
        return f'<tr><th scope="row">{label}</th>{cells}</tr>'
    header = "".join(f'<th scope="col" data-column="{n}"><a href="villa-{n}/">Villa {n}</a></th>' for n in VILLAS)
    rows = "".join(row(LBL[k] + ' (m²)', ((n, area(v[k], with_unit=False)) for n, v in VILLAS.items()))
                   for k in ("plot", "built", "tot", "ter", "base", "pool"))
    rooms = row(t("Dormitorios", "Bedrooms"), ((n, v["bed"]) for n, v in VILLAS.items()))
    baths = row(t("Baños", "Bathrooms"), ((n, v["bathn"]) for n, v in VILLAS.items()))
    return (f'<table class="tbl"><caption class="sr">{t("Comparativa de villas disponibles", "Available villas compared")}</caption>'
            f'<thead><tr><td></td>{header}</tr></thead><tbody>{rows}{rooms}{baths}</tbody></table>')


def masterplan():
    original = t("Plano original", "Original site plan")
    states = (t("Disponible", "Available"), t("Vendida", "Sold"))
    return f'''
<section class="band dark" id="masterplan"><div class="wrap survey">
  <div class="survey-intro">
    <h2>{t("Ocho parcelas frente al golf", "Eight plots facing the golf course")}</h2>
    <p class="lead">{t("Las villas 4, 5 y 8 están disponibles. Selecciona una parcela para consultar su estado o compara las superficies en la tabla.", "Villas 4, 5 and 8 are available. Select a plot to check its status or compare areas in the table.")}</p>
  </div>
  <div class="survey-main">
    <div class="site-drawing" data-layout="{plot_geometry()}">
      {pic("parcelas", ("Maqueta de las ocho parcelas de Campanario junto al golf", "Study model of the eight Campanario plots beside the golf course"), "(max-width:920px) 90vw, min(50vw, 650px)")}
      <canvas aria-hidden="true"></canvas>
      {plot_targets()}
      <div class="plot-key" id="selected-villa">
        <div class="legend"><span>{states[0]}</span><span>{states[1]}</span></div>
        <div class="selected-info" hidden>
          <div role="status" aria-atomic="true"><strong>Villa <span></span></strong>
            <span data-available>{states[0]}</span><span data-sold>{states[1]}</span>
          </div>
          <span>{t("Precio a consultar", "Price on request")}</span>
          <a class="lot-link" href="#villas"><span data-available>{t("Ver ficha", "View villa")}</span><span data-sold>{t("Ver disponibles", "Available villas")}</span></a>
        </div>
      </div>
    </div>
    <div class="plot-tools">
      <details><summary>{t("Ver las ocho en lista", "List all eight villas")}</summary><ol>{plot_list()}</ol></details>
      <a href="{{P}}img/masterplan.jpg">{original}</a>
    </div>
  </div>
  <div class="scroll">{comparison()}
    {share_link()}
    <a class="btn acc" href="https://wa.me/{WA}?text=Hola%2C%20me%20interesa%20el%20dossier%20de%20Campanario%20Golf%20Villas" data-href-en="https://wa.me/{WA}?text=Hello%2C%20please%20send%20me%20the%20Campanario%20Golf%20Villas%20brochure">{t("Pedir dossier por WhatsApp", "Request brochure on WhatsApp")}</a>
  </div>
</div></section>'''


# Una descripción por nivel. Se conserva la distribución publicada de cada vivienda.
FLOORS = {
    4: [
        t("El recibidor da paso a un gran salón-comedor de 65 m² con cocina abierta e isla. El porche de 38 m² comunica el salón con la piscina privada. En esta planta hay también un despacho, una despensa-lavadero y un baño.",
          "The hall leads to a 65 m² living and dining room with an open-plan kitchen and island. A 38 m² porch connects the living area to the private pool. This floor also has a study, a pantry and laundry room, and a bathroom."),
        t("Tres dormitorios. La suite principal tiene vestidor y baño propio; los otros dos comparten un baño. Desde la planta se sale a una terraza de 58 m².",
          "Three bedrooms. The main bedroom has a dressing room and en suite bathroom; the other two share a bathroom. The floor opens onto a 58 m² terrace."),
        t("El sótano ampliado, con patios de luz, tiene un dormitorio, un baño completo y una sala de 77 m² con cocina, además de dos estancias auxiliares.",
          "The extended basement, lit by light wells, has a bedroom, a full bathroom and a 77 m² room with a kitchen, plus two further rooms."),
    ],
    5: [
        t("Los ventanales del salón-comedor de 61 m², con cocina abierta e isla, se abren a una terraza de 38 m² y a la piscina. La planta se completa con un despacho, un lavadero y un aseo.",
          "Wide windows open from the 61 m² living and dining room, with an open-plan kitchen and island, onto a 38 m² terrace and the pool. There is also a study, a laundry room and a WC."),
        t("Tres dormitorios, cada uno con su baño. La suite principal mide 22 m² y tiene vestidor. Desde la planta se sale a una terraza de 38 m².",
          "Three bedrooms, each with its own bathroom. The 22 m² main bedroom has a dressing room. The floor opens onto a 38 m² terrace."),
        t("Junto al garaje para dos coches hay una sala de 52 m² con cocina y luz natural, un dormitorio de 18 m², un aseo y un trastero.",
          "Alongside the two-car garage is a 52 m² room with a kitchen and natural light, an 18 m² bedroom, a WC and a storeroom."),
    ],
    8: [
        t("El recibidor conduce al salón, cocina y comedor de 52 m², abierto a un porche de 20 m² y a la piscina privada. En esta planta hay también un despacho y un aseo.",
          "The entrance hall leads to a 52 m² living room, kitchen and dining area, which opens onto a 20 m² porch and the private pool. This floor also has a study and a WC."),
        t("Tres dormitorios. La suite principal, de 19 m², tiene vestidor y baño propio; los otros dos comparten un baño. Desde la planta se sale a una terraza de 27 m².",
          "Three bedrooms. The 19 m² main bedroom has a dressing room and en suite bathroom; the other two share a bathroom. The floor opens onto a 27 m² terrace."),
        t("El sótano ampliado, con tres patios de luz, tiene dos dormitorios, un salón con cocina y comedor de 31 m², un baño, un lavadero y un cuarto de máquinas.",
          "The extended basement, lit by three light wells, has two bedrooms, a 31 m² living room with kitchen and dining area, a bathroom, a laundry room and a plant room."),
    ],
}

INTRO = {
    4: (t("Entre el porche y la piscina", "Between the porch and the pool"),
        t("La Villa 4 tiene la parcela más amplia de las tres disponibles. Desde el porche se ve la piscina y, en la planta superior, la suite se abre a una terraza.",
          "Villa 4 has the largest plot of the three available homes. The porch looks out over the pool and the main bedroom upstairs opens onto a terrace.")),
    5: (t("Un salón abierto al jardín", "A living room open to the garden"),
        t("La cocina, el comedor y el salón comparten un solo espacio. Los ventanales enmarcan el porche y la piscina.",
          "The kitchen, dining area and living room share one open space. Wide windows frame the porch and pool.")),
    8: (t("Luz de suelo a techo", "Floor-to-ceiling light"),
        t("En la Villa 8, los ventanales unen el salón y el porche. Arriba, la suite principal tiene su propia terraza.",
          "In Villa 8, full-height windows connect the living room to the porch. Upstairs, the main bedroom has its own terrace.")),
}

# Centro y ancho de la huella, con un pequeño margen, en fracciones del plano original.
FOCUS = {
    4: [(.57, .32, .27), (.57, .32, .27), (.56, .31, .27)],
    5: [(.35, .52, .34), (.35, .52, .34), (.36, .56, .36)],
    8: [(.36, .49, .32), (.36, .52, .32), (.36, .51, .32)],
}

NEARBY = [(9, "San Pedro"), (15, "Puerto Banús"), (17, "Estepona"),
          (50, t("Aeropuerto de Málaga", "Málaga Airport"))]


def journey_times():
    return "".join(f'<div><b>{minutes} min</b><span>{place}</span></div>' for minutes, place in NEARBY)


def room_label(n, k):
    if n == 5 and k == "002":
        return "Acceso al garaje", "Garage entrance"
    if n == 5 and k == "004":
        return "Fachada de acceso", "Entrance façade"
    if n == 8 and k == "012":
        return "Sala de ocio en el sótano", "Basement lounge"
    return ROOM_ALT[ROOMS.index(k)]


def tour(n):
    title, intro = INTRO[n]
    photos = []
    for k in ("006", "008", "010", "012", "004", "002", "000", "014"):
        alt = tuple(f"Villa {n} · {label}" for label in room_label(n, k))
        photos.append(gallery_link(f"r{n}-{k}", alt, f"v{n}", "tour-lead" if k == "006" else ""))
    return f'''
<section class="band" id="recorrido"><div class="wrap">
  <div class="tour-intro">
    <h2>{title}</h2>
    <div><p class="lead">{intro}</p>
      <a data-tour href="{{P}}img/r{n}-006.jpg">{t("Ver las ocho imágenes", "View all eight images")}</a>
    </div>
  </div>
  <div class="tour">{"".join(photos)}</div>
</div></section>'''


def drawings(n, areas):
    tabs, panels = [], []
    for i, (key, labels) in enumerate(PLANS):
        title = t(*labels)
        alt = (f"Villa {n} · plano de {labels[0].lower()}", f"Villa {n} · {labels[1].lower()} plan")
        drawing = gallery_link(f"plan{n}-{key}", alt, f"p{n}", focus=FOCUS[n][i])
        tabs.append(f'<button type="button" role="tab" id="nivel-{key}" aria-controls="plano-{key}">{title}</button>')
        panels.append(f'''
    <div class="floor" role="tabpanel" aria-labelledby="nivel-{key}" id="plano-{key}">
      {drawing}
      <div><h3>{title}</h3><p>{FLOORS[n][i]}</p></div>
    </div>''')
    return f'''
<section class="band dark" id="planos"><div class="wrap" data-tabs>
  <div class="levels">
    <h2>{t("Planos y superficies", "Floor plans and areas")}</h2>
    <div role="tablist" {localized_attr("aria-label", ("Plantas", "Floors"))} hidden>{"".join(tabs)}</div>
  </div>
{"".join(panels)}
  <div class="data">{areas}</div>
</div></section>'''


from urllib.parse import quote


def share_link():
    return f'''<span class="share-control" hidden>
      <button type="button" class="send-link">
        <svg width="16" height="18" viewBox="0 0 18 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="4" cy="10" r="2.5"/><circle cx="14" cy="4" r="2.5"/><circle cx="14" cy="16" r="2.5"/><path d="m6 9 6-4M6 11l6 4"/></svg>
        {t("Compartir","Share")}</button>
      <span role="status" aria-live="polite"></span>
      <template>{t("Enlace copiado","Link copied")}</template>
      <input hidden readonly {localized_attr("aria-label", ("Copiar enlace","Copy link"))}>
    </span>'''


def intent_dialog(n, project=None):
    options = [
        (("Más información", "More information"), "me gustaría recibir más información sobre la", "I'd like more information about"),
        (("Concertar visita privada", "Arrange a private viewing"), "me gustaría concertar una visita privada a la", "I'd like to arrange a private viewing of"),
        (("Videollamada", "Video call"), "me gustaría concertar una videollamada sobre la", "I'd like to arrange a video call about"),
    ]
    links = []
    for label, es, en in options:
        url = f"https://wa.me/{WA}?text="
        if project:
            es = es.removesuffix(" la")
        spanish = quote(f"Hola, {es} {project or f'Villa {n} de Campanario Golf Villas'}.")
        english = quote(f"Hello, {en} {project or f'Villa {n} at Campanario Golf Villas'}.")
        links.append(f'<a class="btn" href="{url}{spanish}" data-href-en="{url}{english}">{t(*label)}</a>')
    return f'''<dialog class="intent" aria-labelledby="intent-title">
      <form method="dialog"><button {localized_attr("aria-label", ("Cerrar","Close"))}>×</button></form>
      <h2 id="intent-title">{project or f"Villa {n}"}</h2><p>WhatsApp · {PHONE}</p>
      {"".join(links)}
    </dialog>'''


def villa_whatsapp(n):
    return (f'data-intent href="https://wa.me/{WA}?text=Hola%2C%20quiero%20visitar%20la%20Villa%20{n}%20de%20Campanario%20Golf%20Villas" '
            f'data-href-en="https://wa.me/{WA}?text=Hello%2C%20I%20would%20like%20to%20view%20Villa%20{n}%20at%20Campanario%20Golf%20Villas"')


def villa_contact(n):
    label = (f"Villa {n} Precio a consultar WhatsApp {PHONE}", f"Villa {n} Price on request WhatsApp {PHONE}")
    return f'''
<a class="wa villa-contact" {villa_whatsapp(n)} {localized_attr("aria-label", label)}>
  <strong>Villa {n}</strong> <span>{t("Precio a consultar", "Price on request")}</span>
  <span>{WA_ICON}<span>WhatsApp</span></span>
</a>'''
