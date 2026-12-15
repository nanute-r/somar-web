"""Fichas en desarrollo. La portada autorizada activa cada proyecto."""
from pathlib import Path
from urllib.parse import quote

CONCEPTS = [
    dict(slug="los-almendrales", folder="almendrales", name=("Los Almendrales",)*2,
         place="Montes de Málaga", cover="jardin",
         alt=("La villa entre jardines de piedra seca, con la piscina frente al porche",
              "The villa among dry stone garden walls, with a pool facing the veranda"),
         intro=("Una villa rural mediterránea contemporánea con piscina y pista de pádel, en las laderas de los Montes de Málaga, a unos 15 minutos del centro de la ciudad.",
                "A contemporary Mediterranean country villa with a swimming pool and a padel court, on the slopes of the Montes de Málaga, about 15 minutes from the city centre."),
         landscape=("La terraza se abre a la piscina bajo la sombra de la madera. Los muros de piedra seca acompañan la llegada a la casa y el camino hacia la pista de pádel.",
                    "Timber shades the terrace beside the pool. Dry stone walls line the approach to the house and the path to the padel court."),
         inside=("La cal blanca, la piedra clara y la madera natural dan continuidad al salón, el comedor y la terraza. En la planta alta, los dormitorios se distribuyen alrededor de un estar común.",
                 "White limewash, pale stone and natural wood connect the living room, dining area and terrace. Upstairs, the bedrooms are arranged around a shared sitting room."),
         exterior=[
            ("piscina", "La piscina y la terraza de día", "Pool and terrace in daylight"),
            ("acceso", "Entrada entre muros de piedra seca", "Entrance between dry stone walls"),
            ("padel", "Pista de pádel entre olivos", "Padel court among olive trees"),
            ("noche", "El porche iluminado al anochecer", "The veranda lit up at dusk")],
         interior=[
            ("salon", "El salón abierto a la terraza", "Living room opening onto the terrace"),
            ("comedor", "Cocina de madera y mesa de comedor", "Timber kitchen and dining table"),
            ("estar", "Estar junto a la escalera en la planta alta", "Upstairs sitting area by the stairs"),
            ("terraza", "Dormitorio con salida a la terraza", "Bedroom with terrace access"),
            ("dormitorio", "Dormitorio de la planta baja", "Ground-floor bedroom"),
            ("sala", "Sala polivalente del sótano", "Multipurpose room in the basement"),
            ("garaje", "Garaje en el sótano", "Basement garage")]),
    CHILCHES,
    dict(slug="el-limonar", folder="limonar", name=("El Limonar",)*2),
]

DEVELOPMENT = ("En desarrollo", "In development")
CONCEPT_LABEL = ("Imágenes conceptuales", "Conceptual images")
STOREYS = [("baja", "Planta baja", "Ground floor"), ("primera", "Planta alta", "Upper floor"),
           ("sotano", "Sótano", "Basement")]


def active_concepts():
    for entry in CONCEPTS:
        directory = Path("img", entry["folder"])
        cover = entry.get("cover", "portada")
        if not (directory / (cover + ".jpg")).is_file():
            # Al retirar la portada tampoco se debe seguir publicando la ficha.
            target = Path("proyectos", entry["slug"], "index.html")
            if target.is_file() and 'class="concept-open"' in target.read_text():
                target.unlink()
            continue
        data = dict(entry, image=f'{entry["folder"]}/{cover}')
        for key, es, en in [("exterior", "Exterior", "Exterior"), ("interior", "Interior", "Interior")]:
            if key not in data:
                data[key] = [(p.stem, f"{es} de {entry['name'][0]}", f"{entry['name'][1]} · {en}")
                             for p in sorted(directory.glob(key + "-[0-9][0-9].jpg"))]
        data["plans"] = [row for row in STOREYS if (directory / (row[0] + ".jpg")).is_file()]
        if entry is CHILCHES:
            data["plans"] = CHILCHES_PLANS
        data.setdefault("status", DEVELOPMENT)
        data.setdefault("category", "desarrollo")
        data.setdefault("alt", entry["name"])
        data.setdefault("intro", ("Proyecto residencial en desarrollo.", "Residential project in development."))
        HIST_NAMES[entry["slug"]] = entry["name"][0]
        OG_ALT[data["image"]] = data["alt"][0] + " · Imagen conceptual"
        yield data


def project_card(project):
    return card(project["slug"] + "/", project["image"], t(*project["status"]), t(*project["name"]),
                t(*project["intro"]) + " " + t(*CONCEPT_LABEL) + ".",
                t("Descubrir el proyecto", "Explore the project"), cat=project["category"])


def project_whatsapp(project):
    es, en = project["name"]
    base = f"https://wa.me/{WA}?text="
    message = quote(f"Hola, me gustaría recibir más información sobre el proyecto {es}.")
    english = quote(f"Hello, I would like more information about the {en} project.")
    return f'href="{base}{message}" data-href-en="{base}{english}"'


