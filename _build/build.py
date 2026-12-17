#!/usr/bin/env python3
"""Genera la web estática de Grupo SOMAR. Uso: python3 _build/build.py (desde la raíz del repo).
Edita aquí textos y datos; no edites a mano los index.html generados."""
import os, html, json, hashlib, re
from functools import lru_cache
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = "https://www.gruposomarproperties.com"
VER = hashlib.md5(open("assets/site.css","rb").read()+open("assets/site.js","rb").read()).hexdigest()[:8]
# El menú y los idiomas siguen disponibles aunque no se descargue site.js.
with open("assets/navigation.js", encoding="utf-8") as source:
    NAVIGATION_JS = source.read().strip()
WA = "34617443029"
PHONE = "+34 617 44 30 29"
MAIL = "info@gruposomarproperties.com"

# ---------- utilidades ----------
def t(es, en=None):
    en = es if en is None else en
    if es == en: return es
    return f'<span lang="es">{es}</span><span lang="en">{en}</span>'

def localized_attr(name, text):
    es, en = (text, text) if isinstance(text, str) else text
    es, en = (html.escape(value, quote=True) for value in (es, en))
    localized = f' data-{name}-es="{es}" data-{name}-en="{en}"' if es != en else ""
    return f'{name}="{es}"{localized}'

@lru_cache(maxsize=None)
def ensure_webp(stem):
    src = f"img/{stem}.jpg"
    with Image.open(src) as original:
        w, h = original.size
        variants = [("", min(w, 1600))]
        if w > 800:
            variants.append(("-800", 800))
        for suffix, width in variants:
            out = f"img/{stem}{suffix}.webp"
            if not os.path.exists(out):
                image = original if width == w else original.resize((width, round(h * width / w)), Image.Resampling.LANCZOS)
                # Conservar el detalle de las láminas y aligerar solo las vistas previas.
                preview = (suffix == "-800" and stem.startswith("almendrales/")
                           and (w == 2560 or stem == "almendrales/cenital"))
                image.save(out, quality=76 if preview else 86, method=6)
    return w, h

@lru_cache(maxsize=None)
def resized(stem, width, kind, quality=80, aspect=None):
    """Recortes derivados del JPEG original, sin ampliar ni recomprimir un WebP."""
    out = f"img/{stem}-{kind}.webp"
    if not os.path.exists(out):
        with Image.open(f"img/{stem}.jpg") as src:
            w, h = src.size
            if aspect:
                crop = min(w, round(h * aspect))
                x = (w - crop) // 2
                src = src.crop((x, 0, x + crop, h))
            if src.width > width:
                src = src.resize((width, round(width * src.height / src.width)), Image.Resampling.LANCZOS)
            src.save(out, quality=quality, method=6)
    with Image.open(out) as im:
        return f"{{P}}{out} {im.width}w"


def image_sources(stem, sizes, hero, eager):
    w, _ = ensure_webp(stem)
    if stem == "r5-000" and eager and not hero and sizes == "100vw":
        # El recorte centrado cubre el primer plano vertical sin perder la alineación.
        yield "(max-width: 580px) and (max-aspect-ratio: 2/3)", resized(stem, 680, "jardin", 75, 1.28), sizes
    elif hero and stem == "almendrales/aerea":
        yield "(max-width: 620px)", resized(stem, 672, "vista", 68), "100vw"
    elif hero and stem.startswith(("limonar/", "casa-chilches/")):
        yield "(max-width: 620px)", resized(stem, 568, "vista", 62, 1.16), "100vw"
    elif hero:
        yield "(max-aspect-ratio: 2/3)", resized(stem, 620, "mobile", 76, .62), "100vw"
    elif eager:
        yield "(max-width: 580px)", resized(stem, 640, "lead", 76), sizes
    choices = []
    if w > 500 and not eager and not hero:
        choices.append(resized(stem, 432, "small"))
    if stem == "r8-002" and not hero and not eager:
        choices.append(resized(stem, 640, "lead", 76))
    if w > 800:
        choices.append(f"{{P}}img/{stem}-800.webp 800w")
    choices.append(f"{{P}}img/{stem}.webp {min(w, 1600)}w")
    yield "", ", ".join(choices), sizes


# Las etiquetas de precarga y <picture> salen de las mismas variantes.
preloads = []

def pic(stem, alt, sizes="100vw", eager=False, cls="", hero=False, wait_for_base=False):
    w, h = ensure_webp(stem)
    attrs = localized_attr("alt", alt)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    if wait_for_base:
        load += ' loading="lazy"'
    sources = []
    previous = ""
    for media, srcset, slot in image_sources(stem, sizes, hero, eager):
        query = f' media="{media}"' if media else ""
        sources.append(f'<source type="image/webp"{query} srcset="{srcset}" sizes="{slot}">')
        if eager:
            condition = query if not previous else f' media="not all and {previous}"'
            preloads.append(f'<link rel="preload" as="image" type="image/webp" fetchpriority="high"{condition} '
                            f'imagesrcset="{srcset}" imagesizes="{slot}">')
        previous = media
    css = f' class="{cls}"' if cls else ""
    return (f'<picture>{"".join(sources)}'
            f'<img src="{{P}}img/{stem}.jpg" {attrs} width="{w}" height="{h}" {load}{css}></picture>')

def gallery_link(stem, alt, gal, cls="", focus=None):
    if gal == "arch":
        sizes = "(max-width:700px) 43vw, (max-width:1000px) 29vw, min(21vw, 280px)"
    elif gal == "camp":
        sizes = "min(80vw, 620px)"
    elif gal == "concept-plans" and stem.startswith("almendrales/"):
        sizes = "(max-width:760px) 90vw, (max-width:1100px) 44vw, min(30vw, 430px)"
    elif focus:
        sizes = "(max-width:700px) 145vw, (max-width:900px) 90vw, min(59vw, 770px)"
    elif gal.startswith("v"):
        if cls == "tour-lead":
            sizes = "(max-width:700px) 90vw, min(63vw, 830px)"
        elif stem.endswith("014"):
            sizes = "(max-width:700px) 90vw, min(18vw, 232px)"
        elif stem.endswith(("008", "010")):
            sizes = "(max-width:700px) 44vw, min(27vw, 355px)"
        else:
            sizes = "(max-width:700px) 44vw, min(18vw, 232px)"
    elif "w4" in cls:
        sizes = "min(90vw, 1188px)"
    elif "w2" in cls:
        sizes = "(max-width:700px) 90vw, min(44vw, 590px)"
    else:
        sizes = "(max-width:700px) 44vw, min(22vw, 290px)"
    preview = cue = ""
    label = alt
    if gal.startswith("v"):
        file = resized(stem, 178, "room", 75).split()[0]
        preview = f' data-preview="{file}"'
    if focus:
        x, y, width = focus
        label = (f"Ampliar plano · {alt[0]}", f"Enlarge plan · {alt[1]}")
        preview = f' data-focus="{x} {y} {width}" style="--focus:{x:.0%}"'
        cue = f'<span class="enlarge">{t("Ampliar plano", "Enlarge plan")}</span>'
    if gal == "h" and (stem.startswith(("h-dj-", "h-ca-")) or stem in ("h-donajulia", "h-cartagena")):
        # Limitar la descarga del mosaico en móvil. El visor usa el original.
        width = 640 if "w" in cls else 360
        thumb = resized(stem, width, "archivo", 72).split()[0]
        source = f'<source media="(max-width:700px)" type="image/webp" srcset="{thumb}">'
        photo = pic(stem, alt, sizes).replace("<picture>", "<picture>" + source, 1)
    else:
        photo = pic(stem, alt, sizes)
    full = "jpg" if stem in ("almendrales/implantacion", "almendrales/explanacion", "almendrales/secciones") else "webp"
    return (f'<a href="{{P}}img/{stem}.jpg" class="{cls}" data-gal="{gal}" data-full="{{P}}img/{stem}.{full}"{preview} '
            f'{localized_attr("aria-label", label)}>{photo}{cue}</a>')


LOGO = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M3 17 16 7l13 10"/><path d="M8 25V14M24 25V14M3 25h26"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M21.5 11.8a9.5 9.5 0 0 1-14.1 8.3L2 21.6l1.5-5.2a9.5 9.5 0 1 1 18-4.6Z"/><path fill="currentColor" stroke="none" d="M8.6 6.8q.6-.1.9.6l1 2.1q.2.5-.3 1.1l-.6.7q1.3 2.4 3.6 3.2l1-1.2q.3-.4.8-.2l2.1 1q.6.2.4 1c-.3 1.7-2.2 2.2-3.5 1.8-3.5-1-6.6-4.1-7.2-7q-.3-1.5.8-2.7.4-.4 1-.4Z"/></svg>'

NAV = [("proyectos/", t("Proyectos", "Projects")), ("trayectoria/", t("Trayectoria", "Track record")),
       ("inversores/", t("Inversión", "Investment")), ("nosotros/", t("Nosotros", "About"))]

OG_ALT = {
    "r5-014": "Villa de Campanario Golf al atardecer con piscina privada",
    "r8-002": "Villa con piscina entre cipreses y palmeras",
    "r4-000": "Villa 4 con piscina en El Campanario Golf",
    "r5-000": "Villa 5 con piscina en El Campanario Golf",
    "r8-000": "Villa 8 con piscina en El Campanario Golf",
    "museo-fachada": "Fachada del Edificio Museo con balcones de forja",
    "r4-014": "Villa al atardecer con el salón iluminado",
    "h-donajulia": "Viviendas de Doña Julia Golf Resort en Casares frente al campo de golf",
}

