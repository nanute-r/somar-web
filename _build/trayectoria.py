exec(open(os.path.join(ROOT, "_build", "historia_proyectos.py")).read())
SLUG = {"Doña Julia Golf Resort": "dona-julia-golf-resort", "Hoyo de Esparteros": "hoyo-de-esparteros", "Edificio Evemarina": "edificio-evemarina-las-palmas", "Cartagena Golf": "town-center-cartagena-golf", "Cortijo de Mazas": "cortijo-de-mazas"}
# Trayectoria: historia de la familia detrás de SOMAR. Se importa desde build.py (exec) con sus helpers.
TL = [
 ("1965", t("Nace el estudio", "The studio opens"),
  t("El arquitecto Eduardo Ramos Guerbós abre su estudio en Málaga. Proyecta colegios, hoteles, oficinas, viviendas y planes urbanísticos en toda la provincia de Málaga, de la costa a Ronda.",
    "Architect Eduardo Ramos Guerbós opens his practice in Málaga. His work includes schools, hotels, offices, homes and master plans across the province of Málaga, from the coast to Ronda.")),
 ("1971", "Pamasa",
  t("La familia impulsa Pamasa, una empresa malagueña de asfaltos y obra civil que sigue activa más de cincuenta años después.",
    "The family helps develop Pamasa, a Málaga asphalt and civil works company still active more than fifty years later.")),
 ("1992", "Ramos y Ramos",
  t("Borja y Luis Enrique Ramos toman el relevo del estudio, que pasa a llamarse Ramos y Ramos Arquitectos.",
    "Borja and Luis Enrique Ramos take over the studio, renamed Ramos y Ramos Arquitectos.")),
 ("2001", "Grupo Evemarina",
  t("Borja Ramos funda Grupo Evemarina: suelo, arquitectura, construcción y venta bajo un mismo techo, desde la compra del solar hasta la entrega de llaves.",
    "Borja Ramos founds Grupo Evemarina: land, architecture, construction and sales under one roof, from buying the plot to handing over the keys.")),
 ("2002", t("Doña Julia", "Doña Julia"),
  t("Arranca Doña Julia Golf Resort en Casares: 650 hectáreas entre Marbella y Sotogrande, con golf, hoteles y miles de viviendas.",
    "Doña Julia Golf Resort begins in Casares: 650 hectares between Marbella and Sotogrande, with golf, hotels and thousands of homes.")),
 ("2005", t("Escala nacional", "Across Spain"),
  t("Abre el campo Doña Julia Golf Club y el grupo trabaja desde Málaga, Sevilla, Madrid, Londres y Las Palmas.",
    "Doña Julia Golf Club opens and the group operates from Málaga, Seville, Madrid, London and Las Palmas.")),
 ("2007", t("Arquitectura de autor", "Signature architecture"),
  t("El proyecto de una torre residencial en primera línea de Las Canteras, en Las Palmas, reúne al equipo de la familia y a César Pelli.",
    "The family team works with César Pelli on a residential tower overlooking Las Canteras beach in Las Palmas.")),
 ("2012", t("Al otro lado del Atlántico", "Across the Atlantic"),
  t("Ramos y Ramos proyecta la ordenación urbanística y el Town Center de Cartagena Golf, en Cartagena de Indias (Colombia).",
    "Ramos y Ramos designs the master plan and Town Center of Cartagena Golf in Cartagena de Indias, Colombia.")),
 (t("Hoy", "Today"), "Grupo SOMAR Properties",
  t("La siguiente generación: el Edificio Museo junto al Museo Picasso de Málaga y las villas de El Campanario Golf en Estepona.",
    "The next generation takes on Edificio Museo beside Málaga’s Picasso Museum and the villas at El Campanario Golf in Estepona.")),
]

