# Inversión. Se ejecuta desde build.py.
P = "../"

def cnt(n, dec=0, pre="", suf=""):
    """Dos formatos completos también antes de activar la animación."""
    en = f"{n:,.{dec}f}"
    es = en.translate(str.maketrans(",.", ".,"))
    def number(value, unit):
        return (f'<span data-count="{n}" data-dec="{dec}" data-pre="{pre}" data-suf="{unit}">'
                f'{pre}{value}{unit}</span>')
    return f'<b>{t(number(es, suf), number(en, suf.replace(" %", "%")))}</b>'

STRATS = [
 (t("Promoción prime", "Prime development"), t("Vivienda de alto standing en zonas consolidadas junto al golf, en primera línea de mar y en barrios residenciales.", "High-end homes in established neighbourhoods, along the seafront and beside golf courses."),
  [t("Suelo, proyecto, licencias, obra y venta", "Land, design, permits, construction and sales"), t("Horizonte típico: 2–4 años", "Typical horizon: 2–4 years"), t("Retorno vía venta", "Return through sales")],
  "Campanario Golf Villas", f"{P}{CAMP}", "r8-002",
  ("Fachada y piscina junto al golf", "Façade and pool beside the golf course")),
 (t("Rehabilitación", "Refurbishment"), t("Edificios con carácter en centros históricos, convertidos en vivienda o alojamiento de calidad.", "Buildings with character in historic centres, turned into quality homes or accommodation."),
  [t("Compra, rehabilitación integral y puesta en valor", "Acquisition, full refurbishment and repositioning"), t("Horizonte típico: 3–5 años", "Typical horizon: 3–5 years"), t("Retorno vía venta o renta", "Return through sale or rental")],
  t("Edificio Museo", "Edificio Museo"), f"{P}proyectos/edificio-museo/", "museo-fachada",
  ("Fachada rehabilitada en el centro histórico de Málaga", "Restored façade in Málaga’s old town")),
 (t("Activos en renta", "Income properties"), t("Activos gestionados con operadores profesionales para generar ingresos recurrentes y preservar capital.", "Assets run with professional operators to generate recurring income and preserve capital."),
  [t("Gestión con operadores especializados", "Managed with specialist operators"), t("Horizonte: largo plazo", "Horizon: long term"), t("Retorno vía rentas", "Return through rental income")],
  t("Edificio Museo · Soho Boutique Hotels", "Edificio Museo · Soho Boutique Hotels"), f"{P}proyectos/edificio-museo/", "museo-loft",
  ("Interior de un loft del Edificio Museo", "Interior of a loft at Edificio Museo")),
 (t("Suelo y planeamiento", "Land and planning"), t("Gestión urbanística y desarrollo de grandes ámbitos, la especialidad histórica de la familia.", "Planning and large-scale land development, the family's historic speciality."),
  [t("Planeamiento, urbanización y venta de parcelas", "Planning, infrastructure and plot sales"), t("Horizonte: medio y largo plazo", "Horizon: medium to long term"), t("Retorno vía puesta en valor del suelo", "Return through land value creation")],
  "Doña Julia Golf Resort", f"{P}trayectoria/dona-julia-golf-resort/", "h-dj-lago",
  ("Lago de Doña Julia Golf Resort", "Lake at Doña Julia Golf Resort")),
]
WHY = [
 (t("Capital propio", "Our own capital"), t("En cada operación, la familia invierte su patrimonio junto al de sus socios y comparte el riesgo.", "The family invests its own capital alongside its partners in each project and shares the risk.")),
 (t("De la arquitectura a la venta", "From design to sale"), t("Arquitectura, obra civil, promoción y venta a través de empresas de la familia y socios de confianza.", "Architecture, civil works, development and sales through family companies and trusted partners.")),
 (t("Seis décadas de oficio", "Six decades of experience"), t("Tres generaciones construyendo en la Costa del Sol, con proyectos junto a arquitectos como César Pelli y Rafael Moneo.", "Three generations building on the Costa del Sol, with projects alongside architects such as César Pelli and Rafael Moneo.")),
 (t("Transparencia y trato directo", "Transparency and direct access"), t("Información periódica de cada proyecto y acceso directo a la familia, sin intermediarios.", "Regular reporting on every project and direct access to the family, without intermediaries.")),
]
STEPS = [
 (t("Selección", "Sourcing"), t("Suelo y edificios fuera de mercado gracias a nuestra red local.", "Off-market land and buildings through our local network.")),
 (t("Análisis", "Due diligence"), t("Estudio técnico, urbanístico, comercial y financiero de cada oportunidad.", "Technical, planning, market and financial review of every opportunity.")),
 (t("Estructura", "Structure"), t("Una sociedad por proyecto, un pacto de socios claro y capital de la familia.", "Each project has its own company, a clear shareholders’ agreement and capital from the family.")),
 (t("Ejecución", "Execution"), t("Diseño, licencias, obra y comercialización con seguimiento continuo.", "Design, permits, construction and sales with continuous oversight.")),
 (t("Salida o renta", "Exit or income"), t("Venta de las unidades o gestión del activo, con informe final a los socios.", "Sale of the units or management of the asset, with a final report to partners.")),
]
WAYS = [
 (t("Coinversión", "Co-investment"), t("En proyectos concretos, la familia comparte la inversión con otros socios.", "On selected projects the family invests alongside other partners.")),
 (t("Aportación de suelo o edificio", "Land and buildings"), t("Trabajamos con propietarios en el desarrollo de su solar o edificio.", "We work with owners to develop their land or buildings.")),
 (t("Socio estratégico", "Strategic partner"), t("Colaboración con family offices, operadores y fondos.", "Collaboration with family offices, operators and funds.")),
]

