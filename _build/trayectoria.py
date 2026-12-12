exec(open(os.path.join(ROOT, "_build", "historia_proyectos.py")).read())
SLUG = {"Doña Julia Golf Resort": "dona-julia-golf-resort", "Park Hyatt Casares": "park-hyatt-casares", "Hoyo de Esparteros": "hoyo-de-esparteros", "Edificio Evemarina": "edificio-evemarina-las-palmas", "Town Center Cartagena Golf": "town-center-cartagena-golf", "Cortijo de Mazas": "cortijo-de-mazas"}
# Trayectoria: historia de la familia detrás de SOMAR. Se importa desde build.py (exec) con sus helpers.
TL = [
 ("1965", t("Nace el estudio", "The studio opens"),
  t("El arquitecto Eduardo Ramos Guerbos abre su estudio en Málaga: colegios, hoteles, oficinas, viviendas y planes urbanísticos en toda la Costa del Sol.",
    "Architect Eduardo Ramos Guerbos opens his practice in Málaga: schools, hotels, offices, homes and master plans across the Costa del Sol.")),
 ("1971", "Pamasa",
  t("La familia impulsa Pamasa, empresa malagueña de asfaltos y obra civil que sigue activa más de cincuenta años después.",
    "The family drives Pamasa, a Málaga asphalt and civil works company still active more than fifty years later.")),
 ("1992", "Ramos y Ramos",
  t("Borja y Luis Enrique Ramos toman el relevo del estudio, que pasa a llamarse Ramos y Ramos Arquitectos.",
    "Borja and Luis Enrique Ramos take over the studio, renamed Ramos y Ramos Arquitectos.")),
 ("2001", "Grupo Evemarina",
  t("Borja Ramos funda Grupo Evemarina: suelo, arquitectura, construcción y venta bajo un mismo techo, de la compra del solar a la entrega de llaves.",
    "Borja Ramos founds Grupo Evemarina: land, architecture, construction and sales under one roof, from buying the plot to handing over the keys.")),
 ("2002", t("Doña Julia", "Doña Julia"),
  t("Arranca Doña Julia Golf Resort en Casares: 650 hectáreas entre Marbella y Sotogrande, con golf, hotel Hyatt y miles de viviendas.",
    "Doña Julia Golf Resort begins in Casares: 650 hectares between Marbella and Sotogrande, with golf, a Hyatt hotel and thousands of homes.")),
 ("2005", t("Escala nacional", "National scale"),
  t("Abre el campo Doña Julia Golf Club y el grupo trabaja desde Málaga, Sevilla, Madrid, Londres y Las Palmas.",
    "Doña Julia Golf Club opens and the group works from Málaga, Sevilla, Madrid, London and Las Palmas.")),
 ("2007", t("Arquitectura de autor", "Signature architecture"),
  t("Torre en Las Canteras (Las Palmas) diseñada con César Pelli, y al año siguiente hotel en el centro de Málaga con Rafael Moneo.",
    "A tower on Las Canteras (Las Palmas) designed with César Pelli, followed a year later by a hotel in central Málaga with Rafael Moneo.")),
 ("2009", t("La crisis", "The crisis"),
  t("La crisis financiera paraliza el sector inmobiliario español y cierra el ciclo de Evemarina. Parte de sus proyectos quedan sin terminar; la familia vuelve a su origen: la arquitectura y los proyectos a escala humana.",
    "The financial crisis halts the Spanish property sector and closes the Evemarina chapter. Some of its projects are left unfinished; the family returns to its roots: architecture and human-scale projects.")),
 ("2012", t("Al otro lado del Atlántico", "Across the Atlantic"),
  t("Ramos y Ramos proyecta el Town Center de Cartagena Golf, en Cartagena de Indias (Colombia).",
    "Ramos y Ramos designs the Cartagena Golf Town Center in Cartagena de Indias, Colombia.")),
 (t("Hoy", "Today"), "Grupo SOMAR Properties",
  t("La siguiente generación: el Edificio Museo junto al Museo Picasso de Málaga y las villas de El Campanario Golf en Estepona.",
    "The next generation: the Museo building next to Málaga's Picasso Museum and the villas at El Campanario Golf in Estepona.")),
]

