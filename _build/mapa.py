# Mapa interactivo de la Costa del Sol (SVG propio, sin librerías). Se ejecuta desde build.py antes de las páginas.
def _xy(lon, lat):
    return round((lon + 5.40) * 804, 1), round((36.82 - lat) * 1000, 1)

# Orilla simplificada de la misma cuadrícula de elevaciones que img/relieve.jpg.
# Copernicus DEM GLO-90 · Vershiny, nivel global 0 (349–351, 106–107).
COAST = (
    "63.8,600 65,595.4 73.7,580.3 75.8,578.4 81.6,576.6 84.3,572.8 89.3,557.2 89.5,550.8 90.8,548.6 93.4,546.8 "
    "94.6,545 95.5,537.4 100.1,535 103.4,528.3 104.8,523 114.5,512.1 116.9,510.8 121.5,510.5 123.8,508 132.3,480.8 "
    "133.3,475 144.5,445.5 147,442.6 152.7,439.1 158.8,430.5 165.4,423.1 169.5,416.6 180,406.2 184,405.3 191.5,406.3 "
    "193.2,406 198.4,403.6 204.8,397.2 209.4,394.3 212.9,393.4 217.5,393.4 226.8,391 234.3,386.8 238.3,383 246.6,377.2 "
    "250.5,373.7 256.8,370.2 264.4,368.8 270.2,370.3 273,370.1 280.6,367.6 289.8,361 293.9,359.8 303.1,359.9 308.3,359 "
    "313.5,360.8 316.4,360.5 326.8,353.3 339,343.4 351.7,337.2 358.7,334.8 362.1,332 366.2,326.2 372.5,322.1 374.9,321.2 "
    "380.6,321 392.2,315.8 397.4,315.5 404.9,313.9 414.2,314.4 424.6,313.3 436.8,314 445.4,317 455.3,319.2 470.9,321.8 "
    "501,330.9 516.6,334.8 527.6,335.8 539.1,334.6 546.1,334.5 553,333.2 558.2,331.4 566.3,330.9 569.8,328.9 574.4,322.7 "
    "580.2,317.9 587.2,317.1 594.1,314 600.5,315.2 604.5,314.1 612,313.5 614.2,311.9 619,303.8 622.6,292.8 629.2,277.1 "
    "634.5,265.6 639.2,258.9 644.4,256.3 650.2,250.8 655.4,247.7 660.1,247 675.7,241.7 689.6,241.5 693,240.5 695.9,238.6 "
    "698.5,234.3 701.7,231.3 715.6,222.4 723.3,207.7 726.9,203.1 729.3,196.7 736.3,184 741.7,174.7 747.9,166.6 750.9,160.3 "
    "752,159 756.1,157.8 758,156.2 758.7,153.9 757.5,149.9 757.7,148.1 759,147 763,145.8 764.8,144 769.1,133.7 "
    "776.2,120.3 779.2,116.1 781.5,114.6 783.3,115 785.6,117.5 787.5,116.9 788,114 786.8,107.6 789.1,104.8 790.8,104.4 "
    "793.7,105.4 799.5,101.6 805.3,99.1 808.1,98.7 819.7,100.3 826.1,100.4 841.1,103 844.6,104.2 850.4,107.7 853.3,108.4 "
    "868.3,108.8 879.9,106.4 886.8,108.6 893.2,106.5 901.3,106.9 916.3,109.5 925,110.2"
)
CITIES = [("Sotogrande", -5.27, 36.29), ("Estepona", -5.146, 36.427), ("Marbella", -4.885, 36.51),
          ("Fuengirola", -4.625, 36.54), ("Málaga", -4.42, 36.72)]

def map_pins(P):
    """Grupo, ubicación, títulos, estado, descripción, destino, foto y llamada en píxeles."""
    return [
     ("now", -5.04, 36.485, ("Campanario Golf Villas", "Campanario Golf Villas"), t("En venta · Estepona", "For sale · Estepona"),
      t("8 villas con piscina privada frente al golf. Quedan 3 disponibles.", "Eight villas with private pools beside the golf course. Three are available."), f"{P}{CAMP}", "r8-002", 0, -28),
     ("now", -4.414, 36.724, ("Edificio Museo", "Edificio Museo"), t("En gestión · Málaga centro", "Managed · Central Málaga"),
      t("14 apartamentos junto al Museo Picasso.", "14 apartments next to the Picasso Museum."), f"{P}proyectos/edificio-museo/", "museo-fachada", 0, 0),
     ("past", -5.228, 36.388, ("Doña Julia Golf Resort", "Doña Julia Golf Resort"), t("2002 · Casares", "2002 · Casares"),
      t("650 ha, golf de 18 hoyos y ≈ 7.000 viviendas planificadas.", "650 ha, an 18-hole course and ≈ 7,000 planned homes."), f"{P}trayectoria/dona-julia-golf-resort/", "h-dj-lago", 34, 0),
     ("past", -5.285, 36.44, ("Ciudad de la Salud", "Health City"), t("Casares", "Casares"),
      t("Hospital universitario, campus y parque tecnológico en ≈ 700 ha.", "University hospital, campus and tech park on ≈ 700 ha."), f"{P}trayectoria/ciudad-de-la-salud/", "relieve", 0, 0),
     ("past", -5.268, 36.295, ("Isla Carey", "Isla Carey"), t("2005 · Sotogrande", "2005 · Sotogrande"),
      t("Áticos y dúplex sobre la marina.", "Penthouses and duplexes on the marina."), f"{P}trayectoria/#archivo", "a-islacarey", 0, 0),
     ("past", -4.70, 36.565, ("La Hacienda de Mijas Golf", "La Hacienda de Mijas Golf"), t("2006 · Mijas", "2006 · Mijas"),
      t("260 apartamentos y áticos en el Valle del Golf.", "260 apartments and penthouses in the Golf Valley."), f"{P}trayectoria/#archivo", "a-hacienda", -26, -19),
     ("past", -4.434, 36.714, ("Hoyo de Esparteros", "Hoyo de Esparteros"), t("Málaga centro", "Central Málaga"),
      t("Hotel y oficinas con anteproyecto de Rafael Moneo.", "Hotel and offices with a preliminary design by Rafael Moneo."), f"{P}trayectoria/hoyo-de-esparteros/", "h-moneo", -53, 6),
     ("past", -4.372, 36.734, ("Cortijo de Mazas", "Cortijo de Mazas"), t("Málaga", "Málaga"),
      t("Chalés pareados con jardín y vistas al mar.", "Semi-detached houses with gardens and sea views."), f"{P}trayectoria/cortijo-de-mazas/", "h-mazas", 9, 56),
    ]


