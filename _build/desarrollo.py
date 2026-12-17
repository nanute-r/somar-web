"""Fichas en desarrollo. La portada autorizada activa cada proyecto."""
from pathlib import Path
from urllib.parse import quote

ALMENDRALES_URL = "proyectos/los-almendrales/"
ALMENDRALES_VER = hashlib.md5(Path("assets/scene/almendrales.js").read_bytes()).hexdigest()[:8]
STOREYS = [("baja", "Planta baja", "Ground floor"), ("primera", "Planta alta", "Upper floor"),
           ("sotano", "Sótano", "Basement")]

CONCEPTS = [
    dict(slug="los-almendrales", folder="almendrales", name=("Los Almendrales",)*2,
         place="Montes de Málaga", cover="aerea",
         alt=("Vista aérea de la finca desde el suroeste", "Aerial view of the estate from the south-west"),
         intro=("Una villa mediterránea sobre la plataforma existente, con la piscina al sureste y la pista de pádel al norte.",
                "A Mediterranean villa on the existing hillside platform, with a pool to the south-east and a padel court to the north."),
         landscape=("Desde el portón, la avenida de adoquines sube entre olivos hasta la glorieta del pozo. Tras un muro encalado, la terraza se abre al sur, hacia la piscina desbordante y las colinas.",
                    "From the gate, a cobbled drive climbs through the olive grove to a turning circle around the stone well. Beyond a whitewashed wall, the terrace opens south towards the infinity pool and the hills."),
         inside=("La cal, la piedra clara y la madera acompañan el paso del salón al porche. En la planta alta, el dormitorio principal se abre a la terraza.",
                 "Limewash, pale stone and timber carry through from the living room to the veranda. Upstairs, the main bedroom opens onto the terrace."),
         exterior=[
            ("cenital", "Vista cenital con el norte arriba", "Overhead view, north at the top"),
            ("acceso", "Portón de madera y pinos junto al muro de caliza", "Timber gate and pines along the limestone wall"),
            ("olivar", "Avenida de adoquín entre olivos hacia la casa", "Cobbled drive lined with olive trees leading to the house"),
            ("glorieta", "Pozo de piedra frente a la puerta principal", "Stone well outside the front door"),
            ("piscina", "Piscina desbordante con vistas al sur", "Infinity pool looking south"),
            ("porche", "Terraza y comedor del porche al atardecer", "Terrace and outdoor dining on the veranda at sunset"),
            ("padel", "Pista de pádel entre olivos", "Padel court among olive trees"),
            ("noche", "Casa y jardín de noche desde el sur-suroeste", "House and garden at night from the south-south-west")],
         interior=[
            ("salon", "El salón abierto al porche", "Living room opening onto the veranda"),
            ("cocina", "La cocina y el comedor", "Kitchen and dining area"),
            ("dormitorio", "Dormitorio principal en la planta alta", "Main bedroom on the upper floor")],
         plans=[("implantacion", "Implantación", "Site plan"),
                ("explanacion", "Explanación", "Grading plan"),
                ("secciones", "Secciones del terreno", "Site sections"), *STOREYS]),
    CHILCHES,
    dict(slug="el-limonar", folder="limonar", name=("Villas El Limonar",)*2,
         place="El Limonar, Málaga", cover="portada",
         status=("Terminadas y vendidas", "Completed and sold"), category="anterior",
         alt=("Villa de El Limonar con piscina, porche y jardín", "El Limonar villa with pool, veranda and garden"),
         intro=("Tres villas contemporáneas en las colinas de El Limonar, el barrio residencial al este de Málaga donde la familia ya promovió La Alcabaleta. Están terminadas y vendidas. Cada una tiene jardín, piscina, solárium y sótano con garaje.",
                "Three contemporary villas on the hills of El Limonar, the residential area east of Málaga where the family previously developed La Alcabaleta. All three are completed and sold. Each has a garden, pool, roof terrace and basement garage."),
         landscape=("Volúmenes blancos con lamas oscuras, porches de madera y piscina frente al jardín. Desde la calle, un muro de piedra protege la intimidad de las tres casas.",
                    "White volumes with dark louvres, timber verandas and a pool facing the garden. From the street, a stone wall keeps the three homes private."),
         inside=("Salón, comedor y cocina con isla forman un único espacio abierto al porche. Arriba, tres dormitorios con baño; en la cubierta, un solárium con cocina exterior.",
                 "The living room, dining area and kitchen island share one open space facing the veranda. Upstairs are three bedrooms with bathrooms, and on the roof a terrace with an outdoor kitchen."),
         exterior=[
            ("exterior-01", "Las tres villas desde la calle", "The three villas from the street"),
            ("exterior-02", "Porche y piscina de la villa 1", "Villa 1 veranda and pool"),
            ("exterior-03", "La villa 2 al atardecer", "Villa 2 at dusk"),
            ("exterior-04", "Zona de estar exterior junto al jardín", "Outdoor lounge beside the garden"),
            ("exterior-05", "Pérgola y comedor exterior de la villa 2", "Villa 2 pergola and outdoor dining"),
            ("exterior-06", "Llegada a las villas", "Arriving at the villas")],
         interior=[
            ("interior-01", "Comedor y cocina abiertos al jardín", "Dining area and kitchen facing the garden"),
            ("interior-02", "Salón, comedor y cocina con isla", "Living room, dining area and kitchen island"),
            ("interior-03", "Dormitorio principal", "Main bedroom"),
            ("interior-04", "Dormitorio con salida a la terraza", "Bedroom with terrace access")],
         plans=[("parcela-1", "Villa 1 · Parcela", "Villa 1 · Plot"),
                ("parcela-2", "Villa 2 · Parcela", "Villa 2 · Plot"),
                ("parcela-3", "Villa 3 · Parcela", "Villa 3 · Plot"),
                ("sotano", "Villa 2 · Sótano", "Villa 2 · Basement"),
                ("baja", "Villa 2 · Planta baja", "Villa 2 · Ground floor"),
                ("primera", "Villa 2 · Planta alta", "Villa 2 · Upper floor"),
                ("solarium", "Villa 2 · Solárium", "Villa 2 · Roof terrace")]),
]

