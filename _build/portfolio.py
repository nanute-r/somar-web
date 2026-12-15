"""Índice común para la portada, la experiencia familiar y el mapa."""
from dataclasses import dataclass
from datetime import date

THIS_YEAR = date.today().year


@dataclass(frozen=True)
class Project:
    key: str
    name: tuple
    town: str
    photo: str
    link: str
    summary: str
    year: str = ""
    status: str = ""  # Sin estado comercial en el archivo.


# Referencias municipales, independientes de la ubicación de cada parcela.
TOWNS = {
    "Chilches, Málaga": "Axarquía", "Estepona": "Costa del Sol", "Málaga": "Costa del Sol", "Montes de Málaga": "Costa del Sol", "Casares": "Costa del Sol",
    "Mijas": "Costa del Sol", "Benalmádena": "Costa del Sol", "Tolox": "Málaga interior",
    "San Roque": "Cádiz", "Jerez de la Frontera": "Cádiz", "Cenes de la Vega": "Granada",
    "Las Palmas de Gran Canaria": "Canarias", "Cartagena de Indias": "Colombia",
}
ZONES = {"Costa del Sol": "Costa del Sol", "Málaga interior": "Inland Málaga",
         "Cádiz": "Cádiz", "Granada": "Granada", "Canarias": "Canary Islands", "Colombia": "Colombia"}


def project_index():
    yield Project("campanario", ("Campanario Golf Villas",)*2, "Estepona", "r8-002", CAMP,
                  t("Ocho villas con piscina privada frente al golf. Quedan tres disponibles.",
                    "Eight villas with private pools beside the golf course. Three are available."),
                  status=t("Disponible", "Available"))
    yield Project("museo", ("Edificio Museo",)*2, "Málaga", "museo-fachada", "proyectos/edificio-museo/",
                  t("14 apartamentos junto al Museo Picasso.", "14 apartments next to the Picasso Museum."),
                  status=t("En gestión", "Under management"))
    for p in ACTIVE:
        yield Project(p["slug"], p["name"], p.get("place", ""), p["image"], f'proyectos/{p["slug"]}/',
                      t(*p["intro"]) + " " + t(*CONCEPT_LABEL) + ".", status=t(*p["status"]))

    for p in HP:
        key = p["slug"]
        name = ("Ciudad de la Salud", "Health City") if key == "ciudad-de-la-salud" else (p["name"],)*2
        town = "Málaga" if key == "hoyo-de-esparteros" else p["place"].split(",")[0]
        yield Project(key, name, town, p["hero"] or "relieve", f"trayectoria/{key}/", p["tag"], p["year"])

    for name, where, year, summary, image in ARCH:
        if not image and name != "Cenes de la Vega":
            continue  # Salud ya tiene ficha. Las otras dos filas se mantienen solo en el archivo.
        key = image or "cenes-de-la-vega"
        town = {"a-islacarey": "San Roque", "a-alcabaleta": "Málaga", "a-brisamar": "Benalmádena",
                "a-colina": "Tolox", "cenes-de-la-vega": "Cenes de la Vega"}.get(key, where)
        if town == "Las Palmas":
            town = "Las Palmas de Gran Canaria"
        yield Project(key, (name,)*2, town, image, f"trayectoria/#{key}", summary, year)


def selection_card(p):
    featured = p.key in ("campanario", "museo")
    sizes = "(max-width:720px) 91vw, " + ("min(51vw, 690px)" if featured else "(max-width:990px) 43vw, min(29vw, 380px)")
    if p.key == "campanario":
        photo = (f'<div class="ph slides">{pic(p.photo, "", sizes, cls="on")}'
                 f'<template>{pic("r5-014", "", sizes)}{pic("r4-000", "", sizes)}</template></div>')
    else:
        label = f'<span>{t(*CONCEPT_LABEL)}</span>' if p.key in {c["slug"] for c in ACTIVE} else ""
        photo = f'<div class="ph">{pic(p.photo, "", sizes)}{label}</div>'
    state = p.status or t("Realizado", "Completed")
    title = t(*p.name)
    if p.key == "dona-julia-golf-resort":
        title += f' · {t("Primera fase", "First phase")}'
    # Las fichas actuales carecen de fecha de entrega. Identificar el año de cartera.
    stamp = p.year or f'{t("Cartera", "Portfolio")} {THIS_YEAR}'
    town = "Sotogrande" if p.key == "a-islacarey" else p.town
    return f"""
    <a class="work-card" href="{p.link}">
      {photo}
      <div class="work-meta"><span>{" · ".join(filter(None, (town, stamp)))}</span><span>{state}</span></div>
      <h3>{title}</h3>
    </a>"""