def map_entry(i, record):
    group, lon, lat, names, kind, desc, href, photo, dx, dy = record
    x, y = _xy(lon, lat)
    name = t(*names)
    # Las llamadas separan puntos muy cercanos sin cambiar su origen geográfico.
    style = f"left:{x/925:.4%};top:{y/600:.4%};--dx:{dx}px;--dy:{dy}px"
    line = (f'<svg width="1" height="1" aria-hidden="true"><path d="M{-dx},{-dy}L0,0" pathLength="1"/>'
            f'<circle cx="{-dx}" cy="{-dy}" r="2"/></svg>') if dx or dy else ""
    point = f'''<a class="mpin {group}" data-g="{group}" href="#lugar-{i}" style="{style}">
        {line}<i></i><span>{name}</span>
      </a>'''
    option = (f'<option value="{i}" data-topic-es="{html.escape(names[0], quote=True)}" '
              f'data-topic-en="{html.escape(names[1], quote=True)}">{html.escape(names[0])}</option>')
    image = pic(photo, "", "(max-width:600px) 90vw, (max-width:960px) 37vw, min(28vw, 370px)")
    link = t("Ver en el archivo", "View in the archive") if "#archivo" in href else t("Ver proyecto", "View project")
    shared = ' data-share' if photo != "relieve" and "#archivo" not in href else ""
    article = f'''<article class="mcard" id="lugar-{i}">
        <a href="{href}">
          <div class="mphoto"{shared}><template>{image}</template><noscript>{image}</noscript></div>
          <div class="mcopy">
            <span class="mc-k">{kind}</span>
            <h3 class="mc-t">{name}</h3>
            <p>{desc}</p>
            <span class="text-link">{link}</span>
          </div>
        </a>
      </article>'''
    return point, option, article


def costa_map(P):
    pins, options, articles = zip(*(map_entry(i, entry) for i, entry in enumerate(map_pins(P))))
    cities = []
    for name, lon, lat in CITIES:
        x, y = _xy(lon, lat)
        cities.append(f'<span class="city" style="left:{x/925:.4%};top:{y/600:.4%}">{name}</span>')
    return f'''<div class="cmap">
  <div class="mtools" hidden>
    <div class="mfilter" role="group" {localized_attr("aria-label", ("Filtrar el mapa", "Filter the map"))}>
      <button type="button" data-f="all" aria-pressed="true">{t("Todo", "All")}</button>
      <button type="button" data-f="now" aria-pressed="false"><i class="now"></i>{t("Hoy", "Today")}</button>
      <button type="button" data-f="past" aria-pressed="false"><i class="past"></i>{t("Trayectoria", "Track record")}</button>
    </div>
    <label class="mselect">{t("Proyecto", "Project")}<select>{"".join(options)}</select></label>
  </div>
  <div class="mstage">
    <div class="mplot" role="group" {localized_attr("aria-label", ("Proyectos de la Costa del Sol", "Projects on the Costa del Sol"))}>
      <div class="mworld">
        {pic("relieve", "", "(max-width:960px) 100vw, min(60vw, 780px)")}
        <svg viewBox="0 0 925 600" aria-hidden="true" preserveAspectRatio="none">
          <polyline points="{COAST}" class="coast" pathLength="1"/>
        </svg>
        <div class="places" aria-hidden="true">
          {"".join(cities)}
          <span class="sea">{t("Mar Mediterráneo", "Mediterranean Sea")}</span>
        </div>
        {"".join(pins)}
      </div>
      <button type="button" class="mzoom" hidden>
        <span>{t("Acercar", "Zoom in")}</span><span hidden>{t("Vista general", "Overview")}</span>
      </button>
    </div>
    <div class="mfiles" aria-live="polite" aria-atomic="true">{"".join(articles)}</div>
  </div>
  <details class="msource">
    <summary>{t("Relieve y localización", "Terrain and locations")}</summary>
    <p>{t("Mapa orientativo. Relieve elaborado con datos de Copernicus DEM GLO-90 a través de Vershiny. Las líneas sitúan los proyectos de forma aproximada.", "Illustrative map. The relief uses Copernicus DEM GLO-90 data via Vershiny. Lines indicate approximate project locations.")}</p>
    <p>{t("Elaborado con Copernicus WorldDEM-90 © DLR e.V. 2010-2014 y © Airbus Defence and Space GmbH 2014-2018, proporcionado en el marco de COPERNICUS por la Unión Europea y la ESA. Todos los derechos reservados.", "Produced using Copernicus WorldDEM-90 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA. All rights reserved.")}</p>
  </details>
</div>'''
