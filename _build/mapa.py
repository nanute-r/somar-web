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

# Los cuatro minimapas históricos conservan su encuadre anterior.
MINI_COORDS = {
    "dona-julia-golf-resort": (-5.228, 36.388), "ciudad-de-la-salud": (-5.285, 36.44),
    "hoyo-de-esparteros": (-4.434, 36.714), "cortijo-de-mazas": (-4.372, 36.734),
}

# Andalucía occidental y central. Costa de Natural Earth 1:10m simplificada.
# Proyección equirectangular local, referencia 6,95° O / 37,8° N.
ANDALUSIA = (
    "M0,0 925,0 925,304 912,304 900,291 883,295 830,290 807,293 788,307 774,306 765,299 758,302 "
    "746,293 717,299 693,291 666,298 645,292 607,302 567,299 561,302 540,338 526,340 520,352 506,361 "
    "456,359 436,373 420,374 393,386 377,419 370,423 360,448 358,469 353,455 339,450 338,481 298,498 "
    "281,481 275,483 257,476 230,449 215,451 203,447 188,422 176,415 170,397 142,351 154,357 160,368 "
    "171,357 161,358 159,340 146,328 123,323 115,291 134,279 136,254 143,248 162,249 168,241 158,246 "
    "148,242 134,249 133,275 125,275 100,233 12,176 7,162 21,140 10,153 -2,157 4,174 -17,165Z"
)
MUNICIPALITIES = {
    "Estepona": (-5.146, 36.427), "Málaga": (-4.42, 36.72), "Casares": (-5.273, 36.445),
    "Mijas": (-4.637, 36.595), "Benalmádena": (-4.573, 36.594), "Tolox": (-4.905, 36.687),
    "San Roque": (-5.386, 36.21), "Jerez de la Frontera": (-6.138, 36.686),
    "Cenes de la Vega": (-3.536, 37.16),
}
INSETS = {"Canarias": "edificio-evemarina-las-palmas", "Colombia": "town-center-cartagena-golf"}


def marker(town):
    zone = TOWNS.get(town)
    if zone == "Axarquía":
        # Referencia municipal de Vélez-Málaga en el recuadro de Andalucía.
        return "andalucia", (635, 280)
    if zone in INSETS:
        return INSETS[zone], OUTSIDE[INSETS[zone]][0]
    if town == "Montes de Málaga":
        # Rótulo sobre el relieve de fondo, sin marcar una ubicación concreta.
        return "coast", (925 * .715, 600 * .105)
    if zone is None:
        # Centro del lienzo para un rótulo de ámbito regional, nunca una chincheta.
        return "coast", (462.5, 300)
    lon, lat = MUNICIPALITIES[town]
    if zone in ("Cádiz", "Granada"):
        return "andalucia", ((lon + 6.95) * 223, (37.8 - lat) * 278)
    return "coast", _xy(lon, lat)


def map_entry(i, p, P):
    group = "now" if p.status else "past"
    sheet, (x, y) = marker(p.town)
    regional = p.town not in TOWNS
    name = t(*p.name)
    kind = " · ".join(filter(None, (p.status or p.year, p.town)))
    # Desplazar las dos llamadas próximas sin cambiar su origen.
    dx = {"Mijas": -15, "Benalmádena": 15}.get(p.town, 0)
    style = f"left:{x/925:.4%};top:{y/600:.4%};--dx:{dx}px;--dy:0px"
    if p.town == "Montes de Málaga":
        style += ";width:max-content;padding-inline:10px;font-size:clamp(16px,5cqw,24px)"
    line = (f'<svg width="1" height="1" aria-hidden="true"><path d="M{-dx},0L0,0" pathLength="1"/>'
            f'<circle cx="{-dx}" cy="0" r="2"/></svg>') if dx else ""
    symbol = f'<strong>{p.town or name}</strong>' if regional else f'{line}<i></i>'
    point = f'''<a class="mpin {group}{" regional" if regional else ""}" data-g="{group}" href="#lugar-{i}"
        data-map="{sheet}" data-town="{p.town}" style="{style}">{symbol}<span>{name}</span></a>'''
    es, en = (html.escape(n, quote=True) for n in p.name)
    option = f'<option value="{i}" data-topic-es="{es}" data-topic-en="{en}">{es}</option>'
    if p.photo:
        image = pic(p.photo, "", "(max-width:600px) 90vw, (max-width:960px) 37vw, min(28vw, 370px)")
        image = f'<template>{image}</template><noscript>{image}</noscript>'
    else:
        image = f'<div class="map-caption">{TOWNS[p.town]}</div>'
    archive = "#" in p.link
    link = t("Ver en el archivo", "View in the archive") if archive else t("Ver proyecto", "View project")
    shared = ' data-share' if p.photo != "relieve" and not archive else ""
    article = f'''<article class="mcard" id="lugar-{i}">
        <a href="{P}{p.link}">
          <div class="mphoto"{shared}>{image}</div>
          <div class="mcopy">
            <span class="mc-k">{kind}</span>
            <h3 class="mc-t">{name}</h3>
            <p>{p.summary}</p>
            <span class="text-link">{link}</span>
          </div>
        </a>
      </article>'''
    return point, option, article


