"""Casa Chilches. Selección de datos públicos del proyecto y series de imágenes."""
CHILCHES = dict(
    slug="casa-chilches", folder="casa-chilches", name=("Casa Chilches",)*2,
    place="Chilches, Málaga", subtitle="Chilches · Axarquía, Málaga", cover="anochecer",
    status=("En obra", "Under construction"), category="obra",
    work=("Reforma y ampliación", "Renovation and extension"),
    alt=("Casa Chilches y la piscina iluminada al anochecer", "Casa Chilches and the illuminated pool at dusk"),
    intro=("Una casa mediterránea de dos plantas abierta al jardín y al mar.",
           "A two-storey Mediterranean home opening onto the garden and the sea."),
    exterior=[
        ("jardin", "La fachada desde el jardín", "Garden façade"),
        ("piscina", "Piscina de gres gris verdoso", "Grey-green tiled swimming pool"),
        ("porche", "Comedor bajo el porche de travertino", "Dining area under the travertine porch"),
        ("terraza", "Vista al mar desde la terraza", "Sea view from the terrace"),
    ],
    landscape=("El porche prolonga el salón hacia el jardín. Los pilares de travertino enmarcan la piscina, revestida de gres gris verdoso.",
               "The veranda extends the living room into the garden. Travertine columns frame the pool and its grey-green tiles."),
    interior=[
        ("salon", "Salón con vistas al jardín", "Living room overlooking the garden"),
        ("cocina", "Isla de travertino y cocina en madera clara", "Travertine island and light timber kitchen"),
        ("comedor-exterior", "Comedor junto a la cocina", "Dining space beside the kitchen"),
        ("dormitorio", "Dormitorio con salida al exterior", "Bedroom opening outdoors"),
        ("estudio", "Estudio de la planta alta", "Upstairs study"),
    ],
    inside=("La cocina combina madera clara mate y travertino. La carpintería de aluminio oscuro dibuja el límite entre la casa y el exterior.",
            "The kitchen pairs light matt timber with travertine. Dark aluminium frames mark the threshold between the house and garden."),
)
CHILCHES_PLANS = [("baja", "Planta baja", "Ground floor"), ("alta", "Planta alta", "Upper floor")]
CHILCHES_LAYOUT = {
    "baja": ("El salón y dos dormitorios dan al porche. Junto a la cocina y el comedor se sitúa el tercer dormitorio, con baño propio.",
             "The living room and two bedrooms face the veranda. The third bedroom has its own bathroom beside the kitchen and dining area."),
    "alta": ("El estudio se abre al porche y la terraza. El aseo queda junto a la escalera.",
             "The study opens onto a covered veranda and an open terrace. The guest WC is beside the stairs."),
}
CHILCHES_URL = "proyectos/casa-chilches/"
CHILCHES_FAQ = [
    ("¿En qué consiste el proyecto de Casa Chilches?", "What does the Casa Chilches project involve?",
     "Es la reforma y ampliación de una casa en Chilches, Málaga. Está en obra. La parcela tiene unos 700 m² y la piscina privada mide 9 × 2,75 m.",
     "Casa Chilches is a renovation and extension in Chilches, Málaga. Work is underway. The plot is approximately 700 m² and the private pool measures 9 × 2.75 m."),
    ("¿Cómo se distribuye la casa?", "How is the house laid out?",
     "Tiene unos 270 m² interiores en dos plantas, con tres dormitorios, tres baños y un aseo.",
     "Approximately 270 m² of interior space spans two floors, with three bedrooms, three bathrooms and a guest WC."),
]


def chilches_schema(url, image):
    return {
        "@type": "SingleFamilyResidence", "name": "Casa Chilches", "url": url, "image": image,
        "address": {"@type": "PostalAddress", "addressLocality": "Chilches",
                    "addressRegion": "Málaga", "addressCountry": "ES"},
        "numberOfBedrooms": 3, "numberOfFullBathrooms": 3, "numberOfPartialBathrooms": 1,
        "floorSize": {"@type": "QuantitativeValue", "value": 270, "unitCode": "MTK",
                      "description": "Superficie interior aproximada"},
        "description": "Reforma y ampliación en obra. Dos plantas sobre una parcela de unos 700 m².",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "Piscina privada de 9 × 2,75 m", "value": True}],
    }


def chilches_facts():
    fields = [
        ("≈ 270 m²", "Interiores", "Interior"), ("≈ 700 m²", "Parcela", "Plot"),
        ("2", "Plantas", "Floors"), ("3", "Dormitorios", "Bedrooms"),
        (t("3 + aseo", "3 + WC"), "Baños", "Bathrooms"),
        (t("9 × 2,75 m", "9 × 2.75 m"), "Piscina privada", "Private pool"),
    ]
    rows = "".join(f'<div><dt>{t(es,en)}</dt><dd>{value}</dd></div>' for value, es, en in fields)
    return f'<dl class="wrap house-specs">{rows}</dl>'