CRITERIA = [
    (t("Energía", "Energy"), t("Las villas de Campanario combinan aerotermia, placas solares integradas y domótica.",
                                 "The Campanario villas combine aerothermal heating and cooling, integrated solar panels and home automation.")),
    (t("Rehabilitación", "Restoration"), t("En el centro histórico de Málaga, recuperamos un inmueble para dar vida al Edificio Museo.",
                                           "In Málaga’s old town, we restored an existing property to create Edificio Museo.")),
    (t("Gobierno claro", "Clear governance"), t("Cada proyecto cuenta con su propia sociedad, capital familiar e información periódica para los socios.",
                                               "Each project has its own company, capital from the family and regular reporting to partners.")),
]

def principles(title, points, photo, alt, link=""):
    definitions = "".join(f'<div><dt>{term}</dt><dd>{text}</dd></div>' for term, text in points)
    return (f'<section><h2>{title}</h2><div class="ph">{pic(photo, alt, "(max-width:780px) 90vw, min(43vw, 560px)")}</div>'
            f'<dl>{definitions}</dl>{link}</section>')

def strategy(i, title, text, features, project, href, image, alt):
    items = "".join(f"<li>{detail}</li>" for detail in features)
    return (f'<div id="sp-{i}" role="tabpanel" aria-labelledby="st-{i}" class="spanel">'
            f'<div><h3>{title}</h3><p class="lead">{text}</p><ul>{items}</ul></div>'
            f'<a href="{href}"><span class="ph" data-share>{pic(image, alt, "(max-width:780px) 90vw, min(48vw, 600px)")}</span>'
            f'<span class="text-link">{project}</span></a></div>')

tabs = "".join(
    f'<button type="button" role="tab" id="st-{i}" aria-controls="sp-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{name}</button>'
    for i, (name, *_) in enumerate(STRATS)
)
panels = "".join(strategy(i, *entry) for i, entry in enumerate(STRATS))
steps = "".join(
    f'<li><span aria-hidden="true">{i:02}</span><h3>{title}</h3><p>{text}</p></li>'
    for i, (title, text) in enumerate(STEPS, 1)
)
ways = "".join(f'<div><dt>{title}</dt><dd>{text}</dd></div>' for title, text in WAYS)

history_link = f'<a class="btn solid" href="{P}trayectoria/">{t("Ver la trayectoria familiar", "Explore our track record")}</a>'