FEAT = [
 ("h-donajulia", t("2002 · Promoción y urbanización", "2002 · Development"), "Doña Julia Golf Resort", t("Casares, Málaga", "Casares, Málaga"),
  t("650 ha frente al mar con campo de 18 hoyos de Antonio García Garrido, abierto en 2005, y promociones propias como Viñas del Golf, Marina y El Patio de Doña Julia.",
    "650 ha by the sea with an 18-hole course by Antonio García Garrido, open since 2005, and in-house developments such as Viñas del Golf, Marina and El Patio de Doña Julia."),
  ("Resort Doña Julia, Casares", "Doña Julia resort, Casares")),
 ("h-hyatt", t("2006 · Hotel", "2006 · Hotel"), "Park Hyatt Casares", t("Doña Julia, Casares", "Doña Julia, Casares"),
  t("Resort de golf y spa proyectado con Hyatt y Arcadia Design. No llegó a abrir con Evemarina; hoy el edificio se transforma en el Conrad Costa del Sol, de otros promotores.",
    "A golf and spa resort planned with Hyatt and Arcadia Design. It never opened under Evemarina; today the building is being turned into the Conrad Costa del Sol by other developers."),
  ("Dibujo del hotel resort en Doña Julia", "Sketch of the resort hotel at Doña Julia")),
 ("h-moneo", t("2008 · Hotel y oficinas", "2008 · Hotel and offices"), "Hoyo de Esparteros", t("Centro de Málaga", "Central Málaga"),
  t("Hotel de 4 a 5 estrellas, oficinas y 220 plazas de aparcamiento, con anteproyecto de Rafael Moneo (Premio Pritzker) y convenio con el Ayuntamiento.",
    "A 4–5 star hotel, offices and 220 parking spaces, with a preliminary design by Rafael Moneo (Pritzker Prize) and an agreement with the city council."),
  ("Infografía del hotel de Hoyo de Esparteros", "Rendering of the Hoyo de Esparteros hotel")),
 ("h-pelli", t("2007 · Residencial", "2007 · Residential"), "Edificio Evemarina", t("Las Canteras, Las Palmas", "Las Canteras, Las Palmas"),
  t("Torre residencial en primera línea de Las Canteras, junto al Auditorio Alfredo Kraus, diseñada con César Pelli, autor de las Torres Petronas.",
    "A beachfront residential tower on Las Canteras, next to the Alfredo Kraus Auditorium, designed with César Pelli, architect of the Petronas Towers."),
  ("Boceto de la torre en Las Canteras", "Sketch of the tower on Las Canteras")),
 ("h-cartagena", t("2012 · Arquitectura", "2012 · Architecture"), "Town Center Cartagena Golf", t("Cartagena de Indias, Colombia", "Cartagena de Indias, Colombia"),
  t("Centro comercial y de ocio para un desarrollo de golf en el Caribe colombiano, proyectado por Ramos y Ramos Arquitectos.",
    "A retail and leisure centre for a golf development on Colombia's Caribbean coast, designed by Ramos y Ramos Arquitectos."),
  ("Dibujo del Town Center de Cartagena Golf", "Sketch of the Cartagena Golf Town Center")),
 ("h-mazas", t("2008 · Viviendas", "2008 · Homes"), "Cortijo de Mazas", t("Málaga", "Málaga"),
  t("Viviendas pareadas con jardín, solárium y bodega en la zona alta de Málaga, promovidas por Macesa.",
    "Semi-detached homes with gardens, solariums and cellars in the hills of Málaga, developed by Macesa."),
  ("Viviendas de Cortijo de Mazas con jardín", "Cortijo de Mazas homes with garden")),
]

ARCH = [
 ("Viñas del Golf", "Casares", "2006", t("61 apartamentos en primera línea de golf", "61 frontline golf apartments")),
 ("Marina de Doña Julia", "Casares", "2006", t("101 apartamentos junto a la playa", "101 apartments near the beach")),
 ("El Patio de Doña Julia", "Casares", "2006", t("54 apartamentos a pie de golf", "54 apartments on the golf course")),
 ("La Hacienda de Mijas Golf", "Mijas", "2006", t("260 apartamentos y áticos en el Valle del Golf", "260 apartments and penthouses in the Golf Valley")),
 ("Isla Carey", "Sotogrande", "2005", t("Áticos y dúplex sobre la marina", "Penthouses and duplexes on the marina")),
 ("Altos de Montecastillo", "Jerez de la Frontera", "2006", t("339 apartamentos frente al golf", "339 apartments facing the golf course")),
 ("La Alcabaleta", t("El Limonar, Málaga", "El Limonar, Málaga"), "2006", t("30 chalés pareados de lujo", "30 luxury semi-detached houses")),
 ("Residencial Tafira", "Las Palmas", "2006", t("87 lofts y dúplex", "87 lofts and duplexes")),
 ("Las Palmeras Golf", "Las Palmas", "2005", t("Campo de golf urbano y centro de ocio", "Urban golf course and leisure centre")),
 (t("Ciudad de la Salud", "Health City"), "Casares", "2008", t("Proyecto sanitario, docente y hotelero sobre 700 ha", "Healthcare, education and hotel project on 700 ha")),
 ("Cenes de la Vega", "Granada", "2006", t("Proyecto de 65 viviendas", "65-home project")),
 ("Edificio San Juan Bosco", "Málaga", "", t("Viviendas y trasteros", "Homes and storage")),
 (t("Edificio Bahía", "Bahía building"), t("Caleta de Vélez, Málaga", "Caleta de Vélez, Málaga"), "", t("6 viviendas y local comercial frente al puerto", "6 homes and a shop facing the harbour")),
]

