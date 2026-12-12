# Página para inversores. Se ejecuta desde build.py.
P = "../"
def cnt(n, dec=0, pre="", suf="", shown=None):
    shown = shown or f"{pre}{n}{suf}"
    return f'<b data-count="{n}" data-dec="{dec}" data-pre="{pre}" data-suf="{suf}">{shown}</b>'

STRATS = [
 (t("Promoción prime", "Prime development"), t("Vivienda de alto standing en ubicaciones consolidadas: golf, primera línea y los mejores barrios.", "High-end homes in established locations: golf, beachfront and the best neighbourhoods."),
  [t("Suelo, proyecto, licencias, obra y venta", "Land, design, permits, construction and sales"), t("Horizonte típico: 2–4 años", "Typical horizon: 2–4 years"), t("Retorno vía venta", "Return through sales")],
  "Campanario Golf Villas", f"{P}{CAMP}", "r8-002"),
 (t("Rehabilitación", "Refurbishment"), t("Edificios con carácter en centros históricos, convertidos en vivienda o alojamiento de calidad.", "Buildings with character in historic centres, turned into quality homes or accommodation."),
  [t("Compra, rehabilitación integral y puesta en valor", "Acquisition, full refurbishment and repositioning"), t("Horizonte típico: 3–5 años", "Typical horizon: 3–5 years"), t("Retorno vía venta o renta", "Return through sale or rental")],
  t("Edificio Museo", "Museo building"), f"{P}proyectos/edificio-museo/", "museo-fachada"),
 (t("Activos en renta", "Income assets"), t("Activos gestionados con operadores profesionales para generar ingresos recurrentes y preservar capital.", "Assets run with professional operators to generate recurring income and preserve capital."),
  [t("Gestión con operadores especializados", "Managed with specialist operators"), t("Horizonte: largo plazo", "Horizon: long term"), t("Retorno vía rentas", "Return through rental income")],
  t("Edificio Museo · Soho Boutique Hotels", "Museo building · Soho Boutique Hotels"), f"{P}proyectos/edificio-museo/", "museo-loft"),
 (t("Suelo y planeamiento", "Land and planning"), t("Gestión urbanística y desarrollo de grandes ámbitos, la especialidad histórica de la familia.", "Planning and large-scale land development, the family's historic speciality."),
  [t("Planeamiento, urbanización y venta de parcelas", "Planning, infrastructure and plot sales"), t("Horizonte: medio y largo plazo", "Horizon: medium to long term"), t("Retorno vía puesta en valor del suelo", "Return through land value creation")],
  "Doña Julia Golf Resort", f"{P}trayectoria/dona-julia-golf-resort/", "h-donajulia"),
]
WHY = [
 (t("Capital propio en cada operación", "Our own capital in every deal"), t("La familia invierte su patrimonio junto al de sus socios. Mismos riesgos, mismos intereses.", "The family invests its own wealth alongside its partners. Same risks, same interests.")),
 (t("La cadena completa en casa", "The full chain in-house"), t("Arquitectura, obra civil, promoción y venta a través de empresas de la familia y socios de confianza.", "Architecture, civil works, development and sales through family companies and trusted partners.")),
 (t("Sesenta años de oficio", "Sixty years of craft"), t("De Doña Julia a proyectos con Hyatt, César Pelli y Rafael Moneo. Conocemos el ciclo, también el difícil.", "From Doña Julia to projects with Hyatt, César Pelli and Rafael Moneo. We know the cycle, including the hard parts.")),
 (t("Transparencia y trato directo", "Transparency and direct access"), t("Información periódica de cada proyecto y acceso directo a la familia, sin intermediarios.", "Regular reporting on every project and direct access to the family, with no middlemen.")),
]
STEPS = [
 (t("Originación", "Sourcing"), t("Suelo y edificios fuera de mercado gracias a nuestra red local.", "Off-market land and buildings through our local network.")),
 (t("Análisis", "Due diligence"), t("Estudio técnico, urbanístico, comercial y financiero de cada oportunidad.", "Technical, planning, market and financial review of every opportunity.")),
 (t("Estructura", "Structure"), t("Una sociedad por proyecto, pacto de socios claro y capital familiar dentro.", "One vehicle per project, a clear shareholders' agreement and family capital inside.")),
 (t("Ejecución", "Execution"), t("Diseño, licencias, obra y comercialización con seguimiento continuo.", "Design, permits, construction and sales with continuous oversight.")),
 (t("Salida o renta", "Exit or income"), t("Venta de las unidades o gestión del activo, con informe final a los socios.", "Sale of the units or management of the asset, with a final report to partners.")),
]
WAYS = [
 (t("Coinversión por proyecto", "Project co-investment"), t("Entra en una operación concreta junto a la familia.", "Join a specific deal alongside the family.")),
 (t("Aportación de suelo o edificio", "Contribute land or a building"), t("Si tienes un activo, lo desarrollamos contigo.", "If you own an asset, we develop it with you.")),
 (t("Socio estratégico", "Strategic partner"), t("Family offices, operadores y fondos con los que crecer a medio plazo.", "Family offices, operators and funds to grow with over time.")),
]

