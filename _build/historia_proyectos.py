# Fichas de proyectos históricos de la familia. Se ejecuta desde trayectoria.py (exec) antes de la página principal.
F = lambda es, en: (t(es, en))

HP = [
 dict(slug="dona-julia-golf-resort", name="Doña Julia Golf Resort", hero="h-dj-lago",
  alt=("Lago y green del campo Doña Julia Golf con la sierra al fondo", "Lake and green at Doña Julia Golf with the mountains behind"),
  year="2002", kind=t("Promoción y urbanización", "Development and infrastructure"), place="Casares, Málaga",
  tag=t("Un resort de golf de 650 hectáreas entre Marbella y Sotogrande.", "A 650-hectare golf resort between Marbella and Sotogrande."),
  intro=[t("Doña Julia es el proyecto de mayor escala de la familia. Grupo Evemarina adquirió 650 hectáreas en la costa de Casares, a unos 150 metros de la playa. El plan para el conjunto contemplaba tres campos de golf, dos hoteles de lujo, un Town Center y unas 7.000 viviendas en dos fases.",
             "Doña Julia is the family’s largest project. Grupo Evemarina acquired 650 hectares on the Casares coast, about 150 metres from the beach. The master plan included three golf courses, two luxury hotels, a Town Center and around 7,000 homes in two phases."),
           t("Borca 2000, la constructora del grupo, y Pamasa ejecutaron la urbanización de la primera fase. En ella se construyeron también el campo de Doña Julia Golf Club y tres promociones propias. Ramos y Ramos supervisó todos los proyectos, incluidos los de otros promotores, para mantener una arquitectura de baja altura inspirada en los pueblos blancos.",
             "The group’s construction company, Borca 2000, worked with Pamasa on the infrastructure for the first phase. This phase also included the Doña Julia Golf Club course and three of the group’s own residential developments. Ramos y Ramos oversaw every project, including those by other developers, to maintain a consistent low-rise design inspired by Andalusia’s white villages.")],
  ficha=[(t("Ubicación", "Location"), t("Casares (Málaga), entre Estepona y Sotogrande", "Casares (Málaga), between Estepona and Sotogrande")),
         (t("Superficie", "Area"), "650 ha"), (t("Plan director", "Master plan"), t("≈ 7.000 viviendas · 3 campos de golf · 2 hoteles", "≈ 7,000 homes · 3 golf courses · 2 hotels")),
         (t("Golf", "Golf"), t("18 hoyos, par 72, abierto en 2005", "18 holes, par 72, open since 2005")),
         (t("Diseño del campo", "Course design"), "Antonio García Garrido"),
         (t("Papel de la familia", "Family's role"), t("Suelo, planeamiento, arquitectura, urbanización y promoción", "Land, planning, architecture, infrastructure and development"))],
  claves=[(t("El campo", "The course"), t("18 hoyos y unos 6.000 m en la ladera, con vistas al Mediterráneo y greens de 700 m² de media, algunos de más de 1.000 m².", "18 holes and about 6,000 m on the hillside, with Mediterranean views and greens averaging 700 m², some over 1,000 m².")),
          (t("Tres promociones propias", "Three developments by the group"), t("Viñas del Golf (61 apartamentos), Marina de Doña Julia (101) y El Patio de Doña Julia (54).", "Viñas del Golf (61 apartments), Marina de Doña Julia (101) and El Patio de Doña Julia (54).")),
          (t("Una sola arquitectura", "A common design language"), t("Baja edificabilidad, un máximo de dos o tres alturas y criterio común para todo el resort.", "Low density, two or three storeys at most and a common design code for the whole resort.")),
          (t("Hoy", "Today"), t("La primera fase está completa y el complejo reúne unas 2.000 viviendas junto al campo de golf.", "Phase one is complete and the resort has around 2,000 homes beside the golf course."))],
  gal=[("h-dj-costa", ("Vista aérea del resort hasta el mar", "Aerial view of the resort down to the sea"), "w2 h2"),
       ("h-dj-green", ("Green con vistas al Mediterráneo", "Green with Mediterranean views"), ""),
       ("h-donajulia", ("Viviendas frente al campo de golf", "Homes facing the golf course"), ""),
       ("h-dj-aereo", ("El campo de golf entre las promociones", "The golf course between the developments"), "w2"),
       ("h-dj-costa2", ("Doña Julia y la costa de Casares", "Doña Julia and the Casares coast"), "w2"),
       ("h-dj-campo", ("Calles del campo con vistas al mar", "Fairways with sea views"), "w2"),
       ("h-dj-litoral", ("El litoral entre Estepona y Sotogrande", "The coast between Estepona and Sotogrande"), "w4")]),

 dict(slug="hoyo-de-esparteros", name="Hoyo de Esparteros", hero="h-moneo",
  alt=("Infografía del hotel en el centro de Málaga", "Rendering of the hotel in central Málaga"),
  year="", kind=t("Hotel y oficinas", "Hotel and offices"), place=t("Centro de Málaga", "Central Málaga"),
  tag=t("Hotel, oficinas y aparcamiento en el centro de Málaga, con Rafael Moneo.", "A hotel, offices and parking in central Málaga, with Rafael Moneo."),
  intro=[t("Junto al Guadalmedina, en la unidad UA-36 del PEPRI Centro de Málaga, se proyectaron un hotel de 4 a 5 estrellas, dos edificios de oficinas y tres plantas bajo rasante. El estudio de Rafael Moneo, premio Pritzker, recibió el encargo del anteproyecto y de la dirección de obra.",
             "The plans for this site by the Guadalmedina River, in area UA-36 of Málaga’s historic centre plan, included a four- to five-star hotel, two office buildings and three underground levels. The practice of Pritzker Prize laureate Rafael Moneo was commissioned to prepare the preliminary design and oversee construction."),
           t("El proyecto tiene un convenio urbanístico firmado con el Ayuntamiento de Málaga. La modificación del plan sobre alturas en la ribera oriental del Guadalmedina está aprobada provisionalmente, con el visto bueno de Cultura de la Junta de Andalucía.",
             "The project has a planning agreement signed with Málaga City Council. The amendment to the plan on building heights along the eastern bank of the Guadalmedina has provisional approval, with the backing of the Andalusian regional culture department.")],
  ficha=[(t("Ubicación", "Location"), t("Hoyo de Esparteros, centro de Málaga", "Hoyo de Esparteros, central Málaga")),
         (t("Hotel", "Hotel"), t("9.115 m² de techo · planta baja + 8 + ático", "9,115 m² of floor space · ground floor + 8 floors + penthouse")),
         (t("Oficinas", "Offices"), t("1.378 m² de techo en 2 edificios", "1,378 m² of floor space in 2 buildings")),
         (t("Bajo rasante", "Below ground"), t("8.431 m² en 3 plantas", "8,431 m² on 3 levels")),
         (t("Aparcamiento", "Parking"), t("220 plazas y trasteros", "220 parking spaces and storage rooms")),
         (t("Arquitecto", "Architect"), "Rafael Moneo"), (t("Convenio", "Agreement"), t("Ayuntamiento de Málaga", "Málaga City Council"))],
  claves=[(t("El estudio de Rafael Moneo", "Rafael Moneo’s practice"), t("El encargo recayó en el arquitecto de la ampliación del Museo del Prado y la estación de Atocha.", "The commission went to the architect behind the Prado Museum extension and Atocha station.")),
          (t("Centro histórico", "Historic centre"), t("Una de las últimas grandes parcelas edificables del centro, a pocos minutos de la Alameda y el puerto.", "One of the last large buildable plots in the centre, minutes from the Alameda and the port.")),
          (t("Uso mixto", "Mixed use"), t("Hotel, oficinas y aparcamiento público en un mismo conjunto.", "Hotel, offices and public parking in one scheme."))],
  gal=[("h-mo-2", ("El hotel desde la calle", "The hotel from the street"), "w2 h2"),
       ("h-mo-plan", ("Planta del hotel", "Hotel floor plan"), "w2 h2")]),

 dict(slug="edificio-evemarina-las-palmas", name="Edificio Evemarina", hero="h-pelli",
  alt=("Boceto de la torre en Las Canteras", "Sketch of the tower on Las Canteras"),
  year="2007", kind=t("Residencial", "Residential"), place="Las Palmas de Gran Canaria",
  tag=t("Una torre en primera línea de Las Canteras, diseñada con César Pelli.", "A beachfront tower on Las Canteras, designed with César Pelli."),
  intro=[t("En 2007 Grupo Evemarina tenía la última parcela libre en primera línea del Paseo de Las Canteras, en Las Palmas de Gran Canaria, junto al Auditorio Alfredo Kraus y el centro comercial Las Arenas.",
             "In 2007, Grupo Evemarina owned the last undeveloped beachfront plot on the Paseo de Las Canteras in Las Palmas de Gran Canaria, next to the Alfredo Kraus Auditorium and Las Arenas shopping centre."),
           t("Junto a César Pelli, autor de las Torres Petronas, el grupo estudió una alternativa al edificio convencional de siete plantas. Su propuesta consistía en una o dos torres de 25 plantas. Así se liberaba suelo para un parque y equipamientos públicos sin aumentar la edificabilidad. El Ayuntamiento apoyaba la propuesta.",
             "The group worked with César Pelli, architect of the Petronas Towers, on an alternative to a conventional seven-storey block. The proposal for one or two 25-storey towers would free up land for a park and public facilities while keeping the same permitted floor area. The city council supported the proposal.")],
  ficha=[(t("Ubicación", "Location"), t("Calle Pavía, Paseo de Las Canteras", "Calle Pavía, Paseo de Las Canteras")),
         (t("Programa", "Programme"), t("≈ 300 viviendas, locales y garajes", "≈ 300 homes, retail and parking")),
         (t("Viviendas", "Homes"), "17.500 m²"), (t("Locales", "Retail"), "3.500 m²"),
         (t("Garajes", "Parking"), t("14.000 m² · 466 plazas", "14,000 m² · 466 spaces")),
         (t("Propuesta singular", "Tower proposal"), t("1 o 2 torres de 25 plantas", "1 or 2 towers of 25 storeys")),
         (t("Arquitecto", "Architect"), "César Pelli")],
  claves=[(t("La última parcela", "The last plot"), t("Primera línea de playa, en el punto social y cultural de la ciudad.", "Beachfront, at the city's social and cultural hub.")),
          (t("Espacio público", "Public space"), t("La altura de las torres permitía reservar suelo para un parque y equipamientos públicos.", "The height of the towers would leave room for a public park and amenities.")),
          (t("Presencia en Canarias", "Work in the Canary Islands"), t("La delegación de Las Palmas sumaba Residencial Tafira (87 viviendas), Edificio Neo (45) y el campo urbano Las Palmeras Golf.", "The Las Palmas branch also had Residencial Tafira (87 homes), Edificio Neo (45) and the Las Palmeras urban golf course."))],
  gal=[("h-pe-aerial", ("Vista aérea de la parcela en Las Canteras", "Aerial view of the plot on Las Canteras"), "w2 h2"),
       ("h-pe-aerial2", ("La parcela junto al Auditorio Alfredo Kraus", "The plot next to the Alfredo Kraus Auditorium"), "w2 h2")]),

 dict(slug="town-center-cartagena-golf", name="Cartagena Golf", hero="h-ca-terreno",
  alt=("Plan de ordenación del desarrollo sobre la foto aérea", "Master plan of the development over the aerial photo"),
  year="2012", kind=t("Urbanismo y arquitectura", "Planning and architecture"), place="Cartagena de Indias, Colombia",
  tag=t("Un desarrollo de golf completo en el Caribe colombiano, del plan urbanístico a la arquitectura.", "A golf development on Colombia’s Caribbean coast, from master planning to architectural design."),
  intro=[t("En 2012, Ramos y Ramos Arquitectos recibió el encargo de proyectar el Town Center y redactar el plan de ordenación de un desarrollo al norte de Cartagena de Indias. El plan abarcaba viviendas, campo de golf, casa club, zonas verdes y equipamientos.",
             "In 2012, Ramos y Ramos Arquitectos was commissioned to design the Town Center and draw up a master plan for a development north of Cartagena de Indias. The plan included homes, a golf course, a clubhouse, green spaces and public amenities."),
           t("El estudio imaginó calles arboladas y villas blancas con cubiertas de teja en torno al campo de golf. El diseño de inspiración mediterránea situaba 54 locales y una capilla entre plazas y soportales.",
             "The practice brought Mediterranean architecture to the tropics. The plan placed tree-lined streets and white villas with tiled roofs around the golf course. In the centre, the design grouped 54 retail units and a chapel around squares and covered walkways.")],
  ficha=[(t("Ubicación", "Location"), "Cartagena de Indias, Colombia"), (t("Año", "Year"), "2012"),
         (t("Arquitectura", "Architecture"), "Ramos y Ramos Arquitectos"),
         (t("Encargo", "Scope"), t("Plan de ordenación urbanística y Town Center", "Master plan and Town Center")),
         (t("Programa", "Programme"), t("Viviendas, golf, casa club, zonas verdes y centro comercial", "Homes, golf, clubhouse, green areas and retail centre")),
         ("Town Center", t("54 locales y capilla · ≈ 10.300 m² construidos", "54 units and a chapel · ≈ 10,300 m² built"))],
  claves=[(t("Plan completo", "Site plan"), t("Parcelación, viales, zonas verdes y equipamientos de todo el ámbito, con sus cuadros de superficies.", "Plots, roads, green areas and amenities for the whole site, with full area schedules.")),
          (t("Vivir en el golf", "Living on the golf course"), t("Villas y apartamentos organizados alrededor del campo y de lagos.", "Villas and apartments arranged around the course and its lakes.")),
          (t("Plaza central", "Central square"), t("Una plaza con gradas, fuentes y sombra como lugar de encuentro.", "A meeting place with steps, fountains and shade."))],
  gal=[("h-ca-vista", ("Vista aérea del barrio de villas junto al golf", "Aerial view of the villa quarter by the golf course"), "w2 h2"),
       ("h-ca-ordenacion", ("Plano de ordenación urbanística", "Master plan drawing"), "w2"),
       ("h-ca-ubicacion", ("Ubicación al norte de Cartagena de Indias", "Location north of Cartagena de Indias"), ""),
       ("h-ca-villas", ("Villas del desarrollo", "Villas in the development"), ""),
       ("h-ca-club", ("Zona comercial y casa club", "Retail area and clubhouse"), "w2"),
       ("h-cartagena", ("Dibujo de la plaza del Town Center", "Sketch of the Town Center square"), "w2"),
       ("h-ca-2", ("Acceso al Town Center", "Town Center entrance"), "w2"),
       ("h-ca-edif", ("Alzados de los edificios", "Building elevations"), "w2")]),

 dict(slug="cortijo-de-mazas", name="Cortijo de Mazas", hero="h-mazas",
  alt=("Chalés pareados de Cortijo de Mazas con jardín", "Semi-detached houses with gardens at Cortijo de Mazas"),
  year="", kind=t("Viviendas", "Homes"), place="Málaga",
  tag=t("Chalés pareados con jardín y vistas al mar en la zona alta de Málaga.", "Semi-detached houses with gardens and sea views in the hills of Málaga."),
  intro=[t("Macesa (Málaga Centro, S.A.) promovió estos chalés pareados en la calle Sierra de Gata, en la zona alta de Málaga. Cada vivienda tiene jardín propio y espacios abiertos a la luz.",
             "Macesa (Málaga Centro, S.A.) developed these semi-detached houses on Calle Sierra de Gata in the hills of Málaga. Each house has a private garden and bright living spaces."),
           t("Cada vivienda tiene unos 360 m² construidos, con 4 dormitorios, dos de ellos con terraza, 2 baños y un aseo con ducha. La distribución incluye salón-comedor, cocina, lavadero, sótano diáfano y solárium con vistas.",
             "Each home has around 360 m² of built area, with four bedrooms, two of them with terraces, two bathrooms and a shower room. There is also a living and dining room, a kitchen, a laundry room, an open-plan basement and a roof terrace with views.")],
  ficha=[(t("Ubicación", "Location"), t("C/ Sierra de Gata 50, Málaga", "C/ Sierra de Gata 50, Málaga")),
         (t("Tipología", "Type"), t("Chalés pareados con jardín", "Semi-detached houses with gardens")),
         (t("Dormitorios", "Bedrooms"), "4"), (t("Baños", "Bathrooms"), t("2 + aseo con ducha", "2 + shower room")),
         (t("Superficie", "Area"), t("≈ 360 m² construidos por vivienda", "≈ 360 m² built per home")),
         (t("Promotora", "Developer"), "Macesa · Málaga Centro, S.A.")],
  claves=[(t("Jardín delante y detrás", "Front and back gardens"), t("Zona ajardinada con distintas especies y patio privado.", "Landscaped gardens with a variety of plants and a private patio.")),
          (t("Calidades", "Specifications"), t("Mármol, climatización frío-calor, persianas eléctricas, pérgolas de madera y videoportero.", "Marble floors, heating and cooling, electric shutters, timber pergolas and video entry.")),
          (t("Vistas", "Views"), t("Solárium con vistas a la bahía de Málaga.", "A roof terrace overlooking the Bay of Málaga."))],
  gal=[("h-ma-2", ("Jardín trasero", "Back garden"), "w2 h2"),
       ("h-ma-vistas", ("Vistas desde el solárium", "View from the roof terrace"), "w2"),
       ("h-ma-render", ("Infografía de la promoción", "Rendering of the development"), ""),
       ("h-ma-salon", ("Salón-comedor", "Living and dining room"), ""),
       ("h-ma-jardin", ("Jardín delantero", "Front garden"), "w2"),
       ("h-ma-patio", ("Patio privado", "Private patio"), "w2")]),

 dict(slug="ciudad-de-la-salud", name=t("Ciudad de la Salud", "Health City"), hero=None, alt=None,
  year="", kind=t("Planeamiento", "Master planning"), place="Casares, Málaga",
  tag=t("Una ciudad sanitaria sostenible para toda la Costa del Sol.", "A sustainable healthcare complex for the Costa del Sol."),
  intro=[t("La propuesta abarcaba unos 7.000.000 m² en Casares, junto a Doña Julia y la autopista AP-7. El plan integraba un hospital y una universidad con espacios para congresos, hoteles, instalaciones deportivas, comercios, residencias e I+D.",
             "The plans for a healthcare complex covered about 7,000,000 m² in Casares, next to Doña Julia and the AP-7 motorway. The plan brought together a hospital, a university, conference facilities, hotels, sports grounds, shops, residences and research and development facilities."),
           t("La propuesta, planteada con el Ayuntamiento de Casares y la Junta de Andalucía, daría servicio a unos 2 millones de residentes y visitantes entre Málaga, Marbella y Algeciras.",
             "Casares Town Council and the Andalusian government were involved in the proposal, which would serve around 2 million residents and visitors between Málaga, Marbella and Algeciras.")],
  ficha=[(t("Superficie", "Area"), t("≈ 700 ha", "≈ 700 ha")), (t("Hospital", "Hospital"), t("Universitario, 1.000 camas · 300.000 m²", "University hospital, 1,000 beds · 300,000 m²")),
         (t("Campus", "Campus"), t("≈ 4.125 alumnos de Medicina, Farmacia y Enfermería", "≈ 4,125 students in Medicine, Pharmacy and Nursing")),
         (t("Congresos", "Conferences"), t("Palacio para 6.000 personas", "Venue for 6,000 people")),
         (t("Empleo", "Jobs"), t("≈ 4.000 empleos directos en el hospital", "≈ 4,000 direct jobs at the hospital")),
         (t("Población servida", "Population served"), t("≈ 2.000.000 personas", "≈ 2,000,000 people"))],
  claves=[(t("Sanidad y docencia", "Healthcare and education"), t("Hospital universitario y el primer campus sociosanitario privado, con escuelas internacionales de medicina como referencia.", "A university hospital and the first private health and social care campus, modelled on international medical schools.")),
          (t("Deporte y tecnología", "Sport and technology"), t("Centro de alto rendimiento con piscinas olímpicas y estadio, y un parque tecnológico sanitario de I+D+i.", "A high-performance sports centre with Olympic pools and a stadium, plus a health R&amp;D technology park.")),
          (t("Ciudad sostenible", "Sustainable city"), t("Depuradora propia, recogida neumática de residuos, transporte público interior y helipuerto.", "Its own water treatment plant, pneumatic waste collection, internal public transport and a heliport."))],
  gal=[]),
]