def map_layers():
    sheets = [("andalucia", ANDALUSIA)]
    sheets.extend((key, OUTSIDE[key][1]) for key in INSETS.values())
    return "".join(f'''<div class="map-layer" data-layer="{sheet}" aria-hidden="true" hidden>
      <svg viewBox="0 0 925 600" preserveAspectRatio="none"><path d="{land}"/></svg>
      </div>''' for sheet, land in sheets)


def costa_map(P):
    groups = [(("Actuales y en desarrollo", "Current and in development"), [p for p in PROJECTS.values() if p.status])]
    groups.extend(((es, en), [p for p in PROJECTS.values() if not p.status and TOWNS[p.town] == es])
                  for es, en in ZONES.items())
    pins, options, articles = [], [], []
    for (es, en), records in groups:
        if not records:
            continue
        options.append(f'<optgroup label="{es}" data-es="{es}" data-en="{en}">')
        for project in records:
            point, option, article = map_entry(len(pins), project, P)
            pins.append(point)
            options.append(option)
            articles.append(article)
        options.append("</optgroup>")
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
    <div class="mplot" role="group" {localized_attr("aria-label", ("Proyectos por municipio", "Projects by municipality"))}>
      <div class="mworld">
        <div data-layer="coast">
        {pic("relieve", "", "(max-width:960px) 100vw, min(60vw, 780px)")}
        <svg viewBox="0 0 925 600" aria-hidden="true" preserveAspectRatio="none">
          <polyline points="{COAST}" class="coast" pathLength="1"/>
        </svg>
        <div class="places" aria-hidden="true">
          {"".join(cities)}
          <span class="sea">{t("Mar Mediterráneo", "Mediterranean Sea")}</span>
        </div>
        </div>
        {map_layers()}
        {"".join(pins)}
      </div>
      <span class="map-area" data-layer="andalucia" hidden>{t("Andalucía", "Andalusia")}</span>
      {"".join(f'<span class="map-area" data-layer="{key}" hidden>{t(zone, ZONES[zone])}</span>' for zone, key in INSETS.items())}
      <button type="button" class="mzoom" hidden>
        <span>{t("Acercar", "Zoom in")}</span><span hidden>{t("Vista general", "Overview")}</span>
      </button>
    </div>
    <div class="mfiles" aria-live="polite" aria-atomic="true">{"".join(articles)}</div>
  </div>
  <details class="msource">
    <summary>{t("Relieve y localización", "Terrain and locations")}</summary>
    <p>{t("Las marcas indican municipios. Relieve de Copernicus DEM GLO-90 a través de Vershiny y mapas de situación de Natural Earth.", "Markers indicate municipalities. Relief from Copernicus DEM GLO-90 via Vershiny and locator maps from Natural Earth.")}</p>
    <p>{t("Elaborado con Copernicus WorldDEM-90 © DLR e.V. 2010-2014 y © Airbus Defence and Space GmbH 2014-2018, proporcionado en el marco de COPERNICUS por la Unión Europea y la ESA. Todos los derechos reservados.", "Produced using Copernicus WorldDEM-90 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA. All rights reserved.")}</p>
  </details>