COS = [
 ("1965", "Ramos y Ramos", t("Estudio de arquitectura familiar. Obra en Andalucía, Canarias y Colombia.", "Family architecture studio. Work in Andalusia, the Canary Islands and Colombia.")),
 ("1971", "Pamasa", t("Asfaltos, obra civil y conservación de carreteras en Málaga.", "Asphalt, civil works and road maintenance in Málaga.")),
 ("Macesa", "Málaga Centro", t("Promoción residencial en la ciudad de Málaga.", "Residential development in the city of Málaga.")),
 ("2007", "Antrasa", t("Traviesas de hormigón para ferrocarril, con planta en Jaén.", "Concrete railway sleepers, with a plant in Jaén.")),
]

P = "../"
feat_html = "".join(
 f'<a class="hcard rv" href="{SLUG[name]}/"><div class="ph">{pic(img, alt, "(max-width:760px) 100vw, (max-width:1100px) 50vw, 33vw")}</div>'
 f'<div class="bd"><span class="label">{tag}</span><h3>{name}</h3><span class="where">{where}</span><p>{txt}</p><span class="more">{t("Ver proyecto", "View project")} {ARROW}</span></div></a>'
 for img, tag, name, where, txt, alt in FEAT)
tl_html = "".join(f'<li class="rv"><b>{y}</b><div><h3>{h}</h3><p>{p}</p></div></li>' for y, h, p in TL)
ALINK = {"Viñas del Golf": "dona-julia-golf-resort", "Marina de Doña Julia": "dona-julia-golf-resort", "El Patio de Doña Julia": "dona-julia-golf-resort", "Residencial Tafira": "edificio-evemarina-las-palmas", "Las Palmeras Golf": "edificio-evemarina-las-palmas"}
def aname(n):
    if "Ciudad de la Salud" in n: return f'<a href="ciudad-de-la-salud/">{n} →</a>'
    return f'<a href="{ALINK[n]}/">{n} →</a>' if n in ALINK else n
arch_html = "".join(f'<li><span class="n">{aname(n)}</span><span class="w">{w}</span><span class="d">{d}</span><span class="y">{y}</span></li>' for n, w, y, d in ARCH)
cos_html = "".join(f'<div class="rv"><span class="label">{y}</span><h3>{n}</h3><p>{d}</p></div>' for y, n, d in COS)