tabs = "".join(f'<button type="button" role="tab" id="st-{i}" aria-controls="sp-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}"><span class="mono">0{i+1}</span>{n}</button>' for i, (n, *_r) in enumerate(STRATS))
panels = "".join(
 f'<div role="tabpanel" id="sp-{i}" aria-labelledby="st-{i}"{" hidden" if i else ""} class="spanel"><div><h3>{n}</h3><p class="lead">{d}</p>'
 f'<ul>{"".join(f"<li>{x}</li>" for x in pts)}</ul><a class="btn" href="{href}"><span>{t("Ejemplo", "Example")}: {ex}</span> {ARROW}</a></div>'
 f'<div class="ph">{pic(img, "", "(max-width:860px) 100vw, 45vw")}</div></div>'
 for i, (n, d, pts, ex, href, img) in enumerate(STRATS))
why = "".join(f'<div class="rv"><span class="label">0{i+1}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(WHY))
steps = "".join(f'<li class="rv"><span class="mono">0{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(STEPS))
ways = "".join(f'<a class="way rv" href="{P}contacto/?interes=Inversion"><h3>{a}</h3><p>{b}</p><span class="go">{ARROW}</span></a>' for a, b in WAYS)

body = f'''
<section class="hero short">
  <div class="bg">{pic("r4-014", ("Villa al atardecer con el salón iluminado", "Villa at dusk with the living room lit"), eager=True, hero=True)}</div>
  <div class="hud"><span><span class="dot"></span>{t("Inversores", "Investors")}</span><span>Costa del Sol · 36.5° N</span></div>
  <div class="in"><nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><span>{t("Inversores","Investors")}</span></nav>
  <h1>{t("Invierte junto a la familia", "Invest alongside the family")}</h1>
  <p class="lead">{t("Coinvertimos en vivienda prime y activos singulares en la Costa del Sol, con nuestro propio capital en cada operación y sesenta años de oficio detrás.", "We co-invest in prime homes and distinctive assets on the Costa del Sol, with our own capital in every deal and sixty years of craft behind us.")}</p>
  <div class="row on-img"><a class="btn solid" href="{P}contacto/?interes=Inversion">{t("Solicitar presentación", "Request a presentation")} {ARROW}</a><a class="btn" href="https://wa.me/{WA}">WhatsApp</a></div>
  <div class="stats"><div>{cnt(60, suf="+")}<span>{t("Años de oficio", "Years of craft")}</span></div><div>{cnt(10000, pre="+", shown="+10.000")}<span>{t("Viviendas construidas o proyectadas*", "Homes built or planned*")}</span></div><div>{cnt(650, suf=" ha")}<span>{t("Mayor desarrollo: Doña Julia", "Largest scheme: Doña Julia")}</span></div><div>{cnt(2)}<span>{t("Activos hoy en cartera", "Assets in portfolio today")}</span></div></div>
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("La tesis", "The thesis")}</span><h2>{t("Demanda internacional que no deja de crecer", "International demand that keeps growing")}</h2></div>
  <p class="lead">{t("La Costa del Sol combina conectividad, clima y estilo de vida con un comprador cada vez más global. El suelo bien situado escasea y la calidad marca la diferencia.", "The Costa del Sol combines connectivity, climate and lifestyle with an increasingly global buyer. Well-located land is scarce and quality makes the difference.")}</p></div>
  <div class="kpis">
    <div class="rv">{cnt(26.7, dec=1, suf=" M", shown="26,7 M")}<span>{t("Pasajeros en el aeropuerto de Málaga en 2025, récord histórico (+7,4 %)", "Passengers at Málaga airport in 2025, an all-time record (+7.4%)")}</span></div>
    <div class="rv">{cnt(28, suf=" %")}<span>{t("De las compraventas de vivienda de la provincia en 2025 las hicieron no residentes", "Of home sales in the province in 2025 were made by non-residents")}</span></div>
    <div class="rv">{cnt(1500, suf=" M€", shown="1.500 M€")}<span>{t("Inversión prevista en la ampliación del aeropuerto, 2027–2031", "Planned investment to expand the airport, 2027–2031")}</span></div>
  </div>
  <p class="note rv">{t("Fuentes: Aena, balance 2025 del Aeropuerto de Málaga-Costa del Sol y nota de 28-11-2025; Colegio de Registradores, datos 2025 publicados por idealista. * Grupo Evemarina, 2006.", "Sources: Aena, 2025 results for Málaga-Costa del Sol Airport and release of 28-11-2025; Spanish Land Registry (Colegio de Registradores), 2025 data published by idealista. * Grupo Evemarina, 2006.")}</p>
</div></section>

<section class="band dark grid-lines"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Territorio", "Territory")}</span><h2>{t("Conocemos cada kilómetro de esta costa", "We know every kilometre of this coast")}</h2></div>
  <p class="lead">{t("Pasa el ratón por los puntos: lo que construimos hoy y lo que la familia ha desarrollado en las últimas décadas.", "Hover over the points: what we build today and what the family has developed over the last decades.")}</p></div>
  {costa_map(P)}
</div></section>

<section class="band"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Estrategias", "Strategies")}</span><h2>{t("Dónde invertimos", "Where we invest")}</h2></div></div>
  <div class="stabs rv" data-tabs><div class="tablist" role="tablist" {localized_attr("aria-label", ("Estrategias de inversión", "Investment strategies"))}>{tabs}</div>{panels}</div>
</div></section>

<section class="band dark"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Por qué SOMAR", "Why SOMAR")}</span><h2>{t("Intereses alineados", "Aligned interests")}</h2></div></div>
  <div class="specs">{why}</div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Proceso", "Process")}</span><h2>{t("Cómo trabajamos", "How we work")}</h2></div></div>
  <ol class="steps">{steps}</ol>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Colaborar", "Partner with us")}</span><h2>{t("Tres formas de entrar", "Three ways in")}</h2></div></div>
  <div class="ways">{ways}</div>
  <p class="note rv" style="margin-top:28px">{t("Esta página es informativa y no constituye una oferta de inversión ni de valores. Cada operación se documenta por separado.", "This page is for information only and is not an offer of investment or securities. Each deal is documented separately.")}</p>
</div></section>
{cta(P, img="r5-014", title=t("Hablemos de tu próxima inversión", "Let's talk about your next investment"), text=t("Te enviamos la presentación del grupo y las oportunidades en estudio, y lo comentamos con calma.", "We'll send you the group presentation and the opportunities we are studying, and talk it through."), interes="Inversion")}
'''
pages.append(page("inversores/index.html", "Inversores · Coinvierte con la familia · Grupo SOMAR Properties",
     "Coinversión en vivienda prime y activos en la Costa del Sol con Grupo SOMAR: capital familiar en cada operación, sesenta años de trayectoria y trato directo.", body, og="r4-014"))