FEAT = [
 ("h-dj-lago", t("2002 · Promoción y urbanización", "2002 · Development"), "Doña Julia Golf Resort", t("Casares, Málaga", "Casares, Málaga"),
  t("650 ha frente al mar con campo de 18 hoyos de Antonio García Garrido, abierto en 2005, y promociones propias como Viñas del Golf, Marina y El Patio de Doña Julia.",
    "A 650 ha coastal development with an 18-hole golf course designed by Antonio García Garrido and opened in 2005. The group’s own projects include Viñas del Golf, Marina de Doña Julia and El Patio de Doña Julia."),
  ("Resort Doña Julia, Casares", "Doña Julia resort, Casares")),
 ("h-moneo", t("Hotel y oficinas", "Hotel and offices"), "Hoyo de Esparteros", t("Centro de Málaga", "Central Málaga"),
  t("Hotel de 4 a 5 estrellas, oficinas y 220 plazas de aparcamiento, con anteproyecto de Rafael Moneo (Premio Pritzker) y convenio con el Ayuntamiento.",
    "A proposed four- to five-star hotel, offices and 220 parking spaces, with a preliminary design by Pritzker Prize winner Rafael Moneo and an agreement with the city council."),
  ("Infografía del hotel de Hoyo de Esparteros", "Rendering of the Hoyo de Esparteros hotel")),
 ("h-pelli", t("2007 · Residencial", "2007 · Residential"), "Edificio Evemarina", t("Las Canteras, Las Palmas", "Las Canteras, Las Palmas"),
  t("Torre residencial en primera línea de Las Canteras, junto al Auditorio Alfredo Kraus, diseñada con César Pelli, autor de las Torres Petronas.",
    "A beachfront residential tower on Las Canteras, next to the Alfredo Kraus Auditorium, designed with César Pelli, architect of the Petronas Towers."),
  ("Boceto de la torre en Las Canteras", "Sketch of the tower on Las Canteras")),
 ("h-ca-terreno", t("2012 · Urbanismo y arquitectura", "2012 · Planning and architecture"), "Cartagena Golf", t("Cartagena de Indias, Colombia", "Cartagena de Indias, Colombia"),
  t("Plan de ordenación urbanística de un desarrollo de golf en el Caribe colombiano y su Town Center, de Ramos y Ramos Arquitectos.",
    "Master plan for a golf development on Colombia's Caribbean coast and its Town Center, by Ramos y Ramos Arquitectos."),
  ("Plan de Cartagena Golf sobre la foto aérea", "Cartagena Golf master plan over the aerial photo")),
 ("h-mazas", t("Viviendas", "Homes"), "Cortijo de Mazas", t("Málaga", "Málaga"),
  t("Viviendas pareadas con jardín, solárium y bodega en la zona alta de Málaga, promovidas por Macesa.",
    "Semi-detached homes with gardens, roof terraces and cellars in the hills of Málaga, developed by Macesa."),
  ("Viviendas de Cortijo de Mazas con jardín", "Homes with gardens at Cortijo de Mazas")),
]

ARCH = [
 ("Viñas del Golf", "Casares", "2006", t("61 apartamentos en primera línea de golf", "61 apartments overlooking the golf course"), "a-vinas"),
 ("Marina de Doña Julia", "Casares", "2006", t("101 apartamentos junto a la playa", "101 apartments near the beach"), "a-marina"),
 ("El Patio de Doña Julia", "Casares", "2006", t("54 apartamentos a pie de golf", "54 apartments on the golf course"), "a-patio"),
 ("La Hacienda de Mijas Golf", "Mijas", "2006", t("260 apartamentos y áticos en el Valle del Golf", "260 apartments and penthouses in the Golf Valley"), "a-hacienda"),
 ("Isla Carey", "Sotogrande", "2005", t("Áticos y dúplex sobre la marina", "Penthouses and duplexes on the marina"), "a-islacarey"),
 ("Altos de Montecastillo", "Jerez de la Frontera", "2006", t("339 apartamentos frente al golf", "339 apartments facing the golf course"), "a-montecastillo"),
 ("La Alcabaleta", t("El Limonar, Málaga", "El Limonar, Málaga"), "2006", t("30 chalés pareados de lujo", "30 luxury semi-detached houses"), "a-alcabaleta"),
 ("Residencial Brisamar", t("Benalmádena pueblo", "Benalmádena village"), "2006", t("183 viviendas con vistas al mar", "183 homes with sea views"), "a-brisamar"),
 ("Colina de la Luz", t("Tolox, Sierra de las Nieves", "Tolox, Sierra de las Nieves"), "2006", t("Viviendas de 1 a 3 dormitorios entre pueblos blancos", "Homes with one to three bedrooms among the white villages"), "a-colina"),
 ("Residencial Tafira", "Las Palmas", "2006", t("87 lofts y dúplex", "87 lofts and duplexes"), "a-tafira"),
 ("Edificio Neo", "Las Palmas", "2006", t("45 viviendas en la ciudad", "45 homes in the city"), "a-neo"),
 ("Las Palmeras Golf", "Las Palmas", "2005", t("Campo de golf urbano y centro de ocio", "Urban golf course and leisure centre"), "a-palmeras"),
 (t("Ciudad de la Salud", "Health City"), "Casares", "", t("Proyecto sanitario, docente y hotelero sobre 700 ha", "Healthcare, education and hotel project on 700 ha"), None),
 ("Cenes de la Vega", "Granada", "2006", t("Proyecto de 65 viviendas", "65-home project"), None),
 ("Edificio San Juan Bosco", "Málaga", "", t("Viviendas y trasteros", "Homes and storage rooms"), None),
 (t("Edificio Bahía", "Edificio Bahía"), t("Caleta de Vélez, Málaga", "Caleta de Vélez, Málaga"), "", t("6 viviendas y local comercial frente al puerto", "6 homes and a shop facing the harbour"), None),
]