def portfolio():
    # Doña Julia se refiere a la primera fase realizada, no a la totalidad del plan director.
    keys = ["campanario", "museo", *(p["slug"] for p in ACTIVE), "dona-julia-golf-resort",
            "a-islacarey", "a-palmeras", "a-vinas", "a-marina"]
    return f"""
<section class="band homes"><div class="wrap">
  <div class="work-title"><h2>{t("Proyectos", "Projects")}</h2>
    <a class="text-link" href="proyectos/">{t("Todos los proyectos", "All projects")}</a></div>
  <div class="work-grid">{"".join(selection_card(PROJECTS[key]) for key in keys[:8])}</div>
  <div class="row"><a class="btn" href="trayectoria/">{t("Ver trayectoria completa", "Explore our full track record")}</a></div>
</div></section>"""


def portfolio_stats():
    history = [p for p in PROJECTS.values() if not p.status]
    zones = {TOWNS[p.town] for p in history}
    stats = [
        (THIS_YEAR - int(TL[0][0]), t("Años de actividad familiar", "Years in the family business")),
        (len(history), t("Proyectos históricos en el mapa", "Past projects on the map")),
        (len(zones), t("Zonas de actuación en el archivo", "Regions in the archive")),
    ]
    counters = "".join(f'<div><b><span data-count="{n}">{n}</span></b><span>{label}</span></div>' for n, label in stats)
    return f"""<div class="kpis on-dark">
    {counters}
    <div><b>Pelli, Moneo</b><span>{t("Arquitectos con los que ha trabajado la familia", "Architects the family has worked with")}</span></div>
  </div>"""

def team_section():
    profiles = []
    for person in json.loads(Path("_build/equipo.json").read_text(encoding="utf-8")):
        photo = Path("img/equipo", person["foto"])
        if not photo.is_file() or photo.suffix != ".jpg":
            continue
        if not all(person[field][lang].strip() for field in ("cargo", "texto") for lang in ("es", "en")):
            continue
        role, bio = (t(*(html.escape(person[k][lang]) for lang in ("es", "en"))) for k in ("cargo", "texto"))
        name = html.escape(person["nombre"])
        portrait = pic("equipo/" + photo.stem, name, "(max-width:700px) 90vw, min(29vw,380px)")
        profiles.append(f"""<article>{portrait}<div><h3>{name}</h3>
          <span>{role}</span><p>{bio}</p></div></article>""")
    if not profiles:
        return ""
    return f"""<section class="team wrap">
      <h2>{t("Quiénes somos", "Our team")}</h2>
      <div>{"".join(profiles)}</div>
    </section>"""


def family_sections():
    stages = [
        ("Proyecto", "Design"),
        ("Licencias", "Permits"),
        ("Ejecución y dirección de obra", "Construction and site supervision"),
        ("Diseño e interiorismo", "Interior design and finishes"),
        ("Entrega llave en mano", "Turnkey handover"),
        ("Gestión", "Property management"),
    ]
    process = "".join(f'<li>{t(es, en)}{"<small>Project management</small>" if i == 2 else ""}</li>'
                      for i, (es, en) in enumerate(stages))
    businesses = "".join(f'<div><dt>{name} <span>{year}</span></dt><dd>{summary}</dd></div>'
                         for year, name, summary in COS if name in ("Pamasa", "Antrasa"))
    return f"""
<section class="cycle wrap">
  <div class="head"><h2>{t("Arquitectura y ciclo completo", "From design to management")}</h2>
    <p class="lead">{t("Con nuestro estudio propio, Ramos y Ramos Arquitectos, acompañamos cada vivienda desde el primer plano hasta la entrega de llaves y su gestión posterior.",
                         "With our own practice, Ramos y Ramos Arquitectos, we look after each home from the first drawing to handover and ongoing management.")}</p></div>
  <ol>{process}</ol>
</section>
<section class="sector wrap split">
  <h2>{t("Experiencia en el sector", "Industry experience")}</h2>
  <dl>{businesses}</dl>
</section>
{team_section()}"""