body = f'''
<section class="hero short investor">
  <div class="bg">{pic("r4-014", ("Villa 4 al atardecer con el salón iluminado", "Villa 4 at dusk with the living room lit"), eager=True, hero=True)}</div>
  <div class="in">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><span>{t("Inversión","Investment")}</span></nav>
    <h1>{t("Inversión a largo plazo", "Investing for the long term")}</h1>
    <p class="lead">{t("Invertimos nuestro patrimonio en viviendas e inmuebles singulares de la Costa del Sol. En algunos proyectos trabajamos junto a otras familias y socios.",
                       "We invest our own capital in homes and distinctive properties on the Costa del Sol. On selected projects we work with other families and partners.")}</p>
    <div class="row on-img">
      <a class="btn solid" href="#estrategias">{t("Dónde invertimos", "Where we invest")}</a>
      <a class="text-link" href="{P}contacto/?interes=Inversion">{t("Hablar con la familia", "Talk to the family")}</a>
    </div>
  </div>
</section>

<section class="wrap market">
  <div class="head">
    <h2>{t("La Costa del Sol en cifras", "The Costa del Sol in numbers")}</h2>
    <p class="lead">{t("La conexión con otros países y la demanda internacional influyen en el mercado residencial de la Costa del Sol. Estos son los datos de 2025.",
                       "International travel links and demand from overseas shape the residential market on the Costa del Sol. These are the figures for 2025.")}</p>
  </div>
  <div class="kpis">
    <div>{cnt(26.7, dec=1, suf=" M")}<span>{t("Pasajeros en el aeropuerto de Málaga, récord histórico con un aumento del 7,4 %.", "Passengers at Málaga airport, a record high and an increase of 7.4%.")}</span></div>
    <div>{cnt(28, suf=" %")}<span>{t("De las compras de vivienda en la provincia de Málaga correspondieron a no residentes.", "Of homes sold in the province of Málaga were bought by non-residents.")}</span></div>
    <div>{cnt(12265)}<span>{t("Viviendas nuevas vendidas en la Costa del Sol, frente a un stock de 5.328.", "New homes sold on the Costa del Sol, against a stock of 5,328.")}</span></div>
    <div>{cnt(8.1, dec=1, pre="+", suf=" %")}<span>{t("Revalorización de la vivienda prime en Marbella, frente al 3,2 % de media mundial.", "Prime residential price growth in Marbella, compared with a global average of 3.2%.")}</span></div>
  </div>
  <p class="note">{t("Fuentes: Aena, balance 2025 del Aeropuerto de Málaga-Costa del Sol; Colegio de Registradores, datos 2025 publicados por idealista; Savills, Obra Nueva Costa del Sol 2025/26; Knight Frank, The Wealth Report 2026 (índice PIRI 100).", "Sources: Aena, 2025 results for Málaga-Costa del Sol Airport; Spanish Land Registry, 2025 data published by idealista; Savills, Costa del Sol New Build 2025/26; Knight Frank, The Wealth Report 2026 (PIRI 100 index).")}</p>
</section>

<section class="dark portfolio">
  <div class="wrap">
    <div class="head">
      <h2>{t("Una costa, tres generaciones", "One coast, three generations")}</h2>
      <p class="lead">{t("Selecciona un proyecto en el mapa para conocer nuestro trabajo actual y el de la familia a lo largo de las décadas.",
                         "Choose a project on the map to explore our current work and the family’s earlier developments.")}</p>
    </div>
    {costa_map(P)}
  </div>
</section>

<section class="wrap strategies" id="estrategias">
  <h2>{t("Dónde invertimos", "Where we invest")}</h2>
  <div class="stabs" data-tabs>
    <div class="tablist" role="tablist" {localized_attr("aria-label", ("Estrategias de inversión", "Investment strategies"))} hidden>{tabs}</div>
    {panels}
  </div>
</section>
<section class="wrap process">
  <h2>{t("Cómo trabajamos", "How we work")}</h2>
  <ol class="steps">{steps}</ol>
</section>

<div class="dark"><div class="wrap policy">
  {principles(t("Intereses alineados", "Shared interests"), WHY, "r4-006", ("Salón de la Villa 4 abierto al jardín", "Villa 4 living room opening onto the garden"))}
  {principles(t("Construir con criterio", "Building responsibly"), CRITERIA, "museo-entrada", ("Detalle de la entrada del Edificio Museo", "Detail of the entrance to Edificio Museo"), history_link)}
</div></div>

<section class="wrap collaboration">
  <div class="split">
    <div>
      <h2>{t("Cómo colaboramos", "How we collaborate")}</h2>
      <div class="row">
        <a class="btn solid" href="{P}contacto/?interes=Inversion">{t("Hablar con la familia", "Talk to the family")}</a>
        <a class="text-link" href="https://wa.me/{WA}">WhatsApp</a>
      </div>
    </div>
    <dl class="ways">{ways}</dl>
  </div>
  <p class="note">{t("Esta página es informativa y no constituye una oferta de inversión ni de valores. Cada operación se documenta por separado.", "This page is for information only and is not an offer of investment or securities. Each deal is documented separately.")}</p>
</section>
'''
pages.append(page("inversores/index.html", ("Inversión · Grupo SOMAR Properties",
     "Investment · Grupo SOMAR Properties"),
     "Inversión familiar a largo plazo en la Costa del Sol. Promoción residencial, rehabilitación, activos en renta y gestión de suelo con capital propio de Grupo SOMAR.", body, og="r4-014"))