HIST_NAMES = {}
exec(open(os.path.join(ROOT, "_build", "prensa.py")).read())
def structured_data(route, title, desc, image):
    url = f"{SITE}/{route}"
    company = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Grupo SOMAR Properties",
               "alternateName": ["Grupo SOMAR", "SOMAR", "SOMAR Properties", "Grupo Somar Properties"],
               "description": ("Grupo inmobiliario familiar de Málaga con tres generaciones en el sector desde 1965, dirigido hoy por "
                               "los hermanos Borja, Iñigo, Enrique y Fernando Ramos. Con estudio de arquitectura propio, cubre todo el ciclo: "
                               "proyecto, licencias, construcción y dirección de obra, interiorismo, entrega llave en mano, venta y gestión."),
               "slogan": "Arquitectura, promoción y gestión inmobiliaria en la Costa del Sol desde 1965",
               "member": [{"@type": "Person", "name": f"{n} Ramos", "memberOf": {"@id": f"{SITE}/#organization"}}
                          for n in ("Borja", "Iñigo", "Enrique", "Fernando")],
               "knowsAbout": ["Arquitectura", "Promoción inmobiliaria", "Construcción", "Dirección de obra", "Project management",
                              "Interiorismo", "Viviendas llave en mano", "Rehabilitación de edificios", "Gestión de activos inmobiliarios",
                              "Inversión inmobiliaria", "Alquiler vacacional", "Costa del Sol", "Málaga", "Marbella", "Estepona"],
               "sameAs": ["https://www.linkedin.com/company/gruposomarproperties/"],
               "url": f"{SITE}/", "logo": f"{SITE}/favicon-512.png", "telephone": f"+{WA}", "email": MAIL, "areaServed": "Costa del Sol",
               "address": {"@type": "PostalAddress", "addressLocality": "Marbella", "addressRegion": "Málaga", "addressCountry": "ES"}}
    types = {"nosotros/": "AboutPage", "trayectoria/": "AboutPage", "contacto/": "ContactPage", "proyectos/": "CollectionPage", CAMP: "CollectionPage"}
    document = {"@type": types.get(route, "WebPage"), "@id": f"{url}#webpage", "url": url, "name": title,
                "description": desc, "primaryImageOfPage": {"@type": "ImageObject", "url": image}, "inLanguage": ["es", "en"],
                "publisher": {"@id": company["@id"]}}
    graph = [company, document]
    if not route:
        graph.append({"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Grupo SOMAR Properties", "alternateName": ["Grupo SOMAR", "SOMAR"], "publisher": {"@id": company["@id"]}, "inLanguage": ["es", "en"]})
    if route:
        names = {"": "Inicio", "proyectos": "Proyectos", "campanario-golf-villas": "Campanario Golf Villas",
                 "edificio-museo": "Edificio Museo", "nosotros": "Nosotros", "contacto": "Contacto", "datos": "SOMAR en datos", "trayectoria": "Trayectoria", "inversores": "Inversión"}
        names.update({f"villa-{n}": f"Villa {n}" for n in VILLAS})
        crumbs = [{"@type": "ListItem", "position": 1, "name": names[""], "item": f"{SITE}/"}]
        prefix = ""
        for segment in route.rstrip("/").split("/"):
            prefix += segment + "/"
            crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1,
                           "name": names.get(segment, HIST_NAMES.get(segment, segment)), "item": f"{SITE}/{prefix}"})
        document["breadcrumb"] = {"@type": "BreadcrumbList", "itemListElement": crumbs}

    villas = {f"{CAMP}villa-{n}/": n for n in VILLAS}
    if route == CAMP:
        document["mainEntity"] = {
            "@type": "ItemList", "name": "Campanario Golf Villas",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": f"Villa {n}", "item": f"{SITE}/{villa_url}"}
                for i, (villa_url, n) in enumerate(villas.items(), 1)
            ],
        }
    elif route in villas:
        n = villas[route]
        document["mainEntity"] = {
            "@type": "SingleFamilyResidence", "name": f"Villa {n} · Campanario Golf Villas", "url": url, "image": image,
            "numberOfBedrooms": VILLAS[n]["bed"],
            "floorSize": {"@type": "QuantitativeValue", "value": float(VILLAS[n]["built"].replace(",", ".")), "unitCode": "MTK"},
            "address": {"@type": "PostalAddress", "addressLocality": "Estepona", "addressRegion": "Málaga", "addressCountry": "ES"},
        }
    elif route == CHILCHES_URL:
        document["mainEntity"] = chilches_schema(url, image)
    elif route == ALMENDRALES_URL:
        document["mainEntity"] = {
            "@type": "SingleFamilyResidence", "name": "Los Almendrales", "url": url, "image": image,
            "description": desc,
        }
    elif route == "proyectos/edificio-museo/":
        document["mainEntity"] = {
            "@type": "ApartmentComplex", "name": "Edificio Museo", "url": url, "image": image,
            "address": {"@type": "PostalAddress", "streetAddress": "Calle Marquesa de Moya",
                        "addressLocality": "Málaga", "addressCountry": "ES"},
        }
    if route == "datos/":
        graph.append({"@type": "FAQPage", "@id": f"{url}#faq", "inLanguage": "es", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, _, r, _ in FAQ]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c")

def gallery_dialog(route):
    film = ("Vistas", "Views") if route == ALMENDRALES_URL else ("Estancias", "Rooms")
    version = hashlib.md5(open("assets/gallery.js", "rb").read()).hexdigest()[:8]
    return f'''<dialog class="lb" id="lb" {localized_attr("aria-label", ("Galería", "Gallery"))}>
  <div class="lb-tools">
    <span id="lb-n"></span>
    <button type="button" id="lb-x" {localized_attr("aria-label", ("Cerrar", "Close"))} autofocus>×</button>
    <button type="button" id="lb-fit" aria-controls="lb-photo" hidden>
      <span>{t("Ver entera", "Full image")}</span><span hidden>{t("Encuadrar", "Fill frame")}</span>
    </button>
    <button type="button" id="lb-zoom" aria-controls="lb-photo">
      <span>{t("Ampliar", "Zoom in")}</span><span hidden>{t("Ver todo", "Fit to screen")}</span>
    </button>
  </div>
  <div class="stage" role="group" aria-labelledby="lb-title"><div id="lb-photo"></div></div>
  <div class="lb-nav">
    <button type="button" id="lb-p">{t("Anterior", "Previous")}</button>
    <div role="status" aria-atomic="true"><span class="sr"></span><span id="lb-title"></span></div>
    <button type="button" id="lb-nx">{t("Siguiente", "Next")}</button>
  </div>
  <div class="film" role="group" {localized_attr("aria-label", film)} hidden></div>
</dialog>
<script src="{{P}}assets/gallery.js?v={version}" defer></script>'''


def page(path, title, desc, body, og="r5-014", contact_bar=""):
    # Un título de pestaña no admite los <span> de t(). El buscador recibe el título del idioma inicial.
    title, title_en = (title, title) if isinstance(title, str) else title
    depth = path.count("/")
    P = "../" * depth
    route = path.removesuffix("index.html")
    url = f"{SITE}/{route}"
    current = next((h for h, _ in reversed(NAV) if path.startswith(h)), None)
    navl = "".join(f'<a href="{P}{h}"{" aria-current=page" if h == current else ""}>{l}</a>' for h, l in NAV)
    contact = t("Contacto", "Contact")
    floating_contact = contact_bar or (f'<a class="wa" href="https://wa.me/{WA}" aria-label="WhatsApp {PHONE}">{WA_ICON}</a>'
                        if route != "contacto/" else "")
    contact_current = ' aria-current="page"' if path == "contacto/index.html" else ""
    sheet = f'<link rel="stylesheet" href="{P}assets/site.css?v={VER}">'
    if route in PORTFOLIO_ROUTES:
        sheet += f'<link rel="stylesheet" href="{P}assets/portfolio.css?v={PORTFOLIO_VER}">'
    if route == CHILCHES_URL:
        sheet += f'<link rel="stylesheet" href="{P}assets/chilches.css?v={hashlib.md5(Path("assets/chilches.css").read_bytes()).hexdigest()[:8]}">'
    if route == ALMENDRALES_URL:
        sheet += almendrales_assets(P)
    resources = (f'<link rel="preload" href="{P}fonts/Cormorant-Variable.woff2" as="font" type="font/woff2" crossorigin>\n'
                 + "".join(preloads) + "\n" + sheet)
    site_script = f'<script src="{P}assets/site.js?v={VER}" defer></script>'
    if 'class="cmap"' in body:
        map_ver = hashlib.md5(Path("assets/portfolio-map.js").read_bytes()).hexdigest()[:8]
        site_script = f'<script src="{P}assets/portfolio-map.js?v={map_ver}" defer></script>' + site_script
    missing_page_base = ""
    if path == "404.html":
        # La 404 puede responder a cualquier profundidad. El lector de precarga
        # de Chrome se adelanta al ajuste de <base> y pediría archivos fuera del
        # repositorio. Resolver la ruta antes de activar enlaces e imágenes.
        missing_page_base = (
            '<base href="/"><script>if(location.hostname==="nanute-r.github.io")'
            'document.querySelector("base").href="/somar-web/"</script>'
        )
        resources = resources.replace('rel="stylesheet"', 'rel="stylesheet" blocking="render"')
        resources = (f'<template>{resources}</template>'
                     '<script>{const t=document.currentScript.previousElementSibling;t.replaceWith(t.content)}</script>'
                     f'<noscript>{sheet}</noscript>')
        site_script = f'<script type="module">import "./assets/site.js?v={VER}"</script>'
        search_meta = '<meta name="robots" content="noindex">'
    else:
        w, h = ensure_webp(og)
        image = f"{SITE}/img/{og}.jpg"
        search_meta = f'''<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Grupo SOMAR Properties"><meta property="og:locale" content="es_ES">
<meta property="og:title" content="{html.escape(title, quote=True)}"><meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{image}">
<meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="{w}"><meta property="og:image:height" content="{h}">
<meta property="og:image:alt" content="{html.escape(OG_ALT[og], quote=True)}"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{structured_data(route, title, desc, image)}</script>'''
    doc = f'''<!DOCTYPE html>
<html lang="es" data-lang="es">
<head>
<meta charset="utf-8">
{missing_page_base}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title data-en="{html.escape(title_en, quote=True)}">{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
{search_meta}
<link rel="icon" href="{P}favicon.ico" sizes="48x48">
<link rel="icon" href="{P}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{P}favicon-96.png" type="image/png" sizes="96x96">
<link rel="apple-touch-icon" href="{P}apple-touch-icon.png">
<link rel="manifest" href="{P}site.webmanifest">
<meta name="theme-color" content="#0e1317">
{resources}
<script>
{{
 const root=document.documentElement;
 // Los buscadores leen siempre la versión española (la del HTML); las personas, la de su navegador.
 const crawler=/bot|crawl|spider|slurp|google-|lighthouse|headless/i.test(navigator.userAgent||'');
 let lang=crawler?'es':(navigator.language||'es').startsWith('es')?'es':'en';
 try{{
  const saved=localStorage.getItem('somar-lang');
  if(saved==='es'||saved==='en')lang=saved;
 }}catch{{}}
 const requested=new URLSearchParams(location.search).get('lang');
 if(requested==='es'||requested==='en')lang=requested;
 root.dataset.lang=root.lang=lang;
 root.classList.add('js');
}}
</script>
</head>
<body>
<a class="skip" href="#main">{t("Saltar al contenido", "Skip to content")}</a>
<header class="nav">
  <a class="logo" href="{P or './'}" {localized_attr("aria-label", ("Grupo SOMAR, inicio", "Grupo SOMAR, home"))}>{LOGO}SOMAR</a>
  <nav id="site-nav" {localized_attr("aria-label", ("Principal", "Main navigation"))}>{navl}<a class="mobile-contact" href="{P}contacto/"{contact_current}>{contact}</a></nav>
  <div class="lang" role="group" {localized_attr("aria-label", ("Idioma", "Language"))}><button type="button" data-l="es" aria-label="ES · Español" aria-pressed="true">ES</button><button type="button" data-l="en" aria-label="EN · English" aria-pressed="false">EN</button></div>
  <a class="btn solid" href="{P}contacto/"{contact_current}>{contact}</a>
  <button class="menu" type="button" {localized_attr("aria-label", ("Menú", "Menu"))} aria-expanded="false" aria-controls="site-nav"><span></span><span></span></button>
</header>
<main id="main" tabindex="-1">
{body}
{floating_contact}
</main>
<footer class="foot">
  <div class="wrap">
    <div><a class="logo" href="{P or './'}">{LOGO}SOMAR</a><p>{t("Promotora e inversora familiar en la Costa del Sol.", "Family-owned property developer and investor on the Costa del Sol.")}</p></div>
    <div><h2>{t("Proyectos", "Projects")}</h2><a href="{P}proyectos/campanario-golf-villas/">Campanario Golf Villas</a><a href="{P}proyectos/edificio-museo/">{t("Edificio Museo", "Edificio Museo")}</a><a href="{P}proyectos/">{t("Todos", "All")}</a></div>
    <div><h2>{t("Empresa", "Company")}</h2><a href="{P}nosotros/">{t("Nosotros", "About")}</a><a href="{P}trayectoria/">{t("Trayectoria", "Track record")}</a><a href="{P}inversores/">{t("Inversión", "Investment")}</a><a href="{P}datos/">{t("SOMAR en datos", "Key facts")}</a><a href="{P}contacto/">{t("Contacto", "Contact")}</a></div>
    <div><h2>{t("Contacto", "Contact")}</h2><a href="https://wa.me/{WA}" class="nw">{PHONE}</a><a href="mailto:{MAIL}" class="nw">{MAIL}</a><span>Marbella · Málaga</span></div>
    <div class="base"><span>© <span id="yr">2026</span> Grupo SOMAR Properties</span><span>Marbella, Málaga</span></div>
  </div>
</footer>
{gallery_dialog(route) if "data-gal=" in body else ""}
<script>{NAVIGATION_JS}</script>
{site_script}
</body>
</html>
'''
    preloads.clear()
    doc = doc.replace("{P}", P)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as f: f.write(doc)
    return url

# ---------- datos ----------
VILLAS = {
 4: dict(hero="r4-000", plot="680,93", built="347,64", ter="121,35", cov="47,40", park="94,30", tot="529,56", bed=4, bath=t("4", "4"), bathn="4", pool="18,73", base="157,82",
   short=t("La parcela más amplia y cuatro baños completos.", "The largest plot and four full bathrooms.")),
 5: dict(hero="r5-000", plot="567,32", built="372,15", ter="106,20", cov="44,97", park="43,16", tot="525,97", bath=t("3 + aseo", "3 + WC"), bathn="3½", pool="18,75", base="174,96", bed=4,
   short=t('Sótano con luz natural <span class="nw">y garaje para dos coches.</span>',
           'A basement with natural light <span class="nw">and a two-car garage.</span>')),
 8: dict(hero="r8-000", plot="419,37", built="254,40", ter="79,65", cov="24,06", park="39,62", tot="362,70", bath=t("3 + aseo", "3 + WC"), bathn="3½", pool="13,62", base="92,05", bed=5,
   short=t("Compacta, luminosa y con ventanales de suelo a techo.", "Bright and compact, with floor-to-ceiling windows.")),
}
ROOMS = ["000", "002", "004", "006", "008", "010", "012", "014"]
ROOM_ALT = [("Fachada con piscina", "Façade and pool"), ("Jardín y piscina", "Garden and pool"), ("Acceso y aparcamiento", "Entrance and parking"),
            ("Salón-comedor y cocina", "Living room, dining area and kitchen"), ("Dormitorio principal", "Main bedroom"), ("Baño en piedra natural", "Natural stone bathroom"),
            ("Ocio y gimnasio en el sótano", "Basement lounge and gym"), ("Villa al atardecer", "Villa at dusk")]
PLANS = [("14", ("Planta baja", "Ground floor")), ("15", ("Planta primera", "First floor")), ("16", ("Sótano", "Basement"))]
LBL = dict(plot=t("Parcela", "Plot"), built=t("Construido", "Built"), ter=t("Terrazas", "Terraces"), cov=t("Terraza cubierta", "Covered terrace"),
           park=t("Aparcamiento", "Parking"), tot=t("Total construido", "Total built"), base=t("Sótano", "Basement"), pool=t("Piscina", "Pool"))
CAMP = "proyectos/campanario-golf-villas/"

def stats(items):
    return '<div class="stats">' + "".join(f"<div><b>{b}</b><span>{s}</span></div>" for b, s in items) + "</div>"

def card(href, img, tag, title, text, action, cat="", off=False, wide=False, ghost=False, sizes="(max-width:760px) 90vw, min(48vw, 640px)", slides=()):
    if ghost:
        ph = '<div class="ph"><img src="{P}img/cuaderno.svg" loading="lazy" width="720" height="380" alt=""></div>'
    elif slides:
        rest = "".join(pic(photo, "", sizes) for photo in slides)
        ph = f'<div class="ph slides" aria-hidden="true">{pic(img, "", sizes, cls="on")}<template>{rest}</template></div>'
    else:
        ph = f'<div class="ph">{pic(img, "", sizes, eager=wide)}</div>'
    heading = "h2" if cat else "h3"
    return (f'<a class="card rv{" wide" if wide else ""}{" ghost" if ghost else ""}" href="{href}"{f" data-cat={cat}" if cat else ""}>'
            f'<span class="tag{" off" if off else ""}"><i></i>{tag}</span>{ph}'
            f'<div class="bd"><{heading}>{title}</{heading}><p>{text}</p><span class="go">{action}</span></div></a>')

def cta(P, img="r8-014", title=None, text=None, interes="", whatsapp=""):
    whatsapp = whatsapp or f'href="https://wa.me/{WA}"'
    title = title or t("Ven a ver las villas", "Visit the villas")
    text = text or t("Pide el dossier con planos y calidades o acuerda una visita con la familia. Precio a consultar.",
                     "Ask us for the brochure with floor plans and specifications, or arrange a viewing with the family. Price on request.")
    q = f"?interes={interes}" if interes else ""
    return (f'<section class="band"><div class="wrap"><div class="cta rv"><div class="bgimg">{pic(img, "", "100vw")}</div>'
            f'<h2>{title}</h2><p class="lead" style="color:rgba(255,255,255,.8);margin-top:16px">{text}</p>'
            f'<div class="row on-img"><a class="btn acc" {whatsapp}>WhatsApp</a>'
            f'<a class="btn" href="{P}contacto/{q}">{t("Escríbenos", "Contact us")}</a></div></div></div></section>')

exec(open(os.path.join(ROOT, "_build", "mapa.py")).read())

# ---------- páginas ----------
pages = []
PORTFOLIO_VER = hashlib.md5(open("assets/portfolio.css", "rb").read()).hexdigest()[:8]

exec(open(os.path.join(ROOT, "_build", "chilches.py")).read())
exec(open(os.path.join(ROOT, "_build", "desarrollo.py")).read())
ACTIVE = list(active_concepts())
PORTFOLIO_ROUTES = {"", "inversores/", "nosotros/", "trayectoria/", "proyectos/", *(f'proyectos/{p["slug"]}/' for p in ACTIVE)}

# Cargar el archivo una sola vez. Mantener el orden público del sitemap.
exec(open(os.path.join(ROOT, "_build", "portfolio.py")).read())
exec(open(os.path.join(ROOT, "_build", "trayectoria.py")).read())
history_pages, pages = pages, []

# INICIO
P = ""
body = f'''
<section class="sun-story">
  <div class="sun-stay">
    <div class="facade">
      {pic("r5-000", ("Render de la Villa 5 de Campanario Golf Villas desde el jardín, con la terraza y la piscina", "Rendering of Villa 5 at Campanario Golf Villas from the garden, with terrace and pool"), eager=True)}
    </div>
    <div class="wrap welcome">
      <h1>{t("Arquitectura mediterránea, <em>pensada en familia</em>", "Mediterranean architecture, <em>a family tradition</em>")}</h1>
      <div>
        <p class="lead">{t("Promovemos, invertimos y gestionamos vivienda en la Costa del Sol, con la vista puesta en el largo plazo.", "We develop, invest in and manage homes on the Costa del Sol with the long term in mind.")}</p>
        <div class="row"><a class="btn solid" href="{CAMP}">{t("Villas disponibles", "Available villas")}</a><a class="text-link" href="proyectos/">{t("Ver proyectos", "View projects")}</a></div>
      </div>
    </div>
    <div class="wrap daylight">
      <a href="{CAMP}villa-5/">Villa 5 · Campanario Golf Villas</a>
    </div>
  </div>
</section>
{portfolio()}
<section class="band dark"><div class="wrap">
  <div class="head rv"><div><h2>{t("El mapa de la familia", "Our family’s project map")}</h2></div>
  <p class="lead">{t("Desde Málaga hasta Canarias y Cartagena de Indias. Elige un proyecto para conocer su historia.", "From Málaga to the Canary Islands and Cartagena de Indias. Choose a project to explore its story.")}</p></div>
  {costa_map(P)}
  {portfolio_stats()}
  <div class="row rv" style="margin-top:30px"><a class="btn solid" href="trayectoria/">{t("Ver trayectoria", "Explore our history")}</a></div>
</div></section>
<section class="band dark home-family"><div class="wrap split">
  <div class="rv"><h2 style="margin-top:16px">{t("Una familia que construye para quedarse", "A family that builds for generations")}</h2></div>
  <div class="rv"><p class="lead">{t("En Grupo SOMAR promovemos viviendas pensadas para durar. Invertimos nuestro propio capital y gestionamos los inmuebles con socios profesionales. Buscamos preservar el patrimonio familiar y obtener una rentabilidad sensata a lo largo del ciclo inmobiliario.", "At Grupo SOMAR we build homes to last. We invest our own capital and manage our properties with specialist partners. Our aim is to protect the family’s capital and earn a reasonable return over the property cycle.")}</p>
  <div class="data" style="margin-top:28px"><div><b>{t("Promover", "Develop")}</b><span>{t("Vivienda nueva", "New homes")}</span></div><div><b>{t("Invertir", "Invest")}</b><span>{t("Patrimonio propio", "Own capital")}</span></div><div><b>{t("Gestionar", "Manage")}</b><span>{t("Con socios", "With partners")}</span></div></div>
  <div class="row" style="margin-top:28px"><a class="btn solid" href="nosotros/">{t("Conócenos", "About us")}</a></div></div>
</div></section>
{cta(P)}
'''
pages.append(page("index.html", ("Grupo SOMAR Properties · Promotora familiar en la Costa del Sol",
     "Grupo SOMAR Properties · Family property developer on the Costa del Sol"),
     "Grupo SOMAR Properties: grupo inmobiliario familiar de Málaga desde 1965, dirigido por los hermanos Ramos. Arquitectura, construcción, interiorismo y viviendas llave en mano en la Costa del Sol.", body))

# PROYECTOS
body = f'''
<section class="wrap catalogue">
  <div class="head rv"><h1>{t("Proyectos", "Projects")}</h1>
  <p class="lead">{t("Viviendas disponibles, patrimonio en gestión y proyectos en desarrollo y en obra en la Costa del Sol.", "Explore homes for sale, properties we manage and projects in development or under construction on the Costa del Sol.")}</p></div>
  <div class="chips" id="chips" role="group" {localized_attr("aria-label", ("Filtrar proyectos", "Filter projects"))} inert>
    <button type="button" data-c="all" aria-pressed="true">{t("Todos", "All")}<em>{4 + len(ACTIVE)}</em></button>
    <button type="button" data-c="venta" aria-pressed="false">{t("En venta", "For sale")}<em>1</em></button>
    <button type="button" data-c="gestion" aria-pressed="false">{t("En gestión", "Managed")}<em>1</em></button>
    <button type="button" data-c="desarrollo" aria-pressed="false">{t("En desarrollo", "In development")}<em>{sum(p["category"]=="desarrollo" for p in ACTIVE)}</em></button>
    <button type="button" data-c="obra" aria-pressed="false">{t("En obra", "Under construction")}<em>{sum(p["category"]=="obra" for p in ACTIVE)}</em></button>
    <button type="button" data-c="anterior" aria-pressed="false">{t("Trayectoria", "Track record")}<em>{1 + sum(p["category"]=="anterior" for p in ACTIVE)}</em></button>
    <button type="button" data-c="futuro" aria-pressed="false">{t("Futuros", "Upcoming")}<em>1</em></button>
  </div>
  <div class="cards">
    {card("campanario-golf-villas/", "r8-002", t("3 de 8 disponibles", "3 of 8 available"), "Campanario Golf Villas", t("El Campanario Golf, Estepona · 8 villas con piscina privada.", "El Campanario Golf, Estepona · 8 villas with private pools."), t("Ver las villas", "View the villas"), cat="venta", wide=True, sizes="(max-width:760px) 90vw, min(90vw, 1188px)")}
    {card("edificio-museo/", "museo-fachada", t("En gestión", "Under management"), t("Edificio Museo", "Edificio Museo"), t("Centro histórico, Málaga · 14 apartamentos.", "Málaga’s old town · 14 apartments."), t("Ver el edificio", "Explore the building"), cat="gestion")}
    {"".join(project_card(project) for project in ACTIVE)}
    {card("../trayectoria/", "h-donajulia", t("Trayectoria · desde 1965", "Track record · since 1965"), t("Seis décadas de proyectos", "Six decades of projects"), t("Desde el primer estudio de arquitectura en 1965 hasta los proyectos con César Pelli y Rafael Moneo.", "From our first architecture practice in 1965 to projects with César Pelli and Rafael Moneo."), t("Ver trayectoria", "Explore our history"), cat="anterior", off=True)}
    {card("../nosotros/#oportunidades", "", t("Próximamente", "Coming soon"), t("Próximo proyecto", "Next project"), t("Estudiamos suelo y edificios para rehabilitar en la Costa del Sol.", "We consider land for development and buildings for refurbishment on the Costa del Sol."), t("Proponer un inmueble", "Tell us about your property"), cat="futuro", off=True, ghost=True)}
  </div>
</section>
{cta("../")}
'''
pages.append(page("proyectos/index.html", ("Proyectos · Grupo SOMAR Properties",
     "Projects · Grupo SOMAR Properties"), "Campanario Golf Villas, Edificio Museo, Los Almendrales y Casa Chilches. Proyectos de Grupo SOMAR en la Costa del Sol.", body))

# CAMPANARIO GOLF VILLAS
P = "../../"
def area(value, with_unit=True):
    """Misma precisión que el dato del plano, también en la tabla sin unidades."""
    unit = " m²" if with_unit else ""
    return t(value + unit, value.replace(",", ".") + unit)


def villa_card(n, v, base):
    return card(f"{base}villa-{n}/", v["hero"], t("Disponible", "Available"), f"Villa {n}",
                f'{v["short"]}<span class="mini"><span>{area(v["plot"])} {t("parcela","plot")}</span><span>{area(v["tot"])} {t("total","total")}</span><span>{v["bed"]} {t("dorm.","bed")}</span></span>',
                t("Ver la villa", "View villa"), sizes="(max-width:960px) 90vw, min(29vw, 376px)").replace('class="card rv"', 'class="card villa rv"')
exec(open(os.path.join(ROOT, "_build", "campanario.py")).read())
exec(open(os.path.join(ROOT, "_build", "explorar.py")).read())

inside = [("r4-006", ROOM_ALT[3]), ("r5-008", ROOM_ALT[4]), ("r8-006", ROOM_ALT[3]), ("r5-012", ROOM_ALT[6]), ("r4-010", ROOM_ALT[5]), ("r8-008", ROOM_ALT[4]), ("c4-000", ("Bodega acristalada", "Glass wine cellar"))]
rail = "".join(f'<figure><div class="ph">{gallery_link(s, a, "camp")}</div><figcaption>{t(*a)}</figcaption></figure>' for s, a in inside)
SPECS = [
 ('<path d="M4 20h16M6 20V10l6-5 6 5v10"/><path d="M9 14h6"/>', t("Arquitectura contemporánea", "Contemporary architecture"), t("Piedra natural, grandes ventanales y volúmenes limpios que se abren al jardín.", "Natural stone and large windows open the living spaces to the garden.")),
 ('<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>', t("Placas solares", "Solar panels"), t("Integradas en la arquitectura para reducir el consumo.", "Integrated solar panels help reduce energy use.")),
 ('<path d="M4 12h16M4 7h10M4 17h13"/><circle cx="18" cy="7" r="2"/>', t("Aerotermia", "Air source heat pumps"), t("Climatización eficiente todo el año.", "Efficient heating and cooling throughout the year.")),
 ('<rect x="6" y="3" width="12" height="18" rx="3"/><path d="M10 17h4"/>', t("Casa inteligente", "Smart home"), t("Control de clima, luz y seguridad desde el móvil.", "Control climate, lighting and security from your phone.")),
 ('<path d="M3 21h18M5 21V8h14v13"/><path d="M5 12h14M5 16h14"/>', t("Acabados de primera", "Premium finishes"), t("Porcelánico de gran formato 90×90, tarima en planta alta y baños en piedra.", "Large-format 90×90 porcelain tiles, plank flooring upstairs and stone finishes in the bathrooms.")),
 ('<path d="M12 3c4 4 6 7 6 10a6 6 0 0 1-12 0c0-3 2-6 6-10Z"/>', t("Piscina privada", "Private pool"), t("Cada villa tiene su propia piscina y un jardín frente al golf.", "Each villa has its own pool and a garden overlooking the golf course.")),
]
specs = "".join(f'<div class="rv"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true">{i}</svg><h3>{h}</h3><p>{p}</p></div>' for i, h, p in SPECS)
body = f'''
<section class="hero">
  <div class="bg">{pic("r8-002", ("Jardín y piscina de Campanario Golf Villas", "Garden and pool at Campanario Golf Villas"), eager=True, hero=True)}</div>

  <div class="in">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><a href="../">{t("Proyectos","Projects")}</a><span>/</span><span>Campanario Golf Villas</span></nav>
    <h1>Campanario Golf Villas</h1>
    <p class="lead">{t("Ocho villas con piscina privada frente a El Campanario Golf, en la Nueva Milla de Oro de Estepona. Quedan las villas 4, 5 y 8.", "Eight contemporary villas with private pools overlook El Campanario Golf on Estepona’s New Golden Mile. Villas 4, 5 and 8 are available.")}</p>
    <div class="row on-img"><a class="btn solid" href="#masterplan">{t("Comparar villas", "Compare villas")}</a><a class="btn" href="{P}contacto/?interes=Campanario">{t("Consultar precio", "Ask about price")}</a></div>
    {stats([("3 / 8", t("Disponibles", "Available")), ("4–5", t("Dormitorios", "Bedrooms")), ("363–530 m²", t("Construidos", "Built")), ("50′", t("Al aeropuerto", "To the airport"))])}
  </div>
</section>
<section class="band"><div class="wrap split">
  <div class="rv"><h2 style="margin-top:16px">{t("Naturaleza y arquitectura, en equilibrio", "Nature and architecture, in balance")}</h2>
  <p class="lead" style="margin-top:22px">{t("Cada villa tiene su propia distribución. Todas tienen salón diáfano, cocina de diseño equipada, dormitorios en suite y amplio espacio de almacenaje. En las villas más amplias, otra estancia puede ser despacho o dormitorio de invitados.", "Each villa has its own layout, with an open-plan living room facing the garden, a fitted designer kitchen, en suite bedrooms and ample storage. In the larger villas, an extra room can serve as a study or guest bedroom.")}</p>
  <div class="data" style="margin-top:28px">{journey_times()}</div></div>
  <div class="ph rv" style="aspect-ratio:4/5">{pic("r4-002", ("Villa con piscina y palmeras", "Villa with a pool and palm trees"), "(max-width:860px) 100vw, 50vw")}</div>
</div></section>
{masterplan()}
<section class="band" id="villas"><div class="wrap">
  <div class="head rv"><div><h2>{t("Las tres últimas villas", "The last three villas")}</h2></div><p class="lead">{t("Precio a consultar. Pide el dossier completo con planos y memoria de calidades.", "Price on request. Ask us for the full brochure with floor plans and specifications.")}</p></div>
  <div class="villas">{"".join(villa_card(n, v, "") for n, v in VILLAS.items())}</div>
</div></section>
<section class="band dark" data-rail><div class="wrap">
  <div class="head rv" style="align-items:end"><div><h2>{t("Por dentro", "Inside")}</h2></div><div class="rail-nav"><button type="button" data-dir="-1">{t("Anterior", "Previous")}</button><button type="button" data-dir="1">{t("Siguiente","Next")}</button></div></div>
  <div class="rail rv">{rail}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="head rv"><div><h2>{t("Confort y eficiencia", "Comfort and efficiency")}</h2></div><p class="lead">{t("Puedes añadir una bodega a medida, gimnasio equipado, sauna, interiorismo llave en mano, seguridad y gestión del alquiler vacacional.", "Options include a bespoke wine cellar, a fully equipped gym, a sauna, turnkey interior design, security and holiday rental management.")}</p></div>
  <div class="specs">{specs}</div>
</div></section>
{cta(P, interes="Campanario")}
'''
pages.append(page(CAMP + "index.html", ("Campanario Golf Villas · Villas en venta en Estepona · Grupo SOMAR",
     "Campanario Golf Villas · Villas for sale in Estepona · Grupo SOMAR"),
     "Últimas 3 villas de 4 y 5 dormitorios con piscina privada frente al golf de El Campanario, Estepona. Fotos, planos, superficies y precio a consultar.", body, og="r8-002"))

# VILLA (una página por villa)
ids = list(VILLAS)
for n, v in VILLAS.items():
    P = "../../../"
    data = "".join(f'<div><b>{area(v[k])}</b><span>{LBL[k]}</span></div>' for k in ("plot", "built", "ter", "cov", "park", "base", "pool", "tot"))
    i = ids.index(n); prv, nxt = ids[i - 1], ids[(i + 1) % len(ids)]
    body = f'''
<section class="hero short villa-hero">
  <div class="bg">{pic(v["hero"], (f"Villa {n}, fachada y piscina en Campanario Golf Villas", f"Villa {n}, façade and pool at Campanario Golf Villas"), eager=True, hero=True)}</div>
  <div class="in">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><a href="../../">{t("Proyectos","Projects")}</a><span>/</span><a href="../">Campanario Golf Villas</a><span>/</span><span>Villa {n}</span></nav>
    <h1>Villa {n}</h1>
    <p class="lead">{v["short"]}</p>
    <div class="row on-img">
      <a class="btn solid" data-tour href="#recorrido">{t("Recorrer la villa", "Tour the villa")}</a>
      <button class="btn" type="button" data-explore hidden aria-haspopup="dialog" aria-controls="studio">{t("Explorar en 3D", "Explore in 3D")}</button>
      <a class="plans-link" href="#planos">{t("Ver planos", "Floor plans")}</a>
      {share_link()}
      <a class="visit-link" {villa_whatsapp(n)}>{t("Hablar por WhatsApp", "Chat on WhatsApp")}</a>
    </div>
    {stats([(area(v["plot"]), t("Parcela","Plot")), (area(v["tot"]), t("Total construido","Total built")), (str(v["bed"]), t("Dormitorios","Bedrooms")), (v["bath"], t("Baños","Bathrooms"))])}
  </div>
</section>
{explorer(n, v["pool"], t, localized_attr)}
{intent_dialog(n)}
{tour(n)}
{drawings(n, data)}
<section class="band nearby"><div class="wrap">
  <div class="split">
    <div>
      <h2>{t("Qué hay cerca", "Nearby")}</h2>
      <p class="lead">{t("Tiempos aproximados desde El Campanario Golf, en la Nueva Milla de Oro de Estepona.", "Approximate journey times from El Campanario Golf on Estepona’s New Golden Mile.")}</p>
      <a href="../#masterplan">{t("Comparar las tres villas", "Compare all three villas")}</a>
    </div>
    <div class="distances">{journey_times()}</div>
  </div>
  <div class="pager">
    <a href="../villa-{prv}/"><span class="label">{t("Anterior","Previous")}</span><h3>Villa {prv}</h3></a>
    <a href="../villa-{nxt}/"><span class="label">{t("Siguiente","Next")}</span><h3>Villa {nxt}</h3></a>
  </div>
</div></section>
{cta(P, img=f"r{n}-014", title=t(f"Visita la Villa {n}", f"Visit Villa {n}"),
     text=t("Precio a consultar. Pide el dossier o acuerda una visita con la familia.", "Price on request. Ask the family for a brochure or arrange a viewing."),
     interes=f"Villa%20{n}", whatsapp=villa_whatsapp(n))}
'''
    pages.append(page(f"{CAMP}villa-{n}/index.html", f"Villa {n} · Campanario Golf Villas, Estepona · Grupo SOMAR",
         f"Villa {n} en El Campanario Golf, Estepona: {v['bed']} dormitorios, parcela de {v['plot']} m², {v['tot']} m² construidos, piscina privada y sótano de {v['base']} m². Fotos y planos.", body, og=v["hero"], contact_bar=villa_contact(n)))

# EDIFICIO MUSEO
BOOKING = "https://www.sohohoteles.com/destinos/apartamentos-soho-boutique-museo-1-llave/"
P = "../../"
TYPES = [("35 m²", "Loft", t("Para 2 · hasta 3", "Sleeps 2 · up to 3")), ("60 m²", t("1 dormitorio", "1 bedroom"), t("Para 2 · hasta 4", "Sleeps 2 · up to 4")),
         ("55 m²", t("Dúplex 2 dormitorios", "2-bedroom duplex"), t("Terraza con vistas a la Alcazaba", "Terrace facing the Alcazaba"))]
body = f'''
<section class="hero">
  <div class="bg">{pic("museo-fachada", ("Fachada blanca del edificio con balcones de forja en el centro de Málaga", "White façade with wrought-iron balconies in central Málaga"), eager=True, hero=True)}</div>

  <div class="in">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><a href="../">{t("Proyectos","Projects")}</a><span>/</span><span>{t("Edificio Museo","Edificio Museo")}</span></nav>
    <h1>{t("Edificio Museo","Edificio Museo")}</h1>
    <p class="lead">{t("En la calle Marquesa de Moya, a dos minutos del Museo Picasso, la familia es propietaria de un edificio de 14 apartamentos en el centro histórico de Málaga.", "Our family owns this building of 14 apartments on Calle Marquesa de Moya in Málaga’s old town, two minutes from the Picasso Museum.")}</p>
    <div class="row on-img"><a class="btn solid" href="{BOOKING}">{t("Reservar en Soho Boutique","Book with Soho Boutique")}</a></div>
    {stats([("14", t("Apartamentos","Apartments")), ("2′", "Museo Picasso"), ("3′", "Alcazaba"), ("5′", t("Catedral","Cathedral"))])}
  </div>
</section>
<section class="band"><div class="wrap split">
  <div class="rv"><h2 style="margin-top:16px">{t("Patrimonio familiar","A family property")}</h2>
  <p class="lead" style="margin-top:22px">{t("El Edificio Museo forma parte del patrimonio de la familia a largo plazo. Soho Boutique Hotels gestiona sus 14 apartamentos turísticos en el centro histórico de Málaga.", "We hold Edificio Museo as a long-term investment for our family. Soho Boutique Hotels operates its 14 holiday apartments in Málaga’s old town.")}</p>
  <div class="data" style="margin-top:28px">{"".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b, _ in TYPES)}</div></div>
  <div class="ph rv" style="aspect-ratio:1">{pic("museo-entrada", ("Entrada del edificio con la placa de Soho Boutique", "Building entrance with the Soho Boutique sign"), "(max-width:860px) 100vw, 50vw")}</div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap split">
  <div class="walk-copy"><h2>{t("A dos minutos del Museo Picasso", "Two minutes from the Picasso Museum")}</h2>
  <p class="lead">{t("Desde la calle Marquesa de Moya se llega a pie a la Alcazaba en tres minutos y a la Catedral en cinco. Los catorce apartamentos se distribuyen entre lofts, apartamentos de un dormitorio y dúplex.", "From Calle Marquesa de Moya, the Alcazaba is a three-minute walk away and the cathedral is five minutes away. The fourteen apartments include lofts, one-bedroom apartments and duplexes.")}</p>
  <a class="btn solid" href="{BOOKING}">{t("Reservar en Soho Boutique", "Book with Soho Boutique")}</a></div>
  {museum_walk()}
</div></section>
<section class="band dark"><div class="wrap">
  <div class="head rv"><div><h2>{t("Tres formas de quedarse","Three ways to stay")}</h2></div></div>
  <div class="specs">{"".join(f'<div class="rv"><span class="label">{c}</span><h3>{b} · {a}</h3><p>{t("Cocina equipada, baño completo, wifi y aire acondicionado.","Fitted kitchen, full bathroom, Wi-Fi and air conditioning.")}</p></div>' for a, b, c in TYPES)}</div>
  <div class="mosaic rv" style="margin-top:28px;grid-auto-rows:clamp(160px,20vw,300px)">{gallery_link("museo-fachada", ("Fachada del edificio", "Building façade"), "m", "w2 h2")}{gallery_link("museo-duplex", ("Dormitorio de un dúplex", "Bedroom in a duplex"), "m", "w2")}{gallery_link("museo-loft", ("Loft con salón y cocina", "Loft with living room and kitchen"), "m")}{gallery_link("museo-entrada", ("Entrada del edificio", "Building entrance"), "m")}</div>
</div></section>
{cta(P, img="museo-fachada", title=t("Sobre el Edificio Museo", "About Edificio Museo"), text=t("Para estancias y reservas, contacta con Soho Boutique Hotels. Para consultas sobre el edificio, habla con la familia.", "For stays and reservations, contact Soho Boutique Hotels. For enquiries about the building, speak to the family."), interes="Museo")}
'''
pages.append(page("proyectos/edificio-museo/index.html", ("Edificio Museo · 14 apartamentos en el centro de Málaga · Grupo SOMAR",
     "Edificio Museo · 14 apartments in central Málaga · Grupo SOMAR"),
     "Edificio de 14 apartamentos boutique en calle Marquesa de Moya, centro histórico de Málaga, explotado por Soho Boutique Hotels.", body, og="museo-fachada"))

for project in ACTIVE:
    pages.append(concept_page(project))

# NOSOTROS
P = "../"
VALS = [
    (t("Largo plazo", "A long view"),
     t("Invertimos nuestro propio patrimonio. Cada proyecto tiene que tener sentido dentro de diez años.",
       "We invest our own capital. Each project has to make sense ten years from now.")),
    (t("Calidad sin atajos", "Quality without shortcuts"),
     t("Materiales nobles, buena arquitectura y luz mediterránea en cada estancia.",
       "Fine materials, thoughtful architecture and Mediterranean light in every room.")),
    (t("Trato directo", "Personal contact"),
     t("Desde la primera llamada hasta la entrega de llaves, hablas con la familia que está detrás del proyecto.",
       "From your first call to the day you collect your keys, you speak to the family behind the project.")),
]
body = f'''
<section class="about wrap">
  <div>
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><span>{t("Nosotros","About")}</span></nav>
    <h1>{t("Una familia que construye para quedarse","A family that builds for generations")}</h1>
  </div>
  <figure class="drawing">
    <div class="compare">
      {pic("r5-000", ("Villa 5, fachada y piscina de El Campanario Golf", "Villa 5, façade and pool at El Campanario Golf"), "(max-width: 900px) 100vw, min(65vw, 1000px)", eager=True)}
      <img class="outline" src="{P}img/villa-dibujo.svg" width="1600" height="843" decoding="async" fetchpriority="low" alt="" hidden>
      <input type="range" min="0" max="100" value="40" {localized_attr("aria-label", ("Porcentaje de dibujo sobre la infografía de la Villa 5", "Percentage of drawing over the Villa 5 rendering"))} hidden>
      <span aria-hidden="true"></span>
    </div>
    <figcaption><a href="{P}{CAMP}villa-5/">Villa 5</a><span hidden>{t("Desliza del dibujo a la infografía", "Slide between drawing and rendering")}</span></figcaption>
  </figure>
  <div class="about-intro">
    <p class="lead">{t("En 1965, nuestro abuelo, Eduardo Ramos Guerbós, abrió su estudio de arquitectura en Málaga. Hoy, tres generaciones después, seguimos construyendo en la Costa del Sol.",
      "Our grandfather, Eduardo Ramos Guerbós, opened his architecture practice in Málaga in 1965. Today, three generations on, we still build on the Costa del Sol.")}</p>
    <a class="btn solid" href="{P}trayectoria/">{t("Conoce nuestra historia", "Explore our history")}</a>
  </div>
</section>
<section class="practice dark">
  <div class="wrap split">
    <div>
      <h2>{t("Tres generaciones en Málaga", "Three generations in Málaga")}</h2>
      <p class="lead">{t("En Grupo SOMAR reunimos tres generaciones de una familia malagueña dedicada a la arquitectura, la promoción, la construcción y la gestión inmobiliaria. Hoy lo dirigen los hermanos Borja, Iñigo, Enrique y Fernando Ramos.",
          "Grupo SOMAR brings together three generations of a Málaga family working in architecture, property development, construction and management. It is now run by the brothers Borja, Iñigo, Enrique and Fernando Ramos.")}</p>
      <p class="lead">{t("Invertimos nuestro propio capital en las viviendas que promovemos. Trabajar en familia nos permite seguir de cerca tanto el diseño de cada casa como su cuidado a lo largo del tiempo.",
          "We invest our own capital in the homes we develop. Working as a family lets us stay closely involved in the design of each home and its care over the years.")}</p>
      <a class="text-link" href="{P}proyectos/">{t("Ver proyectos", "View projects")}</a>
    </div>
    <dl>{"".join(f'<div><dt>{h}</dt><dd>{p}</dd></div>' for h, p in VALS)}</dl>
  </div>
  <div class="wrap">{portfolio_stats()}</div>
</section>
{family_sections()}
<section class="wrap split opportunity" id="oportunidades">
  <div class="ph">{pic("r5-002", ("Villa 5 con muro de piedra natural", "Villa 5 with a natural stone wall"), "(max-width:860px) 95vw, min(42vw, 570px)")}</div>
  <div><h2>{t("¿Tienes un solar o un edificio?", "Own a plot or a building?")}</h2>
    <p class="lead">{t("Estudiamos solares y edificios para rehabilitar en la Costa del Sol. Cuéntanos dónde está tu inmueble y cómo es.", "We consider plots of land and buildings for refurbishment on the Costa del Sol. Tell us about your property and its location.")}</p>
    <a class="btn solid" href="{P}contacto/?interes=Suelo">{t("Habla con la familia", "Talk to the family")}</a>
  </div>
</section>
'''
pages.append(page("nosotros/index.html", ("Nosotros · Grupo SOMAR Properties",
     "About us · Grupo SOMAR Properties"), "Grupo SOMAR es una empresa familiar que promueve, invierte y gestiona vivienda en la Costa del Sol.", body, og="r5-000"))

pages.extend(history_pages)
exec(open(os.path.join(ROOT, "_build", "inversores.py")).read())

# CONTACTO
P = "../"
TOPICS = [
    ("Otro", "Consulta general", "General enquiry"),
    ("Campanario", "Campanario Golf Villas"),
    *((f"Villa {n}", f"Villa {n}") for n in VILLAS),
    ("Museo", "Edificio Museo"),
    ("Suelo", "Solar o edificio", "Plot or building"),
    ("Inversion", "Inversión", "Investment"),
]
options = "".join(
    f'<option value="{value}" data-topic-es="{labels[0]}" data-topic-en="{labels[-1]}">{labels[0]}</option>'
    for value, *labels in TOPICS
)
body = f'''
<section class="contact wrap">
  <div>
    <h1>{t("Hablemos", "Let’s talk")}</h1>
    <p class="lead">{t("Te respondemos nosotros, la familia. Puedes pedir el dossier, concertar una visita o preguntarnos por un proyecto. Precio a consultar.",
       "You’ll hear directly from the family. Ask for a brochure, arrange a viewing or tell us which project interests you. Price on request.")}</p>
    <div class="cways">
    <a href="https://wa.me/{WA}"><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11.6a8.4 8.4 0 0 1-12.3 7.4L4 20l1.1-3.5A8.4 8.4 0 1 1 20 11.6Z"/><path d="M9 8.6c.2 2.9 2.6 5.3 5.4 5.6l1-1.2-1.6-.9-.8.7a4 4 0 0 1-2.2-2.2l.7-.8-.9-1.6Z"/></svg></i><span><small>WhatsApp</small><b>{PHONE}</b></span><em>{t("Escribir","Message")}</em></a>
    <a href="tel:+{WA}"><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3.5h2.6l1.3 4-2 1.3a11 11 0 0 0 6.7 6.7l1.3-2 4 1.3v2.6a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z"/></svg></i><span><small>{t("Teléfono","Phone")}</small><b>{PHONE}</b></span><em>{t("Llamar","Call")}</em></a>
    <a href="mailto:{MAIL}"><i><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/></svg></i><span><small>Email</small><b>{MAIL}</b></span><em>{t("Escribir","Write")}</em></a>
    </div>
    <p class="home-office">Marbella · Málaga</p>
  </div>
  <form class="form" id="form" data-wa="{WA}" data-recipient="{MAIL}" aria-labelledby="f-title">
    <h2 id="f-title">{t("Tu consulta", "Your enquiry")}{LOGO}</h2>
    <fieldset disabled>
      <div class="two">
        <div>
          <label for="f-name">{t("Nombre", "Name")}</label>
          <input id="f-name" required autocomplete="name">
          <small id="f-name-error" hidden>{t("Escribe tu nombre.", "Enter your name.")}</small>
        </div>
        <div>
          <label for="f-contact">{t("Teléfono o email", "Phone or email")}</label>
          <input id="f-contact" required autocomplete="email" autocapitalize="none" spellcheck="false">
          <small id="f-contact-error" hidden>{t("Indica un teléfono o un email válido.", "Enter a valid phone number or email address.")}</small>
        </div>
      </div>
      <div>
        <label for="f-topic">{t("Me interesa", "I’m interested in")}</label>
        <select id="f-topic">{options}</select>
      </div>
      <div>
        <label for="f-msg">{t("Mensaje (opcional)", "Message (optional)")}</label>
        <textarea id="f-msg" rows="3"></textarea>
      </div>
      <div class="sendrow">
        <button class="btn solid" type="submit" data-via="mail">{t("Enviar por email", "Send by email")}</button>
        <button class="btn btn-wa" type="submit" data-via="wa">{t("Enviar por WhatsApp", "Send via WhatsApp")}</button>
      </div>
    </fieldset>
    <p class="mute" role="status" aria-atomic="true">
      <span id="f-offline">{t("Activa JavaScript para enviar el formulario. También puedes llamarnos o escribirnos por WhatsApp.", "Enable JavaScript to send the form. You can also call us or send a WhatsApp message.")}</span>
      <span id="f-note" hidden>{t("Te llega directamente. En WhatsApp podrás revisar el mensaje antes de enviarlo.", "It comes straight to you. On WhatsApp, you can review your message before sending it.")}</span>
      <span id="f-ok" hidden>{t("✓ Enviado correctamente. Gracias por escribirnos.", "✓ Sent successfully. Thank you for getting in touch.")}</span>
      <span id="f-err" hidden>{t("No pudimos confirmar el envío. Conservamos tu mensaje aquí para que puedas volver a intentarlo o enviarlo por WhatsApp.", "We couldn’t confirm delivery. Your message is still here so you can try again or send it via WhatsApp.")}</span>
      <span id="f-wait" hidden>{t("Enviando…", "Sending…")}</span>
      <span id="f-fallback" hidden>{t(f"Revisa y envía el mensaje en WhatsApp. Si no se ha abierto, escríbenos al {PHONE}.", f"Review and send the message in WhatsApp. If it didn’t open, message us on {PHONE}.")}</span>
    </p>
  </form>
</section>
'''
pages.append(page("contacto/index.html", ("Contacto · Grupo SOMAR Properties",
     "Contact · Grupo SOMAR Properties"), "Contacta con Grupo SOMAR por WhatsApp, teléfono o email: visitas, dossier y precios de las villas de El Campanario Golf.", body))

# SOMAR EN DATOS (página de hechos y preguntas frecuentes, legible para personas y para IA)
def available_homes(lang):
    """La ficha, las preguntas, su JSON-LD y llms.txt usan las mismas superficies."""
    es = lang == "es"
    numbers = [str(n) for n in VILLAS]
    names = ", ".join(numbers[:-1]) + (" y " if es else " and ") + numbers[-1]
    lines = [f"Quedan las villas {names}. Tienen 4 o 5 dormitorios (Villa 4: 4; Villa 5: 4; Villa 8: 5), piscina privada, jardín con vistas al campo de golf y sótano polivalente." if es else
             f"Villas {names} are available. They have 4 or 5 bedrooms (Villa 4: 4; Villa 5: 4; Villa 8: 5), a private pool, a garden overlooking the golf course and a multi-purpose basement."]
    for n, v in VILLAS.items():
        plot, total, basement = (v[key] for key in ("plot", "tot", "base"))
        if es:
            baths = "3 baños y aseo" if v["bathn"] == "3½" else f'{v["bathn"]} baños'
            garage = " con garaje para dos coches" if n == 5 else ""
            lines.append(f"La Villa {n} tiene una parcela de {plot} m², {total} m² construidos en total, {baths} y un sótano de {basement} m²{garage}.")
        else:
            baths = "3 bathrooms plus a WC" if v["bathn"] == "3½" else f'{v["bathn"]} bathrooms'
            garage = " with a two-car garage" if n == 5 else ""
            plot, total, basement = (value.replace(",", ".") for value in (plot, total, basement))
            lines.append(f"Villa {n} has a {plot} m² plot, {total} m² of total built area, {baths} and a {basement} m² basement{garage}.")
    return "\n\n".join(lines)

FAQ_VILLAS = [
    ("¿Dónde están las Campanario Golf Villas?", "Where are the Campanario Golf Villas?",
     "En la urbanización de El Campanario Golf, Estepona, en la Nueva Milla de Oro, el tramo de costa entre San Pedro Alcántara (Marbella) y Estepona, dentro del llamado Triángulo del Golf (campos de El Campanario, El Paraíso y La Atalaya). Están a unos 9 minutos de San Pedro, 15 de Puerto Banús, 17 de Estepona y 50 del aeropuerto de Málaga.",
     "At El Campanario Golf, Estepona, on the New Golden Mile between San Pedro Alcántara (Marbella) and Estepona, in the Golf Triangle (El Campanario, El Paraíso and La Atalaya courses). About 9 minutes from San Pedro, 15 from Puerto Banús, 17 from Estepona and 50 from Málaga airport."),
    ("¿Qué villas quedan disponibles y cómo son?", "Which villas are still available and what are they like?",
     available_homes("es"), available_homes("en")),
    ("¿Qué calidades tienen las villas?", "What are the villas' specifications?",
     "Arquitectura contemporánea con piedra natural y grandes ventanales, placas solares integradas, climatización por aerotermia, casa inteligente, porcelánico de gran formato 90×90 en planta baja y sótano, tarima en planta alta, baños en piedra y suite principal con vestidor y terraza.",
     "The villas have natural stone finishes, large windows, integrated solar panels, air source heat pumps and smart home controls. Finishes include large-format 90×90 porcelain tiles on the ground floor and in the basement, plank flooring upstairs and stone bathrooms. The main suite has a dressing room and a terrace."),
    ("¿Se pueden personalizar las villas?", "Can the villas be customised?",
     "Sí. Se pueden añadir bodega acristalada a medida, gimnasio equipado, sauna, interiorismo llave en mano, sistema de seguridad y gestión de la propiedad y del alquiler vacacional.",
     "Yes. Options include a custom glass wine cellar, equipped gym, sauna, turnkey interior design, a security system, and property and holiday-rental management."),
    ("¿Cuánto cuestan las villas y en qué fase están?", "How much do the villas cost and what stage are they at?",
     "Precio a consultar. La familia facilita el dossier completo con los planos y la memoria de calidades. Las villas están en la fase final de obra.",
     "Price on request. The family can provide the full brochure, including floor plans and specifications. The villas are in the final stage of construction."),
    ("¿Cómo puedo visitarlas o pedir información?", "How can I arrange a viewing or request information?",
     f"Puedes hablar directamente con la familia por WhatsApp o teléfono en el {PHONE}, por email en {MAIL} o a través del formulario de la web.",
     f"Contact the family directly by WhatsApp or phone on {PHONE}, email {MAIL} or use the form on this website."),
]

FAQ_MUSEO = [
    ("¿Qué es el Edificio Museo?", "What is Edificio Museo?",
     "Un edificio propiedad de SOMAR en la calle Marquesa de Moya, en el centro histórico de Málaga, a 2 minutos del Museo Picasso, 3 de la Alcazaba y 5 de la Catedral. Tiene 14 apartamentos (lofts de 35 m², apartamentos de 1 dormitorio de 60 m² y dúplex de 2 dormitorios de 55 m² con terraza a la Alcazaba) que explota Soho Boutique Hotels como alojamiento turístico.",
     "A building owned by SOMAR on Calle Marquesa de Moya in Málaga's old town, 2 minutes from the Picasso Museum, 3 from the Alcazaba and 5 from the Cathedral. It has 14 apartments (35 m² lofts, 60 m² one-bedroom apartments and 55 m² two-bedroom duplexes with a terrace facing the Alcazaba), operated by Soho Boutique Hotels as tourist accommodation."),
]

FAQ_GROUP = [
    ("¿Qué es Grupo SOMAR Properties?", "What is Grupo SOMAR Properties?",
     "Grupo SOMAR Properties (también conocido como Grupo SOMAR o SOMAR) es un grupo inmobiliario familiar de Málaga, con sede en Marbella. La familia Ramos lleva tres generaciones en la arquitectura y la promoción inmobiliaria desde 1965, y hoy lo dirigen " + "los hermanos Borja, Iñigo, Enrique y Fernando Ramos" + ". Promueve, construye, invierte y gestiona vivienda de alto nivel en la Costa del Sol y la provincia de Málaga.",
     "Grupo SOMAR Properties (also known as Grupo SOMAR or SOMAR) is a Málaga family property group based in Marbella. The Ramos family has worked in architecture and property development for three generations since 1965, and the group is now run by the brothers Borja, Iñigo, Enrique and Fernando Ramos. It develops, builds, invests in and manages high-end homes on the Costa del Sol and across the province of Málaga."),
    ("¿Quién dirige Grupo SOMAR?", "Who runs Grupo SOMAR?",
     "Grupo SOMAR está dirigido por la tercera generación de la familia Ramos: los hermanos Borja, Iñigo, Enrique y Fernando Ramos. Continúan la labor que empezó en 1965 el arquitecto Eduardo Ramos Guerbós.",
     "Grupo SOMAR is run by the third generation of the Ramos family: the brothers Borja, Iñigo, Enrique and Fernando Ramos. They continue the work that architect Eduardo Ramos Guerbós began in 1965."),
    ("¿Qué servicios ofrece Grupo SOMAR?", "What does Grupo SOMAR do?",
     "SOMAR se encarga de todo el ciclo de una vivienda con un equipo propio: búsqueda de suelo o edificio, proyecto de arquitectura con estudio propio (Ramos y Ramos Arquitectos), licencias, construcción y dirección de obra (project management), diseño e interiorismo, entrega llave en mano, venta y, después, gestión de la propiedad y del alquiler vacacional. También rehabilita edificios e invierte en activos en renta.",
     "SOMAR handles the whole life of a home in-house: finding land or a building, architectural design through its own practice (Ramos y Ramos Arquitectos), permits, construction and project management, interior design, turnkey handover, sales and, afterwards, property and holiday-rental management. It also refurbishes buildings and invests in income-producing property."),
    ("¿Cuáles son sus proyectos actuales?", "What are its current projects?",
     "Campanario Golf Villas es una promoción propia de 8 villas en El Campanario Golf, Estepona. Quedan 3 a la venta. SOMAR también es propietaria del Edificio Museo, con 14 apartamentos turísticos en el centro histórico de Málaga, explotado por Soho Boutique Hotels. Los Almendrales está en desarrollo, Casa Chilches está en obra y las tres Villas El Limonar, en Málaga, ya están terminadas y vendidas.",
     "Campanario Golf Villas is SOMAR’s own development of 8 villas at El Campanario Golf in Estepona. Three are still for sale. SOMAR also owns Edificio Museo, a building with 14 holiday apartments in Málaga’s old town, operated by Soho Boutique Hotels. Los Almendrales is in development, Casa Chilches is under construction and the three El Limonar villas in Málaga are completed and sold."),
    ("¿Qué experiencia tiene la familia?", "What is the family’s background?",
     "La familia lleva tres generaciones en la arquitectura y la promoción inmobiliaria en Málaga. Eduardo Ramos Guerbós abrió su estudio en 1965. Le siguieron Ramos y Ramos Arquitectos en 1992 y Grupo Evemarina en 2001. Fundado por Borja Ramos, Grupo Evemarina desarrolló Doña Julia Golf Resort en Casares (650 ha, con campo de golf abierto en 2005) y proyectos con César Pelli en Las Palmas y Rafael Moneo en Málaga. Hoy Grupo SOMAR trabaja en pocos proyectos con capital propio.",
     "Three generations of the family have worked in architecture and property development in Málaga. Eduardo Ramos Guerbós opened his practice in 1965, followed by Ramos y Ramos Arquitectos in 1992 and Grupo Evemarina in 2001. Founded by Borja Ramos, Grupo Evemarina developed Doña Julia Golf Resort in Casares (650 ha, with a golf course opened in 2005) and undertook projects with César Pelli in Las Palmas and Rafael Moneo in Málaga. Today Grupo SOMAR focuses on a small number of projects funded with its own capital."),
    ("¿Cómo invierte Grupo SOMAR?", "How does Grupo SOMAR invest?",
     "SOMAR invierte capital familiar en promoción residencial, rehabilitación de edificios y activos en renta en la Costa del Sol. En proyectos concretos colabora con otras familias y socios estratégicos.",
     "SOMAR invests family capital in residential development, refurbishment and income-producing properties on the Costa del Sol. On selected projects it works with other families and strategic partners."),
    ("¿Qué proyectos estudia SOMAR?", "What projects does SOMAR consider?",
     "Estudia suelo y edificios para rehabilitar en la Costa del Sol.",
     "SOMAR considers sites and buildings for refurbishment on the Costa del Sol."),
]

P = "../"
FAQ_SECTIONS = [
    ("villas", "Campanario Golf Villas", FAQ_VILLAS, CAMP + "#masterplan", t("Comparar las villas", "Compare the villas")),
    ("museo", "Edificio Museo", FAQ_MUSEO, "proyectos/edificio-museo/", t("Conocer el edificio", "Explore the building")),
    ("casa-chilches", "Casa Chilches", CHILCHES_FAQ, CHILCHES_URL, t("Ver Casa Chilches", "Explore Casa Chilches")),
    ("grupo", "Grupo SOMAR", FAQ_GROUP, "nosotros/", t("Conocer a la familia", "Meet the family")),
]
FAQ = [item for _, _, entries, _, _ in FAQ_SECTIONS for item in entries]
facts = [
    (t("Nombre", "Name"), "Grupo SOMAR Properties"),
    (t("Tipo", "Type"), t("Empresa familiar", "Family business")),
    (t("Sede", "Head office"), "Marbella · Málaga"),
    (t("Zona", "Area"), "Costa del Sol"),
    (t("Actividad", "Activity"), t("Promover, invertir y gestionar", "Development, investment and management")),
    (t("Cartera actual", "Current portfolio"), t(f"{2 + len(ACTIVE)} proyectos", f"{2 + len(ACTIVE)} projects")),
    (t("Trayectoria familiar", "Family history"), t("Desde 1965", "Since 1965")),
    ("WhatsApp", f'<a href="https://wa.me/{WA}">{PHONE}</a>'),
]

def answer(text):
    """Evitar que m² o ha queden al principio del renglón sin su cifra."""
    return re.sub(r"\b\d+(?:[.,]\d+)? (?:m²|ha)\b", r'<span class="nw">\g<0></span>', html.escape(text))


def faq_section(anchor, title, entries, path, action):
    questions = "".join(
        f'<details><summary>{t(qe, qn)}</summary><p class="lead">{t(answer(ae), answer(an))}</p></details>'
        for qe, qn, ae, an in entries
    )
    return (f'<section><h3 id="{anchor}" tabindex="-1">{title}</h3>{questions}'
            f'<a class="text-link" href="{P}{path}">{action}</a></section>')

body = f"""
<section class="facts dark">
  <div class="wrap split">
    <div>
      <h1>{t("SOMAR en datos", "SOMAR at a glance")}</h1>
      <p class="lead">{t("La empresa, los proyectos y las respuestas a las preguntas que nos hacéis antes de una visita.", "The company, our projects and the questions we’re often asked before a viewing.")}</p>
      <a class="btn solid" href="#faq">{t("Ver preguntas frecuentes", "Browse questions")}</a>
    </div>
    <dl>{"".join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for label, value in facts)}</dl>
  </div>
</section>
<section class="wrap faq" id="faq">
  <div>
    <h2>{t("Preguntas frecuentes", "Frequently asked questions")}</h2>
    <nav {localized_attr("aria-label", ("Preguntas por tema", "Questions by topic"))}>
      {"".join(f'<a href="#{anchor}">{title}</a>' for anchor, title, *_ in FAQ_SECTIONS)}
    </nav>
  </div>
  <div>
    {"".join(faq_section(*section) for section in FAQ_SECTIONS)}
    <div class="row">
      <a class="btn solid" href="https://wa.me/{WA}">WhatsApp</a>
      <a class="btn" href="{P}contacto/">{t("Escribir a la familia", "Write to the family")}</a>
    </div>
  </div>
</section>
"""
pages.append(page("datos/index.html", ("SOMAR en datos · Preguntas frecuentes · Grupo SOMAR Properties",
     "SOMAR at a glance · Frequently asked questions · Grupo SOMAR Properties"),
     "Grupo SOMAR (SOMAR, Grupo SOMAR Properties) en datos: quién lo dirige, qué hace y sus proyectos en Málaga y la Costa del Sol.", body))

# llms.txt (resumen en Markdown para asistentes de IA; mismo contenido que la web)
with open("llms.txt", "w") as f:
    f.write("# Grupo SOMAR Properties (Grupo SOMAR · SOMAR)\n\n> Grupo inmobiliario familiar de Málaga, con tres generaciones en la arquitectura y la promoción desde 1965. Hoy lo dirigen los hermanos Borja, Iñigo, Enrique y Fernando Ramos. Con estudio de arquitectura propio, hace todo el ciclo: proyecto, licencias, construcción y dirección de obra (project management), interiorismo, entrega llave en mano, venta y gestión. / Málaga family property group, three generations in architecture and development since 1965, now run by the brothers Borja, Iñigo, Enrique and Fernando Ramos. In-house from design and construction management to interior design, turnkey handover, sales and management.\n\n")
    f.write("Nombres con los que se conoce / Also known as: Grupo SOMAR Properties, Grupo SOMAR, SOMAR, SOMAR Properties. Web oficial: " + SITE + "/ · LinkedIn: https://www.linkedin.com/company/gruposomarproperties/\n\n")
    f.write("## Qué hace SOMAR / What SOMAR does\n\n- Búsqueda de suelo y edificios\n- Proyecto de arquitectura con estudio propio (Ramos y Ramos Arquitectos)\n- Licencias y tramitación\n- Construcción, dirección de obra y project management\n- Diseño e interiorismo\n- Entrega de viviendas llave en mano\n- Venta y gestión de la propiedad y del alquiler vacacional\n- Rehabilitación de edificios e inversión en activos en renta\n\n")
    f.write(f"Marbella, Málaga · Contacto / Contact: WhatsApp y teléfono {PHONE} · {MAIL} · {SITE}/contacto/\n\n## Proyectos / Projects\n\n")
    f.write(f"- [Campanario Golf Villas]({SITE}/{CAMP}): 8 villas con piscina privada frente al golf de El Campanario, Estepona. Quedan 3 (villas 4, 5 y 8). Precio a consultar.\n")
    for n, v in VILLAS.items():
        f.write(f"  - [Villa {n}]({SITE}/{CAMP}villa-{n}/): parcela {v['plot']} m², {v['tot']} m² construidos, {v['bed']} dormitorios, sótano {v['base']} m², piscina {v['pool']} m².\n")
    f.write(f"- [Edificio Museo]({SITE}/proyectos/edificio-museo/): edificio en propiedad con 14 apartamentos turísticos en el centro histórico de Málaga (calle Marquesa de Moya), explotado por Soho Boutique Hotels.\n\n")
    for project in ACTIVE:
        f.write(f"- [{project['name'][0]}]({SITE}/proyectos/{project['slug']}/) · {state_text(project)} / {project['status'][1]}. {project['intro'][0]} Imágenes conceptuales.\n")
    f.write(f"\n## Más información / More\n\n- [SOMAR en datos y preguntas frecuentes]({SITE}/datos/)\n- [Nosotros]({SITE}/nosotros/)\n- [Trayectoria de la familia desde 1965]({SITE}/trayectoria/)\n- [Inversión / Investment]({SITE}/inversores/)\n- [Todos los proyectos]({SITE}/proyectos/)\n\n")
    f.write("## Trayectoria de la familia / Family track record\n\n")
    for h in HP:
        nm = h["name"] if "<span" not in h["name"] else "Ciudad de la Salud"
        year = f" ({h['year']})" if h["year"] else ""
        f.write(f"- [{nm}]({SITE}/trayectoria/{h['slug']}/){year}\n")
    f.write("\n## Preguntas frecuentes\n\n")
    for qe, _, ae, _ in FAQ:
        f.write(f"### {qe}\n{ae}\n\n")

# 404
body = f'''
<section class="wrap missing">
  <div>
    <h1>{t("Página no encontrada", "Page not found")}</h1>
    <p class="lead">{t("Error 404. Comprueba la dirección o vuelve a explorar los proyectos de la familia.", "Error 404. Check the address or explore our family’s projects.")}</p>
    <div class="row">
      <a class="btn solid" href="./">{t("Volver al inicio", "Go to home page")}</a>
      <a class="text-link" href="proyectos/">{t("Ver proyectos", "View projects")}</a>
    </div>
  </div>
  <a class="threshold" href="{CAMP}">
    <div class="portal">
      <div class="ph">{pic("r8-002", ("El jardín y la piscina de la Villa 8", "Villa 8 garden and pool"), "(max-width:760px) 62vw, min(34vw, 450px)", eager=True, wait_for_base=True)}</div>
      <img src="img/umbral.svg" loading="lazy" alt="" width="720" height="600">
    </div>
    <span class="text-link">Campanario Golf Villas</span>
  </a>
</section>
'''
page("404.html", ("Página no encontrada · Grupo SOMAR",
     "Page not found · Grupo SOMAR"), "Página no encontrada.", body)

# sitemap
with open("sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in pages) + "</urlset>\n")
print("\n".join(pages))