</div>'''



# Encuadres para proyectos fuera de la Costa del Sol. Natural Earth 1:10m
# (coastline y populated_places_simple), simplificados al tamaño del recuadro.
# Punto del municipio, no de la parcela. No se solicitan mapas externos.
OUTSIDE = {
    "edificio-evemarina-las-palmas": ((540, 142),
        "M580,213 568,187 556,128 555,100 563,88 571,84 572,76 566,63 562,61 531,66 535,101 511,108 446,94 367,94 311,77 296,81 276,74 253,74 260,89 262,109 258,127 246,136 251,161 234,186 208,208 189,220 149,239 139,248 134,260 133,276 139,304 134,324 140,344 170,402 184,415 206,426 219,443 275,485 311,495 356,498 387,514 399,509 426,482 517,456 564,408 595,394 597,379 580,346 590,324 598,315 609,311 609,304 596,287 609,234 605,228 580,213Z"),
    "town-center-cartagena-golf": ((445, 309),
        "M369,600 369,591 378,580 394,575 420,529 425,486 430,475 353,521 311,564 268,588 249,585 264,550 309,524 325,503 340,478 343,467 339,454 342,445 366,446 358,429 366,411 374,432 396,427 446,394 437,319 430,319 421,325 416,318 409,290 402,290 395,307 380,312 394,276 420,259 450,226 460,220 443,258 439,276 456,284 470,275 476,253 474,205 470,201 452,198 460,177 458,154 454,145 441,142 437,137 452,118 488,108 510,92 510,86 502,76 503,71 526,60 542,59 545,46 549,46 557,37 564,26 564,21 596,7 625,0 930,0 930,600Z"
        "M371,344 383,333 423,349 425,361 414,373 392,369 383,374 376,394 367,394 362,365 365,352 371,344Z"),
}


def mini_map(project):
    slug = project["slug"]
    if slug in OUTSIDE:
        (x, y), land = OUTSIDE[slug]
        caption = t("Ciudad de referencia", "Reference city")
        backdrop = ""
    else:
        x, y = _xy(*MINI_COORDS[slug])
        land = f"M0,0 0,600 {COAST} 925,0Z"
        caption = t("Ubicación aproximada", "Approximate location")
        backdrop = pic("relieve", "", "min(85vw, 490px)")
    return f'''<figure class="locator">
{backdrop}
      <svg viewBox="0 0 925 600" aria-hidden="true" focusable="false">
        <path fill="#f6f3eb" fill-opacity=".76" stroke="#987642" stroke-width="3" d="{land}"/>
        <circle cx="{x}" cy="{y}" r="48" fill="#b08d57" opacity=".28"/>
        <circle cx="{x}" cy="{y}" r="21" fill="#0e1317" stroke="white" stroke-width="6"/>
      </svg>
      <figcaption><strong>{project["place"]}</strong> · {caption}</figcaption>
    </figure>'''


def museum_walk():
    # Diagrama de tiempos a pie. Los trazos no representan calles.
    stops = [
        (61, 48, "Museo Picasso", 2, "M179 137 V48 H61"),
        (302, 137, "Alcazaba", 3, "M179 137 H302"),
        (80, 224, t("Catedral", "Cathedral"), 5, "M179 137 V224 H80"),
    ]
    paths = "".join(f'<path d="{path}"/><circle cx="{x}" cy="{y}" r="5" fill="#fafaf9"/>' for x, y, _, _, path in stops)
    labels = "".join(f'<li style="left:{x/3.6:.2f}%;top:{y/2.8:.2f}%"><strong>{name}</strong><span>{minutes} min</span></li>'
                     for x, y, name, minutes, _ in stops)
    return f'''<figure class="walk">
      <figcaption>{t("A pie desde el Edificio Museo", "Walking from Edificio Museo")}</figcaption>
      <div>
        <svg viewBox="0 0 360 280" aria-hidden="true" fill="none" stroke="#b08d57" stroke-width="1.5">
          {paths}
          <circle cx="179" cy="137" r="14" fill="#0e1317"/>
          <path d="M172 137l7-6 7 6m-12-1v7h10v-7" stroke="white"/>
        </svg>
        <b>Edificio Museo</b>
        <ul>{labels}</ul>
      </div>
    </figure>'''