COS = [
 ("1965", "Ramos y Ramos", t("Estudio de arquitectura familiar. Obra en Andalucía, Canarias y Colombia.", "Family architecture studio. Work in Andalusia, the Canary Islands and Colombia.")),
 ("1971", "Pamasa", t("Asfaltos, obra civil y conservación de carreteras en Málaga.", "Asphalt, civil works and road maintenance in Málaga.")),
 ("Macesa", "Málaga Centro", t("Promoción residencial en la ciudad de Málaga.", "Residential development in the city of Málaga.")),
 ("2007", "Antrasa", t("Traviesas de hormigón para ferrocarril, con planta en Jaén.", "Concrete railway sleepers, with a plant in Jaén.")),
]

PROJECTS = {p.key: p for p in project_index()}

P = "../"
def feature_card(i, project):
    img, tag, name, where, text, alt = project
    size = "min(43vw, 574px)" if i < 2 else "min(28vw, 370px)"
    sizes = "(max-width:680px) 90vw, (max-width:960px) 44vw, " + size
    photo = pic(img, alt, sizes, cls="tower" if img == "h-pelli" else "")
    return f'''<a class="hcard rv" href="{SLUG[name]}/">
      <div class="ph">{photo}</div>
      <div class="bd">
        <span class="label">{tag}</span>
        <h3>{name}</h3><span class="where">{where}</span><p>{text}</p>
        <span class="more">{t("Ver proyecto", "View project")}</span>
      </div>
    </a>'''


feat_html = "".join(feature_card(i, item) for i, item in enumerate(FEAT))

# Las primeras cuatro láminas ilustran el oficio. No se presentan como fotos históricas.
def history_strip():
    plates = ["delineacion", "trazado", "pabellon", "estructura"]
    archive = [
        ("h-dj-obra", ("Urbanización de Doña Julia junto al mar", "Development of Doña Julia by the sea")),
        ("h-dj-green", ("Green de Doña Julia frente al Mediterráneo", "Doña Julia green overlooking the Mediterranean")),
        ("h-pelli", ("Boceto de la torre en Las Canteras", "Sketch of the tower at Las Canteras")),
        ("h-ca-alzado", ("Dibujo de Cartagena Golf", "Drawing of Cartagena Golf")),
        ("r4-014", ("Villa 4 al atardecer en Campanario", "Villa 4 at dusk in Campanario")),
    ]
    items, nav = [], []
    for i, (year, name, text) in enumerate(TL):
        if i < len(plates):
            image = (f'<img src="{{P}}img/{plates[i]}.svg" alt="" class="plate" width="700" height="430" '
                     f'loading="lazy" decoding="async">')
        else:
            stem, alt = archive[i - len(plates)]
            crop = {"h-pelli": "tower", "h-dj-green": "green"}.get(stem, "")
            image = pic(stem, alt, "(max-width:740px) 90vw, min(49vw, 655px)", cls=crop)
        nav.append(f'<button type="button" aria-controls="hito-{i}">{year}</button>')
        major = i in (0, 4, len(TL) - 1)
        toggle = "" if major else f'<button class="milestone" hidden aria-expanded="false" aria-controls="text-{i} photo-{i}"></button>'
        items.append(f'''
          <li id="hito-{i}" class="{"major" if major else "minor"}">
            <div class="chron-copy"><b>{year}</b><h3>{name}{toggle}</h3><p id="text-{i}">{text}</p></div>
            <div class="chron-image" id="photo-{i}">{image}</div>
          </li>''')
    return f'''
<section class="history-flow dark" id="historia">
  <div class="chron-track">
    <div class="chron-pin wrap">
      <div class="chron-top">
        <h2>{t("Tres generaciones", "Three generations")}</h2>
        <div class="reel" aria-hidden="true"><div></div></div>
        <a href="#obra">{t("Ir a los proyectos", "Skip to projects")}</a>
      </div>
      <div class="years" role="group" {localized_attr("aria-label", ("Elegir un hito", "Choose a milestone"))} hidden>
        {"".join(nav)}
      </div>
      <div class="chron-book">
        <ol class="tl">{"".join(items)}
        </ol>
      </div>
    </div>
  </div>
</section>'''