DEVELOPMENT = ("En desarrollo", "In development")
CONCEPT_LABEL = ("Imágenes conceptuales", "Conceptual images")


def almendrales_assets(prefix):
    # Solo esta ficha dirige la importación diferida de site.js al modelo por capas.
    scene = prefix + "assets/scene/"
    imports = {"imports": {scene + "chilches.js?v=" + ALMENDRALES_VER:
                           scene + "almendrales.js?v=" + ALMENDRALES_VER}}
    css = hashlib.md5(Path("assets/almendrales.css").read_bytes()).hexdigest()[:8]
    return (f'<link rel="stylesheet" href="{prefix}assets/almendrales.css?v={css}">'
            f'<script type="importmap">{json.dumps(imports)}</script>')


def almendrales_explorer(data):
    levels = [(-1, "Casa completa", "Whole house", "aerea.webp")]
    for i, key in enumerate(("sotano", "baja", "primera")):
        es, en = next((es, en) for stem, es, en in data["plans"] if stem == key)
        levels.append((i, es, en, key + ".webp"))
    # Sin import maps, reservar el lienzo en 2D para que el controlador común
    # muestre las vistas estáticas y no intente cargar un visor incompatible.
    return (model_explorer(data["folder"], data["name"][0], levels, ALMENDRALES_VER)
            + '<script>if(!HTMLScriptElement.supports?.("importmap"))document.querySelector("#studio canvas").getContext("2d")</script>')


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
        data["plans"] = entry.get("plans") or [row for row in STOREYS if (directory / (row[0] + ".jpg")).is_file()]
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


def camera_caption(number, alt):
    return f'<span class="camera">{number:02d}</span>{t(*alt)}'


