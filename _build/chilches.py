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
CHILCHES_URL = "proyectos/casa-chilches/"
CHILCHES_FAQ = [
    ("¿En qué consiste el proyecto de Casa Chilches?", "What does the Casa Chilches project involve?",
     "Es la reforma y ampliación de una casa en Chilches, Málaga. Está en obra. La parcela tiene unos 690 m² y la piscina privada mide 9 × 2,75 m.",
     "Casa Chilches is a renovation and extension in Chilches, Málaga. Work is underway. The plot is approximately 690 m² and the private pool measures 9 × 2.75 m."),
    ("¿Cómo se distribuye la casa?", "How is the house laid out?",
     "Tiene unos 190 m² interiores en dos plantas, con tres dormitorios, tres baños y un aseo.",
     "Approximately 190 m² of interior space spans two floors, with three bedrooms, three bathrooms and a guest WC."),
]


def chilches_schema(url, image):
    return {
        "@type": "SingleFamilyResidence", "name": "Casa Chilches", "url": url, "image": image,
        "address": {"@type": "PostalAddress", "addressLocality": "Chilches",
                    "addressRegion": "Málaga", "addressCountry": "ES"},
        "numberOfBedrooms": 3, "numberOfFullBathrooms": 3, "numberOfPartialBathrooms": 1,
        "floorSize": {"@type": "QuantitativeValue", "value": 190, "unitCode": "MTK",
                      "description": "Superficie interior aproximada"},
        "description": "Reforma y ampliación en obra. Dos plantas sobre una parcela de unos 690 m².",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "Piscina privada de 9 × 2,75 m", "value": True}],
    }


def chilches_facts():
    fields = [
        ("≈ 190 m²", "Interiores", "Interior"), ("≈ 690 m²", "Parcela", "Plot"),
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