ALINK = {"Viñas del Golf": "dona-julia-golf-resort", "Marina de Doña Julia": "dona-julia-golf-resort", "El Patio de Doña Julia": "dona-julia-golf-resort", "Residencial Tafira": "edificio-evemarina-las-palmas", "Las Palmeras Golf": "edificio-evemarina-las-palmas"}
def aname(n):
    if "Ciudad de la Salud" in n: return f'<a href="ciudad-de-la-salud/">{n}</a>'
    return f'<a href="{ALINK[n]}/">{n}</a>' if n in ALINK else n
def archive_anchor(name):
    return ' id="cenes-de-la-vega"' if name == "Cenes de la Vega" else ""


arch_html = "".join(f'<li{archive_anchor(n)}><span class="n">{aname(n)}</span><span class="w">{w}</span><span class="d">{d}</span><span class="y">{y}</span></li>' for n, w, y, d, im in ARCH if not im)
agrid_html = "".join(f'<figure class="acard" id="{im}">{gallery_link(im, (n if "<span" not in n else "Proyecto", n if "<span" not in n else "Project"), "arch", "")}<figcaption><b>{aname(n)}</b><span>{w}{" · " + y if y else ""}</span><em>{d}</em></figcaption></figure>' for n, w, y, d, im in ARCH if im)
cos_html = "".join(f'<div class="rv"><span class="label">{y}</span><h3>{n}</h3><p>{d}</p></div>' for y, n, d in COS)

# Incluir el dibujo en el HTML comprimido evita una petición crítica al abrir Trayectoria.
drawing_label = localized_attr("aria-label", ("Axonometría de la Villa 5 de Campanario Golf Villas",
                                              "Axonometric drawing of Villa 5 at Campanario Golf Villas"))