def chilches_renders():
    scenes = [
        ("render-jardin", "Fachada desde el jardín", "Garden façade"),
        ("render-salon", "Salón hacia el mar", "Living room facing the sea"),
        ("render-cocina", "Cocina con isla", "Kitchen with island"),
        ("jardin", "Jardín y piscina", "Garden and pool"),
        ("atardecer", "Fachada al atardecer", "Façade at sunset"),
        ("noche", "Iluminación nocturna", "Night lighting"),
        ("porche", "Porche", "Veranda"),
        ("comedor-exterior", "Comedor exterior", "Outdoor dining area"),
        ("salon", "Salón", "Living room"),
        ("cocina", "Cocina", "Kitchen"),
        ("dormitorio", "Dormitorio", "Bedroom"),
        ("estudio", "Estudio", "Study"),
        ("terraza", "Terraza", "Terrace"),
    ]
    tiles = [concept_image("casa-chilches/maqueta/" + stem, (es, en), group="maqueta")
             for stem, es, en in scenes]
    return f"""
<section class="concept-section wrap scale-model">
  <div class="head"><h2>{t("Maqueta", "Scale model")}</h2>
  <p class="lead">{t("Imágenes conceptuales del modelo en Blender.", "Conceptual images from the Blender model.")}</p></div>
  <div class="render-grid">{"".join(tiles[:3])}</div>
  <details><summary>{t("Más vistas de la maqueta", "More model views")}</summary>
    <div class="render-grid">{"".join(tiles[3:])}</div>
  </details>
</section>"""


def chilches_plan(key, es, en):
    stem = "img/casa-chilches/plantas/planta-" + key
    # Conservar los rótulos y la transparencia del original en el visor.
    with Image.open(stem + ".webp") as original:
        w, h = original.size
        thumb = stem + "-mini.webp"
        if not os.path.exists(thumb):
            original.thumbnail((900, 670), Image.Resampling.LANCZOS)
            original.save(thumb, quality=88, method=6)
    label = localized_attr("aria-label", ("Ampliar plano · " + es, "Enlarge plan · " + en))
    return f'''<a data-gal="concept-plans" data-full="{{P}}{stem}.webp" href="{{P}}{stem}.webp"
        data-focus=".5 .5 .45" {label}>
      <img loading="lazy" decoding="async" src="{{P}}{thumb}" width="{w}" height="{h}" {localized_attr("alt",(es,en))}>
      <span class="enlarge">{t("Ampliar plano", "Enlarge plan")}</span>
    </a>'''

def chilches_explorer():
    levels = [
        (-1, "Casa completa", "Whole house", "maqueta/render-jardin.webp"),
        (0, "Planta baja", "Ground floor", "plantas/planta-baja.webp"),
        (1, "Planta alta", "Upper floor", "plantas/planta-alta.webp"),
    ]
    version = hashlib.md5(Path("assets/scene/chilches.js").read_bytes()).hexdigest()[:8]
    return model_explorer("casa-chilches", "Casa Chilches", levels, version)


def model_explorer(folder, name, levels, version):
    """Diálogo de las maquetas GLB y sus vistas estáticas de respaldo."""
    buttons = "".join(
        f'<button type="button" data-floor="{i}" data-still="{{P}}img/{folder}/{still}" '
        f'aria-pressed="{str(i == -1).lower()}">{t(es,en)}</button>' for i, es, en, still in levels
    )
    return f"""
<dialog class="studio" id="studio" aria-labelledby="studio-title"
        data-model="{{P}}img/{folder}/modelo/" data-version="{version}">
  <div class="studio-head">
    <div class="studio-title"><h2 id="studio-title">{name}</h2>{share_link()}</div>
    <div class="studio-levels" role="group" {localized_attr("aria-label", ("Planta", "Floor"))}>{buttons}</div>
    <button type="button" class="studio-close" autofocus {localized_attr("aria-label", ("Cerrar", "Close"))}>×</button>
  </div>
  <div class="model-space">
    <p role="status">{t("Preparando la maqueta…", "Preparing the model…")}</p>
    <img class="studio-still" alt="" hidden>
    <canvas hidden tabindex="0" aria-describedby="studio-help" {localized_attr("aria-label", ("Maqueta 3D de " + name, name + " 3D model"))}></canvas>
  </div>
  <div class="studio-tools" hidden>
    <button type="button" class="overhead" aria-pressed="false">
      <svg width="19" height="19" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M2 2h16v16H2z M8 2v7H2 M8 18v-4 M13 10h5"/></svg>
      {t("Vista cenital", "Top view")}
    </button>
    <div class="magnify">
      <button type="button" data-zoom="out" {localized_attr("aria-label", ("Alejar", "Zoom out"))}>−</button>
      <button type="button" data-zoom="reset">{t("Centrar", "Reset")}</button>
      <button type="button" data-zoom="in" {localized_attr("aria-label", ("Acercar", "Zoom in"))}>+</button>
    </div>
  </div>
  <p hidden class="studio-fallback">{t("Vista estática", "Static view")} · <a href="#planos">{t("Ver planos", "View floor plans")}</a></p>
  <p id="studio-help">
    {t("Arrastra para girar. Usa dos dedos para acercar o desplazar.", "Drag to rotate. Use two fingers to zoom or pan.")}
    <span class="sr">{t("Flechas para girar, Mayús y flechas para desplazar, + y − para ampliar o reducir, Inicio para centrar.",
                         "Use arrows to rotate, Shift and arrows to pan, + and − to zoom, Home to reset.")}</span>
  </p>
  <p class="studio-caption">{t("Modelo orientativo del proyecto", "Illustrative project model")}</p>
</dialog>"""