def concept_image(stem, alt, lead=False, wide=False, group="concept", camera=None):
    label = (alt[0] + " · Imagen conceptual", alt[1] + " · Conceptual image")
    thumb = resized(stem, 178, "room", 74).split()[0]
    mobile = "90vw" if wide else "43vw"
    size = "100vw" if lead else f"(max-width:760px) {mobile}, min(54vw, 730px)"
    if camera:
        # La galería ampliada lee el pie en el idioma activo desde el alt.
        label = tuple(f"{camera:02d} · {text}" for text in label)
        if lead:
            size = "(min-width:1051px) min(65vw, 900px), 100vw"
        elif stem == "almendrales/noche":
            size = "min(90vw, 1340px)"
        elif wide:
            size = "(max-width:900px) 90vw, min(30vw, 430px)"
        else:
            size = "(max-width:620px) 90vw, min(45vw, 650px)"
    full = "jpg" if camera else "webp"
    link = (f'<a data-gal="{group}" data-preview="{thumb}" data-full="{{P}}img/{stem}.{full}" '
            f'href="{{P}}img/{stem}.jpg" {localized_attr("aria-label", label)}>'
            f'{pic(stem, label, size, eager=lead, hero=lead)}</a>')
    if camera and not lead:
        return f'<figure>{link}<figcaption>{camera_caption(camera, alt)}</figcaption></figure>'
    return link


def concept_series(data, key, heading, copy):
    if not data[key]:
        return ""
    wide = {0} if len(data[key]) % 2 else set()
    start = None
    if data["slug"] == "los-almendrales":
        # La cámara 01 es la portada. Las demás siguen el plano de implantación.
        start = 2 if key == "exterior" else 2 + len(data["exterior"])
    photos = "".join(concept_image(f'{data["folder"]}/{stem}', (es, en), wide=i in wide,
                                   camera=start + i if start else None)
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
    hint = ("Selecciona una planta para verla en detalle.", "Select a floor to see the layout in detail.")
    title = ("Planos", "Floor plans")
    if data["slug"] == "los-almendrales":
        title = ("Planos", "Site and floor plans")
        hint = ("Los números del plano de implantación corresponden a las vistas de la galería. Las cotas del terreno, referidas a la planta baja, son estimaciones que deberán confirmarse con un levantamiento topográfico.",
                "The numbers on the site plan match the views in the gallery. Ground levels are estimates relative to the ground floor and need to be confirmed by a topographical survey.")
    for key, es, en in data["plans"]:
        caption = t(es, en)
        if data["slug"] == "casa-chilches":
            plan = chilches_plan(key, es, en)
            caption += f'<p>{t(*CHILCHES_LAYOUT[key])}</p>'
        else:
            focus = (.55, .51, .24) if key == "implantacion" else (.5, .49, .33)
            plan = gallery_link(f'{data["folder"]}/{key}', (es, en), "concept-plans", focus=focus)
        drawings.append(f'<figure>{plan}<figcaption>{caption}</figcaption></figure>')
    return f"""
<section class="wrap concept-section" id="planos">
  <div class="head"><h2>{t(*title)}</h2>
    <p class="lead">{t(*hint)}</p>
  </div>
  <div class="concept-plans">{"".join(drawings)}</div>
</section>"""


def concept_page(data):
    name = t(*data["name"])
    where = data.get("place", "")
    chilches = data["slug"] == "casa-chilches"
    almendrales = data["slug"] == "los-almendrales"
    state = t(*data["status"]) + (" · " + where if where else "")
    subtitle = explorer = ""
    if chilches:
        state = t(*data["work"]) + " · " + t(*data["status"])
        subtitle = f'<p class="house-place">{data["subtitle"]}</p>'
        explorer = chilches_explorer()
    elif almendrales:
        explorer = almendrales_explorer(data)
    whatsapp = ("data-intent " if chilches else "") + project_whatsapp(data)
    explore = (f'<button type="button" class="btn" data-explore hidden aria-haspopup="dialog" aria-controls="studio">'
               f'{t("Explorar en 3D", "Explore in 3D")}</button>') if explorer else ""
    plans = f'<a class="text-link" href="#planos">{t("Ver planos","Floor plans")}</a>' if data["plans"] else ""
    caption = t(*CONCEPT_LABEL)
    if almendrales:
        caption = camera_caption(1, data["alt"]) + f'<span class="concept-label">{caption}</span>'
    content = f"""
<section class="concept-open">
  <div class="wrap">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}>
      <a href="../../">{t("Inicio","Home")}</a><span>/</span><a href="../">{t("Proyectos","Projects")}</a>
    </nav>
    <div class="concept-title"><div><h1>{name}</h1>{subtitle}</div><p>{state}</p></div>
  </div>
  <figure id="galeria">{concept_image(data["image"], data["alt"], True, camera=1 if almendrales else None)}
    <figcaption>{caption}</figcaption>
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
{explorer}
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