drawing = Path("img/axonometria.svg").read_text().replace("<svg ", f'<svg role="img" {drawing_label} ', 1)
body = f'''
<section class="legacy dark"><div class="wrap">
  <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><span>{t("Trayectoria","Track record")}</span></nav>
  <div class="legacy-front">
    <h1>{t("Sesenta años construyendo el sur", "Six decades in southern Spain")}</h1>
    <figure>
      {drawing}
      <figcaption>{t("Villa 5 · Dibujo de estudio", "Villa 5 · Study drawing")}</figcaption>
    </figure>
    <div>
      <p class="lead">{t("SOMAR es la generación más reciente de una familia de arquitectos y promotores malagueños. Detrás de cada hogar hay seis décadas de oficio.", "SOMAR is the latest generation of a family of architects and developers from Málaga. Behind every home are six decades of craftsmanship.")}</p>
      <div class="row"><a href="#historia">{t("Recorrer la historia", "Explore the timeline")}</a><a href="#mapa">{t("Ver mapa", "View map")}</a><a href="#archivo">{t("Ver el archivo", "View the archive")}</a></div>
    </div>
  </div>
  {stats([("1965", t("Primer estudio", "First studio")), ("3", t("Generaciones", "Generations")), ("650 ha", t("Doña Julia, Casares", "Doña Julia, Casares")), ("2", t("Países", "Countries"))])}
</div></section>

<section class="band legacy-intro"><div class="wrap split">
  <h2>{t("De un estudio de arquitectura a un grupo inmobiliario", "From an architecture studio to a property group")}</h2>
  <div><p class="lead">{t("Todo empezó en Málaga en 1965. La segunda generación tomó el relevo con Ramos y Ramos Arquitectos. En 2001 nació Grupo Evemarina, que reunía la compra de suelo, el proyecto, la construcción y la venta.", "It began in Málaga in 1965. The second generation took over with Ramos y Ramos Arquitectos. In 2001, Grupo Evemarina brought land acquisition, design, construction and sales together.")}</p>
  <p class="lead">{t("Después de trabajar en Andalucía, Madrid, Canarias y Colombia, la familia concentra hoy su actividad en la Costa del Sol, con pocos proyectos y patrimonio propio.", "After working in Andalusia, Madrid, the Canary Islands and Colombia, the family now focuses on a small number of projects and its own properties on the Costa del Sol.")}</p></div>
</div></section>

{history_strip()}

<section class="band dark" id="mapa"><div class="wrap">
  <div class="head"><h2>{t("Mapa de proyectos", "Project map")}</h2>
    <p class="lead">{t("Elige un proyecto para situarlo en el mapa y consultar su ficha o su imagen de archivo.",
                       "Choose a project to see its location and explore the project page or archive image.")}</p></div>
  {costa_map(P)}
</div></section>

<section class="band" id="obra"><div class="wrap">
  <div class="head rv"><div><h2>{t("Obra con firma", "Signature work")}</h2></div>
  <p class="lead">{t("Una selección de proyectos de la familia y sus empresas, entre ellos las colaboraciones con César Pelli y Rafael Moneo.", "Selected projects by the family and its companies, including collaborations with César Pelli and Rafael Moneo.")}</p></div>
  <div class="hcards">{feat_html}</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <div class="partners rv"><span class="label">{t("Hemos trabajado con", "We have worked with")}</span><ul>{"".join(f"<li><b>{n}</b><span>{r}</span></li>" for n, r in [("César Pelli", t("Arquitectura", "Architecture")), ("Rafael Moneo", t("Arquitectura · Pritzker", "Architecture · Pritzker")), ("Arcadia Design", t("Diseño hotelero", "Hotel design")), ("A. García Garrido", t("Diseño de golf", "Golf design")), ("Aymerich Golf", t("Gestión de golf", "Golf management"))])}</ul></div>
</div></section>
<section class="band" id="archivo" style="padding-top:0"><div class="wrap">
  <div class="head rv"><div><h2>{t("Más promociones y proyectos", "More developments and projects")}</h2></div></div>
  <div class="agrid rv" id="archive-images">{agrid_html}</div>
  <button hidden type="button" aria-expanded="false" aria-controls="archive-images archive-list" class="btn archive-toggle">
    <span class="more">{t("Ver todo el archivo", "View the full archive")}</span>
    <span class="less">{t("Reducir archivo", "Collapse archive")}</span>
  </button>
  <ul id="archive-list" class="arch rv" style="margin-top:40px">{arch_html}</ul>
</div></section>

<section class="band dark"><div class="wrap">
  <div class="head rv"><div><h2>{t("Empresas de la familia", "Family companies")}</h2></div>
  <p class="lead">{t("La familia trabaja en arquitectura, obra civil, promoción e industria. SOMAR cuenta con la experiencia de estas empresas y con sus colaboradores de confianza.", "The family works in architecture, civil engineering, property development and industry. SOMAR draws on the experience of these businesses and their trusted partners.")}</p></div>
  <div class="specs cos">{cos_html}</div>
</div></section>

{prensa(t)}

<section class="band"><div class="wrap split">
  <div class="rv"><h2 style="margin-top:16px">{t("La siguiente generación", "The next generation")}</h2>
  <p class="lead" style="margin-top:22px">{t("Hoy aplicamos la misma forma de trabajar en las villas frente al golf en Estepona y en el edificio histórico junto al Museo Picasso de Málaga.", "Today, the same approach guides our work on the villas beside the golf course in Estepona and the historic building next to Málaga’s Picasso Museum.")}</p>
  <div class="row" style="margin-top:26px"><a class="btn solid" href="{P}proyectos/campanario-golf-villas/">Campanario Golf Villas</a><a class="btn" href="{P}proyectos/edificio-museo/">{t("Edificio Museo", "Edificio Museo")}</a></div></div>
  <div class="ph rv" style="aspect-ratio:4/3">{pic("r5-014", ("Villa de Campanario Golf al atardecer", "Campanario Golf villa at dusk"), "(max-width:860px) 100vw, 50vw")}</div>
</div></section>
'''
pages.append(page("trayectoria/index.html", ("Trayectoria · 60 años de arquitectura y promoción · Grupo SOMAR Properties",
     "Our history · 60 years of architecture and property development · Grupo SOMAR Properties"),
     "La familia detrás de Grupo SOMAR: del estudio de arquitectura Ramos (1965) a Grupo Evemarina y Doña Julia Golf Resort, con proyectos junto a César Pelli y Rafael Moneo.", body, og="h-donajulia"))