def concept_image(stem, alt, lead=False, wide=False, group="concept"):
    label = (alt[0] + " · Imagen conceptual", alt[1] + " · Conceptual image")
    thumb = resized(stem, 178, "room", 74).split()[0]
    mobile = "90vw" if wide else "43vw"
    size = "100vw" if lead else f"(max-width:760px) {mobile}, min(54vw, 730px)"
    return (f'<a data-gal="{group}" data-preview="{thumb}" data-full="{{P}}img/{stem}.webp" '
            f'href="{{P}}img/{stem}.jpg" {localized_attr("aria-label", label)}>'
            f'{pic(stem, label, size, eager=lead, hero=lead)}</a>')


def concept_series(data, key, heading, copy):
    if not data[key]:
        return ""
    photos = "".join(concept_image(f'{data["folder"]}/{stem}', (es, en), wide=(i == 0 and len(data[key]) % 2))
                     for i, (stem, es, en) in enumerate(data[key]))
    lead = f'<p class="lead">{t(*data[copy])}</p>' if data.get(copy) else ""
    return f"""
<section class="concept-section wrap">
  <div class="head"><h2>{t(*heading)}</h2>{lead}</div>
  <div class="concept-photos {key}">{photos}</div>
</section>"""


def concept_plans(data):
    if not data["plans"]:
        return ""
    drawings = []
    for key, es, en in data["plans"]:
        caption = t(es, en)
        if data["slug"] == "casa-chilches":
            plan = chilches_plan(key, es, en)
            caption += f'<p>{t(*CHILCHES_LAYOUT[key])}</p>'
        else:
            plan = gallery_link(f'{data["folder"]}/{key}', (es, en), "concept-plans", focus=(.5, .49, .33))
        drawings.append(f'<figure>{plan}<figcaption>{caption}</figcaption></figure>')
    return f"""
<section class="wrap concept-section" id="planos">
  <div class="head"><h2>{t("Planos", "Floor plans")}</h2>
    <p class="lead">{t("Selecciona una planta para verla en detalle.", "Select a floor to see the layout in detail.")}</p>
  </div>
  <div class="concept-plans">{"".join(drawings)}</div>
</section>"""


def concept_page(data):
    name = t(*data["name"])
    where = data.get("place", "")
    chilches = data["slug"] == "casa-chilches"
    state = t(*data["status"]) + (" · " + where if where else "")
    subtitle = ""
    if chilches:
        state = t(*data["work"]) + " · " + t(*data["status"])
        subtitle = f'<p class="house-place">{data["subtitle"]}</p>'
    whatsapp = ("data-intent " if chilches else "") + project_whatsapp(data)
    explore = (f'<button type="button" class="btn" data-explore hidden aria-haspopup="dialog" aria-controls="studio">'
               f'{t("Explorar en 3D", "Explore in 3D")}</button>') if chilches else ""
    plans = f'<a class="text-link" href="#planos">{t("Ver planos","Floor plans")}</a>' if data["plans"] else ""
    content = f"""
<section class="concept-open">
  <div class="wrap">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}>
      <a href="../../">{t("Inicio","Home")}</a><span>/</span><a href="../">{t("Proyectos","Projects")}</a>
    </nav>
    <div class="concept-title"><div><h1>{name}</h1>{subtitle}</div><p>{state}</p></div>
  </div>
  <figure id="galeria">{concept_image(data["image"], data["alt"], True)}
    <figcaption>{t(*CONCEPT_LABEL)}</figcaption>
  </figure>
  <div class="wrap concept-intro">
    <p>{t(*data["intro"])}</p>
    <div class="row">
      {explore}<a class="btn solid" {whatsapp}>{t("Consultar por WhatsApp","Enquire on WhatsApp")}</a>
      <a class="text-link" href="#galeria" data-tour>{t("Ver galería","View gallery")}</a>
      {plans}
    </div>
  </div>
</section>
{chilches_facts() if chilches else ""}
{chilches_explorer() if chilches else ""}
{concept_series(data, "exterior", ("Exteriores", "Exteriors"), "landscape")}
{concept_series(data, "interior", ("Interiores", "Interiors"), "inside")}
{chilches_renders() if chilches else ""}
{concept_plans(data)}
{intent_dialog(None, "Casa Chilches") if chilches else ""}
<section class="wrap concept-contact">
  <h2>{name}</h2>
  <div class="row"><a class="btn solid" {whatsapp}>{t("Hablar por WhatsApp", "Chat on WhatsApp")}</a>
  <a class="text-link" href="../">{t("Todos los proyectos", "All projects")}</a></div>
</section>"""
    contact = f'<a class="wa" {whatsapp} aria-label="WhatsApp {PHONE}">{WA_ICON}</a>'
    place = where + " · " if where else ""
    titles = tuple(f"{title} · {place}Grupo SOMAR Properties" for title in data["name"])
    description = f'{data["name"][0]} · {state_text(data)}. {data["intro"][0]} Imágenes conceptuales.'
    return page(f'proyectos/{data["slug"]}/index.html', titles, description, content, data["image"], contact)


def state_text(data):
    return data["status"][0] + (" en " + data["place"] if data.get("place") else "")
