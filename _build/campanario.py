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
    rows = "".join(row(LBL[k] + ' (m²)', ((n, v[k]) for n, v in VILLAS.items()))
                   for k in ("plot", "built", "tot", "ter", "base", "pool"))
    rooms = row(t("Dormitorios", "Bedrooms"), ((n, 4) for n in VILLAS))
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
    <a class="btn acc" href="https://wa.me/{WA}?text=Hola%2C%20me%20interesa%20el%20dossier%20de%20Campanario%20Golf%20Villas" data-href-en="https://wa.me/{WA}?text=Hello%2C%20please%20send%20me%20the%20Campanario%20Golf%20Villas%20brochure">{t("Pedir dossier por WhatsApp", "Request brochure on WhatsApp")}</a>
  </div>
</div></section>'''