for h in HP:
    HIST_NAMES[h["slug"]] = h["name"] if "<span" not in h["name"] else h["slug"].replace("-", " ").title()
HIST_NAMES["trayectoria"] = "Trayectoria"

P = "../../"
for i, h in enumerate(HP):
    prv, nxt = HP[i - 1], HP[(i + 1) % len(HP)]
    crumbs = (f'<nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span>'
              f'<a href="../">{t("Trayectoria","Track record")}</a><span>/</span><span>{h["name"]}</span></nav>')
    meta = '<div class="hmeta">' + "".join(f"<span>{h[k]}</span>" for k in ("year", "kind", "place") if h[k]) + "</div>"
    img = f'<div class="ph hph rv">{pic(h["hero"], h["alt"], "(max-width:860px) 100vw, 50vw", eager=True)}</div>' if h["hero"] else ""
    hero = (f'<section class="hhero dark sub{" noimg" if not h["hero"] else ""}"><div class="wrap">'

            f'<div class="split"><div>{crumbs}<h1>{h["name"]}</h1><p class="lead" style="margin-top:22px">{h["tag"]}</p>{meta}</div>{img}</div></div></section>')
    ficha = "".join(f'<div><span>{k}</span><b>{v}</b></div>' for k, v in h["ficha"])
    claves = "".join(f'<div class="rv"><h3>{a}</h3><p>{b}</p></div>' for j, (a, b) in enumerate(h["claves"]))
    gal = "".join(gallery_link(s, a, "h", c) for s, a, c in h["gal"])
    gal_html = f'<section class="band" style="padding-top:0"><div class="wrap"><span class="label rv" style="margin-bottom:22px">{t("Imágenes del archivo", "Archive images")}</span><div class="mosaic rv">{gal}</div></div></section>' if gal else ""
    body = f'''{hero}
<section class="band"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="label">{t("El proyecto", "The project")}</span>{"".join(f'<p class="lead" style="margin-top:20px">{x}</p>' for x in h["intro"])}</div>
  <div><div class="ficha rv"><span class="label">{t("Ficha", "Fact file")}</span>{ficha}</div>{mini_map(h)}</div>
</div></section>
{gal_html}
<section class="band dark"><div class="wrap">
  <div class="head rv"><div><h2>{t("Claves del proyecto", "Project highlights")}</h2></div></div>
  <div class="specs">{claves}</div>
</div></section>
<section class="band"><div class="wrap"><nav class="pager rv" {localized_attr("aria-label", ("Otros proyectos históricos", "Other historical projects"))}>
  <a rel="prev" href="../{prv["slug"]}/"><span class="label">{t("Anterior","Previous")}</span><h3 style="margin-top:10px">{prv["name"]}</h3></a>
  <a rel="next" href="../{nxt["slug"]}/"><span class="label" style="justify-content:flex-end">{t("Siguiente","Next")}</span><h3 style="margin-top:10px">{nxt["name"]}</h3></a>
</nav>
<div class="row rv" style="margin-top:28px;justify-content:center"><a class="btn" href="../">{t("Toda la trayectoria", "Full track record")}</a><a class="btn solid" href="{P}proyectos/">{t("Proyectos actuales", "Current projects")}</a></div>
</div></section>
'''
    plain = h["name"] if "<span" not in h["name"] else "Ciudad de la Salud"
    desc_es = {"dona-julia-golf-resort": "Doña Julia Golf Resort (Casares): 650 ha, campo de golf de 18 hoyos y unas 7.000 viviendas planificadas por Grupo Evemarina, la empresa de la familia detrás de SOMAR.",
               "hoyo-de-esparteros": "Hoyo de Esparteros, Málaga: hotel, oficinas y 220 plazas de aparcamiento con anteproyecto de Rafael Moneo y convenio con el Ayuntamiento.",
               "edificio-evemarina-las-palmas": "Edificio Evemarina: torre residencial en Las Canteras (Las Palmas de Gran Canaria) diseñada con César Pelli para Grupo Evemarina (2007).",
               "town-center-cartagena-golf": "Cartagena Golf (Colombia): plan de ordenación urbanística y Town Center de un desarrollo de golf, proyectados por Ramos y Ramos Arquitectos en 2012.",
               "cortijo-de-mazas": "Cortijo de Mazas, Málaga: chalés pareados de 4 dormitorios con jardín, sótano y solárium, promovidos por Macesa.",
               "ciudad-de-la-salud": "Ciudad de la Salud, Casares: propuesta con hospital universitario de 1.000 camas, campus, congresos y parque tecnológico sobre unas 700 ha."}[h["slug"]]
    OG_ALT[h["hero"] or "h-dj-aerial"] = (h["alt"] or ("Vista aérea de Casares", ""))[0]
    pages.append(page(f"trayectoria/{h['slug']}/index.html", (f"{plain} · Trayectoria · Grupo SOMAR Properties",
                      f"{plain} · Our history · Grupo SOMAR Properties"),
                      desc_es, body, og=h["hero"] or "h-dj-aerial"))