body = f'''
<section class="hhero dark grid-lines"><div class="wrap">
  <div class="hud" style="position:static;margin-bottom:56px"><span><span class="dot"></span>{t("Archivo familiar", "Family archive")}</span><span>1965 — 2026</span></div>
  <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><span>{t("Trayectoria","Track record")}</span></nav>
  <h1>{t("Sesenta años construyendo el sur", "Sixty years building the south")}</h1>
  <p class="lead" style="margin-top:24px">{t("SOMAR es la generación más reciente de una familia de arquitectos y promotores malagueños. Detrás de cada villa hay seis décadas de oficio.", "SOMAR is the latest generation of a family of architects and developers from Málaga. Behind every villa there are six decades of craft.")}</p>
  {stats([("1965", t("Primer estudio", "First studio")), ("3", t("Generaciones", "Generations")), ("650 ha", t("Doña Julia, Casares", "Doña Julia, Casares")), ("2", t("Países", "Countries"))])}
</div></section>

<section class="band"><div class="wrap split" style="align-items:start">
  <div class="rv"><h2 style="margin-top:16px">{t("De un estudio de arquitectura a un grupo inmobiliario", "From an architecture studio to a property group")}</h2></div>
  <div class="rv"><p class="lead">{t("Todo empezó en un estudio de arquitectura en Málaga en 1965. La segunda generación lo convirtió en Ramos y Ramos y, en 2001, en Grupo Evemarina: una promotora que compraba el suelo, lo proyectaba, lo construía y lo vendía, con proyectos en Andalucía, Madrid, Canarias y Colombia.", "It all began with an architecture studio in Málaga in 1965. The second generation turned it into Ramos y Ramos and, in 2001, into Grupo Evemarina: a developer that bought the land, designed it, built it and sold it, with projects in Andalusia, Madrid, the Canary Islands and Colombia.")}</p>
  <p class="lead">{t("La crisis de 2008 cerró aquel ciclo y nos enseñó lo que hoy guía a Grupo SOMAR: otra escala y otro ritmo, pocos proyectos, muy cuidados y con patrimonio propio.", "The 2008 crisis closed that chapter and taught us what guides Grupo SOMAR today: a different scale and pace, few projects, carefully made, with our own capital.")}</p></div>
</div></section>

<section class="band dark grid-lines"><div class="wrap">
  <div class="head rv"><div><h2>{t("Tres generaciones", "Three generations")}</h2></div></div>
  <ol class="tl">{tl_html}</ol>
</div></section>

<section class="band"><div class="wrap">
  <div class="head rv"><div><h2>{t("Obra con firma", "Signature work")}</h2></div>
  <p class="lead">{t("Una selección de proyectos en los que han participado la familia y sus empresas, con algunos de los nombres más importantes de la arquitectura y la hotelería.", "A selection of projects the family and its companies have been part of, alongside some of the biggest names in architecture and hospitality.")}</p></div>
  <div class="hcards">{feat_html}</div>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <div class="partners rv"><span class="label">{t("Hemos trabajado con", "We have worked with")}</span><ul>{"".join(f"<li><b>{n}</b><span>{r}</span></li>" for n, r in [("César Pelli", t("Arquitectura", "Architecture")), ("Rafael Moneo", t("Arquitectura · Pritzker", "Architecture · Pritzker")), ("Arcadia Design", t("Diseño hotelero", "Hotel design")), ("A. García Garrido", t("Diseño de golf", "Golf design")), ("Aymerich Golf", t("Gestión de golf", "Golf management"))])}</ul></div>
</div></section>
<section class="band" id="archivo" style="padding-top:0"><div class="wrap">
  <div class="head rv"><div><h2>{t("Más promociones y proyectos", "More developments and projects")}</h2></div></div>
  <ul class="arch rv">{arch_html}</ul>
</div></section>

<section class="band dark"><div class="wrap">
  <div class="head rv"><div><h2>{t("Empresas de la familia", "Family companies")}</h2></div>
  <p class="lead">{t("Arquitectura, obra civil, promoción e industria: un entorno que da a SOMAR acceso directo a oficio y a socios de confianza.", "Architecture, civil works, development and industry: an ecosystem that gives SOMAR direct access to know-how and trusted partners.")}</p></div>
  <div class="specs cos">{cos_html}</div>
</div></section>

<section class="band"><div class="wrap split">
  <div class="rv"><h2 style="margin-top:16px">{t("La siguiente generación", "The next generation")}</h2>
  <p class="lead" style="margin-top:22px">{t("La misma forma de construir, aplicada hoy a dos proyectos: villas frente al golf en Estepona y un edificio histórico junto al Museo Picasso de Málaga.", "The same way of building, applied today to two projects: golf-front villas in Estepona and a historic building next to Málaga's Picasso Museum.")}</p>
  <div class="row" style="margin-top:26px"><a class="btn solid" href="{P}proyectos/campanario-golf-villas/">Campanario Golf Villas {ARROW}</a><a class="btn" href="{P}proyectos/edificio-museo/">{t("Edificio Museo", "Museo building")}</a></div></div>
  <div class="ph rv" style="aspect-ratio:4/3">{pic("r5-014", ("Villa de Campanario Golf al atardecer", "Campanario Golf villa at dusk"), "(max-width:860px) 100vw, 50vw")}</div>
</div></section>
'''
pages.append(page("trayectoria/index.html", "Trayectoria · 60 años de arquitectura y promoción · Grupo SOMAR Properties",
     "La familia detrás de Grupo SOMAR: del estudio de arquitectura Ramos (1965) a Grupo Evemarina y Doña Julia Golf Resort, con proyectos junto a Hyatt, César Pelli y Rafael Moneo.", body, og="h-donajulia"))
