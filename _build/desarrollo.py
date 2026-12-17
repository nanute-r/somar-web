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
         alt=("Vista aérea de Los Almendrales con la casa y la piscina sobre el olivar",
              "Aerial view of Los Almendrales with the house and pool above the olive grove"),
         intro=("Una villa mediterránea sobre la plataforma existente, con la piscina al sur y la pista de pádel al norte.",
                "A Mediterranean villa on the existing hillside platform, with a pool to the south and a padel court to the north."),
         landscape=("Desde el portón sur, un camino de adoquines atraviesa el olivar y rodea la casa por el oeste, junto al muro de caliza. Un pozo de piedra preside la glorieta de entrada. Al sur, la terraza se abre a la piscina desbordante y al olivar que se conserva.",
                    "From the south gate, a cobbled drive winds through the olive grove and along the limestone wall west of the house. A stone well sits at the centre of the entrance courtyard. The south-facing terrace overlooks the infinity pool and the existing olive grove."),
         inside=("La cal, la piedra clara y la madera acompañan el paso del salón al porche. En la planta alta, el dormitorio principal se abre a la terraza.",
                 "Limewash, pale stone and timber carry through from the living room to the veranda. Upstairs, the main bedroom opens onto the terrace."),
         exterior=[
            ("horizonte", "La villa y las laderas al atardecer", "The villa and surrounding hills at sunset"),
            ("acceso", "Portón de madera entre pilares de piedra caliza en el acceso sur", "Timber gate between limestone pillars at the southern entrance"),
            ("olivar", "Camino de adoquines de piedra entre los olivos", "Stone-paved drive through the olive grove"),
            ("glorieta", "Pozo de piedra y arco de forja en la glorieta de entrada", "Stone well with a wrought-iron arch in the entrance courtyard"),
            ("piscina", "Piscina desbordante desde la terraza a la luz de la tarde", "Infinity pool seen from the terrace in the afternoon light"),
            ("porche", "El comedor del porche al anochecer", "Outdoor dining on the veranda at dusk"),
            ("padel", "Pista de pádel entre olivos", "Padel court among olive trees"),
            ("noche", "Fachada sur de noche desde el olivar", "South façade at night from the olive grove")],
         interior=[
            ("salon", "El salón abierto al porche", "Living room opening onto the veranda"),
            ("cocina", "Cocina y comedor", "Kitchen and dining area"),
            ("dormitorio", "Dormitorio principal en la planta alta", "Main bedroom on the upper floor")],
         plans=[("implantacion", "Implantación", "Site plan"), *STOREYS]),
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


def concept_image(stem, alt, lead=False, wide=False, group="concept"):
    label = (alt[0] + " · Imagen conceptual", alt[1] + " · Conceptual image")
    thumb = resized(stem, 178, "room", 74).split()[0]
    mobile = "90vw" if wide else "43vw"
    size = "100vw" if lead else f"(max-width:760px) {mobile}, min(54vw, 730px)"
    full = "jpg" if stem.startswith("almendrales/") else "webp"
    span = " data-wide" if wide and stem.startswith("almendrales/") else ""
    return (f'<a data-gal="{group}"{span} data-preview="{thumb}" data-full="{{P}}img/{stem}.{full}" '
            f'href="{{P}}img/{stem}.jpg" {localized_attr("aria-label", label)}>'
            f'{pic(stem, label, size, eager=lead, hero=lead)}</a>')


def concept_series(data, key, heading, copy):
    if not data[key]:
        return ""
    wide = {0} if len(data[key]) % 2 else set()
    if data["slug"] == "los-almendrales" and key == "exterior":
        # Mantener completos los pilares del portón y el frente de la piscina en móvil.
        wide = {i for i, (stem, *_) in enumerate(data[key])
                if stem in {"horizonte", "acceso", "piscina", "noche"}}
    photos = "".join(concept_image(f'{data["folder"]}/{stem}', (es, en), wide=i in wide)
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
        hint = ("El proyecto prevé aparcamiento exterior para visitas y una rampa al garaje del sótano. Amplía el plano de implantación o cualquiera de las tres plantas.",
                "The design includes outdoor visitor parking and a ramp to the basement garage. Select the site plan or any of the three floor plans for a closer look.")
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
