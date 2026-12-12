#!/usr/bin/env python3
"""Genera la web estática de Grupo SOMAR. Uso: python3 _build/build.py (desde la raíz del repo).
Edita aquí textos y datos; no edites a mano los index.html generados."""
import os, html, json, hashlib
from functools import lru_cache
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = "https://www.gruposomarproperties.com"
VER = hashlib.md5(open("assets/site.css","rb").read()+open("assets/site.js","rb").read()).hexdigest()[:8]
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
def ensure_webp(stem, portrait=False):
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
                image.save(out, quality=86, method=6)
        out = f"img/{stem}-portrait.webp"
        if portrait and not os.path.exists(out):
            width = min(w, round(h * 0.8))
            left = (w - width) // 2
            original.crop((left, 0, left + width, h)).save(out, quality=86, method=6)
    return w, h

@lru_cache(maxsize=None)
def portrait_srcset(stem):
    full = f"img/{stem}-portrait.webp"
    with Image.open(full) as portrait:
        w, h = portrait.size
    if w <= 800:
        return f'srcset="{{P}}{full}"'

    small = f"img/{stem}-portrait-736.webp"
    if not os.path.exists(small):
        with Image.open(f"img/{stem}.jpg") as original:
            left = (original.width - w) // 2
            cropped = original.crop((left, 0, left + w, h))
            cropped.resize((736, round(h * 736 / w)), Image.Resampling.LANCZOS).save(small, quality=86, method=6)
    return f'srcset="{{P}}{small} 736w, {{P}}{full} {w}w" sizes="100vw"'

def pic(stem, alt, sizes="100vw", eager=False, cls="", hero=False):
    w, h = ensure_webp(stem, portrait=hero)
    attrs = localized_attr("alt", alt)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    if hero and not eager:
        load = 'fetchpriority="low" decoding="async"'
    full = min(w, 1600)
    srcset = f"{{P}}img/{stem}.webp {full}w"
    if w > 800:
        srcset = f"{{P}}img/{stem}-800.webp 800w, {srcset}"
    portrait_source = (f'<source type="image/webp" media="(max-aspect-ratio: 2/3)" {portrait_srcset(stem)}>'
                       if hero else "")
    return (f'<picture>{portrait_source}<source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
            f'<img src="{{P}}img/{stem}.jpg" {attrs} width="{w}" height="{h}" {load}{" class=%s" % cls if cls else ""}></picture>')

def gal_btn(stem, alt, gal, cls=""):
    if gal == "camp":
        sizes = "min(80vw, 620px)"
    elif stem.startswith("plan"):
        sizes = "(max-width:640px) 90vw, 33vw"
    elif "w4" in cls:
        sizes = "90vw"
    elif "w2" in cls:
        sizes = "(max-width:700px) 90vw, 45vw"
    else:
        sizes = "(max-width:700px) 45vw, 23vw"
    return (f'<button type="button" class="{cls}" data-gal="{gal}" data-full="{{P}}img/{stem}.webp" '
            f'{localized_attr("aria-label", alt)}>{pic(stem, "", sizes)}</button>')

ARROW = '<svg class="ar" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5"/></svg>'
LOGO = '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M3 17 16 7l13 10"/><path d="M8 25V14M24 25V14M3 25h26"/></svg>'
WA_ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2l-.4-.3Z"/></svg>'
HOUSE = '<svg viewBox="0 0 120 90" fill="none" stroke="#46e0d4" stroke-width="1.2" aria-hidden="true"><path d="M8 84h104M20 84V44l40-32 40 32v40"/><path d="M48 84V60h24v24"/><path d="M20 44h80" stroke-dasharray="3 5" opacity=".6"/><circle cx="60" cy="38" r="5"/></svg>'

NAV = [("proyectos/", t("Proyectos", "Projects")), ("trayectoria/", t("Trayectoria", "Track record")),
       ("inversores/", t("Inversores", "Investors")), ("nosotros/", t("Nosotros", "About"))]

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
def structured_data(route, title, desc, image):
    url = f"{SITE}/{route}"
    company = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Grupo SOMAR Properties",
               "url": f"{SITE}/", "telephone": f"+{WA}", "email": MAIL, "areaServed": "Costa del Sol"}
    types = {"nosotros/": "AboutPage", "trayectoria/": "AboutPage", "contacto/": "ContactPage", "proyectos/": "CollectionPage", CAMP: "CollectionPage"}
    document = {"@type": types.get(route, "WebPage"), "@id": f"{url}#webpage", "url": url, "name": title,
                "description": desc, "primaryImageOfPage": {"@type": "ImageObject", "url": image}, "inLanguage": ["es", "en"],
                "publisher": {"@id": company["@id"]}}
    graph = [company, document]
    if route:
        names = {"": "Inicio", "proyectos": "Proyectos", "campanario-golf-villas": "Campanario Golf Villas",
                 "edificio-museo": "Edificio Museo", "nosotros": "Nosotros", "contacto": "Contacto", "datos": "SOMAR en datos", "trayectoria": "Trayectoria", "inversores": "Inversores"}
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
            "numberOfBedrooms": 4,
            "floorSize": {"@type": "QuantitativeValue", "value": float(VILLAS[n]["built"].replace(",", ".")), "unitCode": "MTK"},
            "address": {"@type": "PostalAddress", "addressLocality": "Estepona", "addressRegion": "Málaga", "addressCountry": "ES"},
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

def page(path, title, desc, body, og="r5-014"):
    depth = path.count("/")
    P = "../" * depth
    route = path.removesuffix("index.html")
    url = f"{SITE}/{route}"
    current = next((h for h, _ in reversed(NAV) if path.startswith(h)), None)
    navl = "".join(f'<a href="{P}{h}"{" aria-current=page" if h == current else ""}>{l}</a>' for h, l in NAV)
    contact = t("Contacto", "Contact")
    contact_current = ' aria-current="page"' if path == "contacto/index.html" else ""
    missing_page_base = (
        '<base href="/"><script>if(location.hostname==="nanute-r.github.io")'
        'document.querySelector("base").href="/somar-web/"</script>'
        if path == "404.html" else ""
    )
    if path == "404.html":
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
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
{search_meta}
<link rel="icon" href="{P}favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0b1012">
<link rel="preload" href="{P}fonts/Geist-Variable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{P}assets/site.css?v={VER}">
<script>var l=(navigator.language||'es').startsWith('es')?'es':'en';try{{var saved=localStorage.getItem('somar-lang');if(saved==='es'||saved==='en')l=saved}}catch(e){{}}document.documentElement.dataset.lang=l;document.documentElement.lang=l</script>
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
</main>
<footer class="foot">
  <div class="wrap">
    <div><a class="logo" href="{P or './'}">{LOGO}SOMAR</a><p>{t("Promotora e inversora familiar en la Costa del Sol.", "Family developer and investor on the Costa del Sol.")}</p></div>
    <div><h2>{t("Proyectos", "Projects")}</h2><a href="{P}proyectos/campanario-golf-villas/">Campanario Golf Villas</a><a href="{P}proyectos/edificio-museo/">{t("Edificio Museo", "Museo building")}</a><a href="{P}proyectos/">{t("Todos", "All")}</a></div>
    <div><h2>{t("Empresa", "Company")}</h2><a href="{P}nosotros/">{t("Nosotros", "About")}</a><a href="{P}trayectoria/">{t("Trayectoria", "Track record")}</a><a href="{P}inversores/">{t("Inversores", "Investors")}</a><a href="{P}datos/">{t("SOMAR en datos", "Key facts")}</a><a href="{P}contacto/">{t("Contacto", "Contact")}</a></div>
    <div><h2>{t("Contacto", "Contact")}</h2><a href="https://wa.me/{WA}">WhatsApp {PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a><span>Estepona · Málaga</span></div>
    <div class="base"><span>© <span id="yr">2026</span> Grupo SOMAR Properties</span><span>36.47° N · 5.03° W</span></div>
  </div>
</footer>
<a class="wa" href="https://wa.me/{WA}" aria-label="WhatsApp {PHONE}">{WA_ICON}</a>
<dialog class="lb" id="lb" {localized_attr("aria-label", ("Galería", "Gallery"))}>
  <div class="top"><span id="lb-n" aria-live="polite" aria-atomic="true"></span><button type="button" id="lb-x" {localized_attr("aria-label", ("Cerrar", "Close"))} autofocus>×</button></div>
  <div class="stage"><button type="button" id="lb-p" {localized_attr("aria-label", ("Anterior", "Previous"))}>‹</button><div id="lb-photo"></div><button type="button" id="lb-nx" {localized_attr("aria-label", ("Siguiente", "Next"))}>›</button></div>
</dialog>
<script src="{P}assets/site.js?v={VER}" defer></script>
</body>
</html>
'''
    doc = doc.replace("{P}", P)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as f: f.write(doc)
    return url

# ---------- datos ----------
VILLAS = {
 4: dict(hero="r4-000", plot="680,93", built="347,64", ter="121,35", cov="47,40", park="94,30", tot="529,56", bath=t("4", "4"), bathn="4", pool="18,73", base="157,82",
   short=t("La más amplia de parcela, con 4 baños completos.", "The largest plot, with 4 full bathrooms."),
   d=t("Villa 4 combina líneas contemporáneas y materiales nobles con un carácter cálido que invita a vivirla todo el año. El recibidor da paso a un salón-comedor luminoso con cocina abierta y lavadero, conectado con el porche y la piscina privada. En planta baja hay además un dormitorio de invitados o despacho y un baño. Arriba, la suite principal tiene vestidor, baño en suite y acceso a una gran terraza con vistas; completan la planta dos dormitorios más y un baño. El sótano, de 157,82 m², tiene luz natural, baño completo y sala técnica: ideal para gimnasio, cine o zona de ocio.",
       "Villa 4 blends contemporary lines and fine materials with a warm character you can enjoy all year. The entrance hall opens onto a bright living and dining area with an open kitchen and laundry, connected to the porch and private pool. The ground floor also has a guest bedroom or office and a bathroom. Upstairs, the master suite has a dressing room, en-suite bathroom and a large terrace with views, plus two more bedrooms and a bathroom. The 157.82 m² basement has natural light, a full bathroom and a technical room: ideal for a gym, cinema or games room.")),
 5: dict(hero="r5-000", plot="567,32", built="372,15", ter="106,20", cov="44,97", park="43,16", tot="525,97", bath=t("3 + aseo", "3 + WC"), bathn="3½", pool="18,75", base="174,96",
   short=t("La mayor superficie construida y garaje para dos coches.", "The largest built area and a two-car garage."),
   d=t("Villa 5 une arquitectura moderna y diseño atemporal, con materiales de primera y atención a cada detalle. El recibidor lleva a un gran salón-comedor diáfano, bañado de luz por amplios ventanales y abierto al porche y la piscina. La planta baja suma un dormitorio de invitados o despacho, un baño y una cocina equipada abierta con lavadero. En la planta alta, la suite principal con vestidor, baño y una generosa terraza, más dos dormitorios y un baño compartido. El sótano, de 174,96 m², incluye garaje para dos coches, sala polivalente con luz natural, aseo, trastero y sala técnica: gimnasio, cine o zona de bienestar.",
       "Villa 5 brings together modern architecture and timeless design, with top-tier materials and care in every detail. The entrance leads to a large open living and dining room, flooded with light through wide windows and opening onto the porch and pool. The ground floor adds a guest bedroom or office, a bathroom and an open fitted kitchen with laundry. Upstairs, the master suite has a dressing room, bathroom and a generous terrace, plus two bedrooms and a shared bathroom. The 174.96 m² basement includes a two-car garage, a multi-purpose room with natural light, a guest WC, storage and a technical room: gym, cinema or wellness area.")),
 8: dict(hero="r8-000", plot="419,37", built="254,40", ter="79,65", cov="24,06", park="39,62", tot="362,70", bath=t("3 + aseo", "3 + WC"), bathn="3½", pool="13,62", base="92,05",
   short=t("Compacta, luminosa y con ventanales de suelo a techo.", "Compact, bright, with floor-to-ceiling glazing."),
   d=t("Villa 8 es una expresión refinada de la arquitectura contemporánea, cálida y elegante. La planta baja recibe con un recibidor que da a un salón-comedor diáfano, conectado con el porche y la piscina privada, ideal para el clima mediterráneo. Incluye cocina equipada con lavadero, dormitorio de invitados o despacho y aseo. Arriba, la suite principal con vestidor, baño en suite y terraza privada, y dos dormitorios más con baño compartido. El sótano, de 92,05 m², tiene sala polivalente con luz natural, baño completo, trastero y sala técnica: bienestar, cine, estudio o suite de invitados.",
       "Villa 8 is a refined expression of contemporary architecture, warm and elegant. The ground floor opens with an entrance hall onto an open living and dining area, connected to the porch and private pool, perfect for the Mediterranean climate. It includes a fitted kitchen with laundry, a guest bedroom or office and a WC. Upstairs, the master suite has a dressing room, en-suite bathroom and private terrace, with two more bedrooms and a shared bathroom. The 92.05 m² basement offers a multi-purpose room with natural light, a full bathroom, storage and a technical room: wellness, cinema, studio or guest suite.")),
}
ROOMS = ["000", "002", "004", "006", "008", "010", "012", "014"]
ROOM_ALT = [("Fachada con piscina", "Facade with pool"), ("Jardín y piscina", "Garden and pool"), ("Acceso y aparcamiento", "Entrance and parking"),
            ("Salón-comedor y cocina", "Living, dining and kitchen"), ("Dormitorio principal", "Master bedroom"), ("Baño en piedra natural", "Natural stone bathroom"),
            ("Sótano: ocio y gimnasio", "Basement: lounge and gym"), ("Villa al atardecer", "Villa at dusk")]
PLANS = [("14", ("Planta baja", "Ground floor")), ("15", ("Planta primera", "First floor")), ("16", ("Sótano", "Basement"))]
PINS = [(1, 29.5, 7.9), (2, 22.1, 26.4), (3, 18.3, 35), (4, 16.7, 45.5), (5, 12.8, 55.7), (6, 31.7, 67), (7, 41.4, 70.9), (8, 61.9, 74.5)]
LBL = dict(plot=t("Parcela", "Plot"), built=t("Construido", "Built"), ter=t("Terrazas", "Terraces"), cov=t("Terraza cubierta", "Covered terrace"),
           park=t("Aparcamiento", "Parking"), tot=t("Total construido", "Total built"), base=t("Sótano", "Basement"), pool=t("Piscina", "Pool"))
CAMP = "proyectos/campanario-golf-villas/"

def stats(items):
    return '<div class="stats">' + "".join(f"<div><b>{b}</b><span>{s}</span></div>" for b, s in items) + "</div>"

def card(href, img, tag, title, text, cat="", off=False, wide=False, ghost=False, sizes="(max-width:760px) 100vw, 50vw"):
    ph = f'<div class="ph">{HOUSE}</div>' if ghost else f'<div class="ph">{pic(img, "", sizes)}</div>'
    heading = "h2" if cat else "h3"
    return (f'<a class="card rv{" wide" if wide else ""}{" ghost" if ghost else ""}" href="{href}"{f" data-cat={cat}" if cat else ""}>'
            f'<span class="tag{" off" if off else ""}"><i></i>{tag}</span>{ph}'
            f'<div class="bd"><{heading}>{title}</{heading}><p>{text}</p><span class="go">{ARROW}</span></div></a>')

def cta(P, img="r8-014", title=None, text=None, interes=""):
    title = title or t("Ven a ver las villas", "Come and see the villas")
    text = text or t("Te enseñamos las casas, te enviamos el dossier completo y te damos precio sin compromiso.",
                     "We will show you the homes, send the full dossier and give you a price with no obligation.")
    q = f"?interes={interes}" if interes else ""
    return (f'<section class="band"><div class="wrap"><div class="cta rv"><div class="bgimg">{pic(img, "", "100vw")}</div>'
            f'<span class="label" style="color:#cfe">{t("Contacto directo con la familia", "Direct contact with the family")}</span>'
            f'<h2 style="margin-top:16px">{title}</h2><p class="lead" style="color:rgba(255,255,255,.8);margin-top:16px">{text}</p>'
            f'<div class="row on-img"><a class="btn acc" href="https://wa.me/{WA}">WhatsApp {ARROW}</a>'
            f'<a class="btn" href="{P}contacto/{q}">{t("Escríbenos", "Write to us")}</a></div></div></div></section>')

exec(open(os.path.join(ROOT, "_build", "mapa.py")).read())

# ---------- páginas ----------
pages = []

# INICIO
P = ""
body = f'''
<section class="hero">
  <div class="bg slides" aria-hidden="true">{pic("r5-014", "", eager=True, cls="on", hero=True)}<template>{pic("r4-000", "", hero=True)}{pic("r8-002", "", hero=True)}</template></div>
  <button class="slide-toggle" type="button" {localized_attr("aria-label", ("Pausar fotos", "Pause photos"))} hidden><span aria-hidden="true">Ⅱ</span></button>
  <div class="hud"><span><span class="dot"></span>{t("Costa del Sol · España", "Costa del Sol · Spain")}</span><span>36.47° N · 5.03° W</span></div>
  <div class="in">
    <span class="label" style="color:rgba(255,255,255,.8)">Grupo SOMAR Properties</span>
    <h1 style="margin-top:18px">{t("Arquitectura mediterránea, pensada en familia", "Mediterranean architecture, built as a family")}</h1>
    <p class="lead">{t("Promovemos, invertimos y gestionamos vivienda en la Costa del Sol, con la vista puesta en el largo plazo.", "We develop, invest in and manage homes on the Costa del Sol, with a long-term view.")}</p>
    <div class="row on-img"><a class="btn solid" href="{CAMP}">{t("Villas disponibles", "Available villas")} {ARROW}</a><a class="btn" href="proyectos/">{t("Ver proyectos", "See projects")}</a></div>
    {stats([("3 / 8", t("Villas disponibles", "Villas available")), ("14", t("Apartamentos en Málaga", "Apartments in Málaga")), ("2", t("Ubicaciones", "Locations")), ("1", t("Familia", "Family"))])}
  </div>
</section>
<section class="band"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Cartera", "Portfolio")}</span><h2>{t("Lo que construimos y lo que cuidamos", "What we build and what we look after")}</h2></div>
  <p class="lead">{t("Una promoción en venta frente al golf y un edificio en propiedad en el corazón de Málaga. Y lo siguiente, ya en estudio.", "A development for sale on the golf course and a building we own in the heart of Málaga. And the next one, already in study.")}</p></div>
  <div class="cards">
    {card(CAMP, "r8-002", t("En venta · 3 de 8", "For sale · 3 of 8"), "Campanario Golf Villas", t("8 villas de 4 dormitorios con piscina privada, frente al golf de El Campanario, Estepona.", "8 four-bedroom villas with private pools, facing El Campanario golf course, Estepona."))}
    {card("proyectos/edificio-museo/", "museo-fachada", t("En gestión", "Under management"), t("Edificio Museo", "Museo building"), t("14 apartamentos boutique en el centro histórico de Málaga, explotados por Soho Boutique Hotels.", "14 boutique apartments in Málaga's old town, operated by Soho Boutique Hotels."))}
  </div>
  <div class="row rv" style="margin-top:28px"><a class="btn" href="proyectos/">{t("Todos los proyectos", "All projects")} {ARROW}</a></div>
</div></section>
<section class="band dark grid-lines"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Territorio", "Territory")}</span><h2>{t("Sesenta años sobre el mismo mapa", "Sixty years on the same map")}</h2></div>
  <p class="lead">{t("Lo que construimos hoy y lo que la familia ha levantado desde 1965, de Sotogrande a Málaga. Pasa el ratón por los puntos.", "What we build today and what the family has built since 1965, from Sotogrande to Málaga. Hover over the points.")}</p></div>
  {costa_map(P)}
  <div class="kpis on-dark">
    <div class="rv"><b data-count="1965" data-dec="0" data-pre="" data-suf="" data-nosep="1">1965</b><span>{t("Primer estudio de arquitectura", "First architecture studio")}</span></div>
    <div class="rv"><b data-count="10000" data-pre="+">+10.000</b><span>{t("Viviendas construidas o proyectadas*", "Homes built or planned*")}</span></div>
    <div class="rv"><b data-count="650" data-suf=" ha">650 ha</b><span>{t("Doña Julia Golf Resort", "Doña Julia Golf Resort")}</span></div>
    <div class="rv"><b>Hyatt · Pelli · Moneo</b><span>{t("Algunos de nuestros socios", "Some of our partners")}</span></div>
  </div>
  <div class="row rv" style="margin-top:30px"><a class="btn solid" href="trayectoria/">{t("Ver trayectoria", "See track record")} {ARROW}</a><span class="note" style="margin:0">{t("* Grupo Evemarina, 2006.", "* Grupo Evemarina, 2006.")}</span></div>
</div></section>
<section class="band"><div class="wrap"><a class="invest rv" href="inversores/">
  <div class="ph">{pic("r8-014", "", "(max-width:860px) 100vw, 50vw")}</div>
  <div class="bd"><span class="label">{t("Para inversores", "For investors")}</span><h2>{t("Invierte junto a la familia", "Invest alongside the family")}</h2>
  <p class="lead">{t("Coinversión en vivienda prime, rehabilitación y activos en renta en la Costa del Sol, con capital familiar en cada operación.", "Co-investment in prime homes, refurbishment and income assets on the Costa del Sol, with family capital in every deal.")}</p>
  <span class="btn solid">{t("Ver propuesta para inversores", "See the investor proposal")} {ARROW}</span></div></a></div></section>
<section class="band dark grid-lines"><div class="wrap split">
  <div class="rv"><span class="label">{t("Quiénes somos", "Who we are")}</span><h2 style="margin-top:16px">{t("Una familia que construye para quedarse", "A family that builds to stay")}</h2></div>
  <div class="rv"><p class="lead">{t("Grupo SOMAR es la empresa de nuestra familia. Promovemos viviendas que crean valor duradero e invertimos en activos que gestionamos con socios profesionales, buscando preservar el capital y obtener rentabilidades sensatas a lo largo de todo el ciclo inmobiliario.", "Grupo SOMAR is our family's company. We develop homes that create lasting value and invest in assets we manage with professional partners, aiming to preserve capital and earn sound returns across the whole property cycle.")}</p>
  <div class="data" style="margin-top:28px"><div><b>{t("Promover", "Develop")}</b><span>{t("Vivienda nueva", "New homes")}</span></div><div><b>{t("Invertir", "Invest")}</b><span>{t("Patrimonio propio", "Own capital")}</span></div><div><b>{t("Gestionar", "Manage")}</b><span>{t("Con socios", "With partners")}</span></div></div>
  <div class="row" style="margin-top:28px"><a class="btn solid" href="nosotros/">{t("Conócenos", "About us")} {ARROW}</a></div></div>
</div></section>
{cta(P)}
'''
pages.append(page("index.html", "Grupo SOMAR Properties · Promotora familiar en la Costa del Sol",
     "Promotora e inversora familiar en la Costa del Sol. Últimas 3 villas de 4 dormitorios con piscina privada en El Campanario Golf, Estepona.", body))

# PROYECTOS
body = f'''
<section class="band" style="padding-top:150px"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Cartera", "Portfolio")}</span><h1 style="font-size:clamp(44px,6.4vw,96px);margin-top:16px">{t("Proyectos", "Projects")}</h1></div>
  <p class="lead">{t("Promociones en venta, activos que gestionamos, lo que viene y la trayectoria de la familia.", "Developments for sale, assets we manage, what comes next and the family's track record.")}</p></div>
  <div class="chips rv" id="chips" style="margin-bottom:28px">
    <button type="button" data-c="all" aria-pressed="true">{t("Todos", "All")}<em>4</em></button>
    <button type="button" data-c="venta" aria-pressed="false">{t("En venta", "For sale")}<em>1</em></button>
    <button type="button" data-c="gestion" aria-pressed="false">{t("En gestión", "Managed")}<em>1</em></button>
    <button type="button" data-c="futuro" aria-pressed="false">{t("Futuros", "Upcoming")}<em>1</em></button>
    <button type="button" data-c="anterior" aria-pressed="false">{t("Trayectoria", "Track record")}<em>1</em></button>
  </div>
  <div class="cards">
    {card("campanario-golf-villas/", "r8-002", t("En venta · 3 de 8", "For sale · 3 of 8"), "Campanario Golf Villas", t("El Campanario Golf, Estepona · 8 villas de 4 dormitorios.", "El Campanario Golf, Estepona · 8 four-bedroom villas."), cat="venta", wide=True, sizes="100vw")}
    {card("edificio-museo/", "museo-fachada", t("En gestión", "Under management"), t("Edificio Museo", "Museo building"), t("Centro histórico, Málaga · 14 apartamentos.", "Málaga old town · 14 apartments."), cat="gestion")}
    {card("../nosotros/#oportunidades", "", t("Próximamente", "Coming soon"), t("Próximo proyecto", "Next project"), t("Estudiamos suelo y edificios para rehabilitar en la Costa del Sol.", "We are studying land and buildings to refurbish on the Costa del Sol."), cat="futuro", off=True, ghost=True)}
    {card("../trayectoria/", "h-donajulia", t("Trayectoria · desde 1965", "Track record · since 1965"), t("Seis décadas de proyectos", "Six decades of projects"), t("Doña Julia Golf Resort, Park Hyatt Casares y obra con César Pelli y Rafael Moneo.", "Doña Julia Golf Resort, Park Hyatt Casares and work with César Pelli and Rafael Moneo."), cat="anterior", off=True)}
  </div>
</div></section>
{cta("../")}
'''
pages.append(page("proyectos/index.html", "Proyectos · Grupo SOMAR Properties", "Proyectos de Grupo SOMAR: villas en venta en El Campanario Golf, edificio de apartamentos en Málaga y próximos proyectos.", body))

# CAMPANARIO GOLF VILLAS
P = "../../"
def villa_card(n, v, base):
    return card(f"{base}villa-{n}/", v["hero"], t("Disponible", "Available"), f"Villa {n}",
                f'{v["short"]}<span class="mini"><span>{v["plot"]} m² {t("parcela","plot")}</span><span>{v["tot"]} m² {t("total","total")}</span><span>4 {t("dorm.","bed")}</span></span>',
                sizes="(max-width:960px) 100vw, 33vw").replace('class="card rv"', 'class="card villa rv"')
def pin(n, x, y):
    coords = f'style="left:{x}%;top:{y}%"'
    if n in VILLAS:
        label = localized_attr("aria-label", (f"Villa {n}, disponible", f"Villa {n}, available"))
        return f'<a class="pin av" href="villa-{n}/" {coords} {label}>{n}<span class="tip" aria-hidden="true">Villa {n} · {t("Disponible","Available")}</span></a>'
    label = localized_attr("aria-label", (f"Villa {n}, vendida", f"Villa {n}, sold"))
    return f'<span class="pin" {coords} role="img" tabindex="0" {label}>{n}<span class="tip" aria-hidden="true">Villa {n} · {t("Vendida","Sold")}</span></span>'

pins = "".join(pin(*p) for p in PINS)
rows = "".join(f'<tr><th scope="row">{LBL[k]}</th>' + "".join(f"<td>{VILLAS[n][k]} m²</td>" for n in VILLAS) + "</tr>" for k in ("plot", "built", "tot", "ter", "base", "pool"))
rows += f'<tr><th scope="row">{t("Dormitorios / baños","Bedrooms / baths")}</th>' + "".join(f'<td>4 / {VILLAS[n]["bathn"]}</td>' for n in VILLAS) + "</tr>"
inside = [("r4-006", ROOM_ALT[3]), ("r5-008", ROOM_ALT[4]), ("r8-006", ROOM_ALT[3]), ("r5-012", ROOM_ALT[6]), ("r4-010", ROOM_ALT[5]), ("r8-008", ROOM_ALT[4]), ("c4-000", ("Bodega acristalada", "Glass wine cellar"))]
rail = "".join(f'<figure><div class="ph">{gal_btn(s, a, "camp")}</div><figcaption>{t(*a)}</figcaption></figure>' for s, a in inside)
SPECS = [
 ('<path d="M4 20h16M6 20V10l6-5 6 5v10"/><path d="M9 14h6"/>', t("Arquitectura contemporánea", "Contemporary architecture"), t("Piedra natural, grandes ventanales y volúmenes limpios que se abren al jardín.", "Natural stone, large windows and clean volumes opening to the garden.")),
 ('<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>', t("Placas solares", "Solar panels"), t("Integradas en la arquitectura para reducir el consumo.", "Integrated into the architecture to cut consumption.")),
 ('<path d="M4 12h16M4 7h10M4 17h13"/><circle cx="18" cy="7" r="2"/>', t("Aerotermia", "Aerothermal climate"), t("Climatización eficiente todo el año.", "Efficient heating and cooling all year.")),
 ('<rect x="6" y="3" width="12" height="18" rx="3"/><path d="M10 17h4"/>', t("Casa inteligente", "Smart home"), t("Control de clima, luz y seguridad desde el móvil.", "Control climate, lighting and security from your phone.")),
 ('<path d="M3 21h18M5 21V8h14v13"/><path d="M5 12h14M5 16h14"/>', t("Acabados de primera", "Premium finishes"), t("Porcelánico de gran formato 90×90, tarima en planta alta y baños en piedra.", "Large-format 90×90 porcelain, wood-look floors upstairs and stone bathrooms.")),
 ('<path d="M12 3c4 4 6 7 6 10a6 6 0 0 1-12 0c0-3 2-6 6-10Z"/>', t("Piscina privada", "Private pool"), t("Cada villa con su piscina y jardín frente al golf.", "Each villa with its own pool and garden facing the golf course.")),
]
specs = "".join(f'<div class="rv"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true">{i}</svg><h3>{h}</h3><p>{p}</p></div>' for i, h, p in SPECS)
body = f'''
<section class="hero">
  <div class="bg">{pic("r5-014", ("Villa de Campanario Golf al atardecer", "Campanario Golf villa at dusk"), eager=True, hero=True)}</div>
  <div class="hud"><span><span class="dot"></span>{t("En venta · fase final de obra", "For sale · final stage of construction")}</span><span>El Campanario · Estepona</span></div>
  <div class="in">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><a href="../">{t("Proyectos","Projects")}</a><span>/</span><span>Campanario Golf Villas</span></nav>
    <h1>Campanario Golf Villas</h1>
    <p class="lead">{t("Ocho villas contemporáneas de cuatro dormitorios que se abren a las calles del campo de golf El Campanario, en la Nueva Milla de Oro. Quedan las tres últimas.", "Eight contemporary four-bedroom villas opening onto the fairways of El Campanario golf course, on the New Golden Mile. The last three remain.")}</p>
    <div class="row on-img"><a class="btn solid" href="#villas">{t("Ver las 3 villas", "See the 3 villas")} {ARROW}</a><a class="btn" href="{P}contacto/?interes=Campanario">{t("Pedir precio", "Ask for price")}</a></div>
    {stats([("3 / 8", t("Disponibles", "Available")), ("4", t("Dormitorios", "Bedrooms")), ("363–530 m²", t("Construidos", "Built")), ("50′", t("Al aeropuerto", "To the airport"))])}
  </div>
</section>
<section class="band"><div class="wrap split">
  <div class="rv"><span class="label">{t("Concepto", "Concept")}</span><h2 style="margin-top:16px">{t("Naturaleza y arquitectura, en equilibrio", "Nature and architecture, in balance")}</h2>
  <p class="lead" style="margin-top:22px">{t("Exteriores rotundos e interiores cuidados al detalle. Cada villa tiene una distribución propia: salones diáfanos, cocinas de diseño equipadas, dormitorios en suite y mucho almacenaje. Las más grandes suman estancias que funcionan como despacho o dormitorio extra.", "Striking exteriors and carefully crafted interiors. Each villa has its own layout: open-plan living, fitted designer kitchens, en-suite bedrooms and plenty of storage. The larger ones add rooms that work as an office or extra bedroom.")}</p>
  <div class="data" style="margin-top:28px"><div><b>9′</b><span>San Pedro</span></div><div><b>15′</b><span>Puerto Banús</span></div><div><b>17′</b><span>Estepona</span></div><div><b>50′</b><span>{t("Aeropuerto","Airport")}</span></div></div></div>
  <div class="ph rv" style="aspect-ratio:4/5">{pic("r4-002", ("Villa con piscina y palmeras", "Villa with a pool and palm trees"), "(max-width:860px) 100vw, 50vw")}</div>
</div></section>
<section class="band dark grid-lines compact" id="masterplan"><div class="wrap split">
  <div class="plan rv">{pic("masterplan", ("Plano de situación de las 8 villas junto al campo de golf", "Site plan of the eight villas beside the golf course"), "(max-width:860px) 90vw, 50vw")}{pins}</div>
  <div class="rv"><span class="label">Masterplan</span><h2 style="margin-top:16px">{t("Ocho parcelas frente al golf", "Eight plots facing the golf course")}</h2>
  <p class="lead" style="margin-top:18px">{t("Las villas 4, 5 y 8 siguen disponibles. Pulsa una para ver fotos, planos y superficies.", "Villas 4, 5 and 8 are still available. Tap one to see photos, plans and areas.")}</p>
  <div class="scroll" role="region" tabindex="0" {localized_attr("aria-label", ("Comparativa de villas", "Villa comparison"))} style="margin-top:24px"><table class="tbl"><thead><tr><td></td>{"".join(f'<th scope="col"><a href="villa-{n}/">Villa {n}</a></th>' for n in VILLAS)}</tr></thead><tbody>{rows}</tbody></table></div></div>
</div></section>
<section class="band" id="villas"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Disponibles", "Available")}</span><h2>{t("Las tres últimas villas", "The last three villas")}</h2></div><p class="lead">{t("Precio a consultar. Te enviamos el dossier completo con planos y calidades.", "Price on request. We will send the full dossier with plans and specifications.")}</p></div>
  <div class="villas">{"".join(villa_card(n, v, "") for n, v in VILLAS.items())}</div>
</div></section>
<section class="band dark" data-rail><div class="wrap">
  <div class="head rv" style="align-items:end"><div><span class="label">{t("Interiores", "Interiors")}</span><h2>{t("Por dentro", "Inside")}</h2></div><div class="arrows" style="justify-self:end"><button type="button" data-dir="-1" {localized_attr("aria-label", ("Anterior", "Previous"))}>‹</button><button type="button" data-dir="1" {localized_attr("aria-label", ("Siguiente", "Next"))}>›</button></div></div>
  <div class="rail rv">{rail}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Calidades", "Specifications")}</span><h2>{t("Hecha para durar y gastar poco", "Built to last, and to use little")}</h2></div><p class="lead">{t("Además, puedes añadir bodega a medida, gimnasio equipado, sauna, interiorismo llave en mano, seguridad y gestión de alquiler vacacional.", "You can also add a custom wine cellar, equipped gym, sauna, turnkey interior design, security and holiday-rental management.")}</p></div>
  <div class="specs">{specs}</div>
</div></section>
{cta(P, interes="Campanario")}
'''
pages.append(page(CAMP + "index.html", "Campanario Golf Villas · Villas en venta en Estepona · Grupo SOMAR",
     "Últimas 3 villas de 4 dormitorios con piscina privada frente al golf de El Campanario, Estepona. Fotos, planos, superficies y precio a consultar.", body, og="r8-002"))

# VILLA (una página por villa)
ids = list(VILLAS)
for n, v in VILLAS.items():
    P = "../../../"
    gal = "".join(gal_btn(f"r{n}-{r}", tuple(f"Villa {n} · {label}" for label in ROOM_ALT[i]), f"v{n}", cls)
                  for i, (r, cls) in enumerate(zip(ROOMS, ["w2 h2", "", "", "w2", "", "", "w2", "w4 h2"])))
    plans = "".join(f'<figure style="margin:0"><div class="ph" style="aspect-ratio:16/8.6;background:#233540">{gal_btn(f"plan{n}-{k}", (f"Villa {n} · plano de {labels[0].lower()}", f"Villa {n} · {labels[1]} plan"), f"p{n}")}</div><figcaption class="mono mute" style="font-size:12px;margin-top:10px;text-transform:uppercase">{t(*labels)}</figcaption></figure>' for k, labels in PLANS)
    data = "".join(f'<div><b>{v[k]} m²</b><span>{LBL[k]}</span></div>' for k in ("plot", "built", "ter", "cov", "park", "base", "pool", "tot"))
    i = ids.index(n); prv, nxt = ids[i - 1], ids[(i + 1) % len(ids)]
    body = f'''
<section class="hero short">
  <div class="bg">{pic(v["hero"], f"Villa {n}, Campanario Golf Villas", eager=True, hero=True)}</div>
  <div class="hud"><span><span class="dot"></span>{t("Disponible","Available")}</span><span>{t("Parcela","Plot")} {n} / 8</span></div>
  <div class="in">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><a href="../../">{t("Proyectos","Projects")}</a><span>/</span><a href="../">Campanario Golf Villas</a><span>/</span><span>Villa {n}</span></nav>
    <h1>Villa {n}</h1>
    <p class="lead">{v["short"]}</p>
    <div class="row on-img"><a class="btn acc" href="https://wa.me/{WA}?text=Hola%2C%20me%20interesa%20la%20Villa%20{n}" data-href-en="https://wa.me/{WA}?text=Hello%2C%20I%20am%20interested%20in%20Villa%20{n}">{t("Pedir precio por WhatsApp","Ask for price on WhatsApp")} {ARROW}</a><a class="btn" href="#planos">{t("Ver planos","See floor plans")}</a></div>
    {stats([(f'{v["plot"]} m²', t("Parcela","Plot")), (f'{v["tot"]} m²', t("Total construido","Total built")), ("4", t("Dormitorios","Bedrooms")), (v["bath"], t("Baños","Bathrooms"))])}
  </div>
</section>
<section class="band"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="label">{t("La casa","The home")}</span><h2 style="margin-top:16px">{t("Tu refugio bajo el sol mediterráneo","Your retreat under the Mediterranean sun")}</h2></div>
  <div class="rv"><p class="lead">{v["d"]}</p><p class="mono" style="font-size:13px;margin-top:20px">{t("PRECIO A CONSULTAR","PRICE ON REQUEST")}</p></div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap"><div class="mosaic rv">{gal}</div></div></section>
<section class="band dark grid-lines" id="planos"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Planos y superficies","Plans and areas")}</span><h2>{t("Cada metro, a la vista","Every metre, in sight")}</h2></div><div class="data">{data}</div></div>
  <div class="cards rv" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">{plans}</div>
</div></section>
<section class="band"><div class="wrap"><div class="pager rv">
  <a href="../villa-{prv}/"><span class="label">{t("Anterior","Previous")}</span><h3 style="margin-top:10px">Villa {prv}</h3></a>
  <a href="../villa-{nxt}/"><span class="label" style="justify-content:flex-end">{t("Siguiente","Next")}</span><h3 style="margin-top:10px">Villa {nxt}</h3></a>
</div></div></section>
{cta(P, img=v["hero"].replace("000", "014"), title=t(f"Visita la Villa {n}", f"Visit Villa {n}"), interes=f"Villa%20{n}")}
'''
    pages.append(page(f"{CAMP}villa-{n}/index.html", f"Villa {n} · Campanario Golf Villas, Estepona · Grupo SOMAR",
         f"Villa {n} en El Campanario Golf, Estepona: 4 dormitorios, parcela de {v['plot']} m², {v['tot']} m² construidos, piscina privada y sótano de {v['base']} m². Fotos y planos.", body, og=v["hero"]))

# EDIFICIO MUSEO
P = "../../"
TYPES = [("35 m²", "Loft", t("Para 2 · hasta 3", "Sleeps 2 · up to 3")), ("60 m²", t("1 dormitorio", "1 bedroom"), t("Para 2 · hasta 4", "Sleeps 2 · up to 4")),
         ("55 m²", t("Dúplex 2 dormitorios", "2-bedroom duplex"), t("Terraza con vistas a la Alcazaba", "Terrace facing the Alcazaba"))]
body = f'''
<section class="hero">
  <div class="bg">{pic("museo-fachada", ("Fachada blanca del edificio con balcones de forja en el centro de Málaga", "White façade with wrought-iron balconies in central Málaga"), eager=True, hero=True)}</div>
  <div class="hud"><span><span class="dot"></span>{t("En gestión · Soho Boutique Hotels","Under management · Soho Boutique Hotels")}</span><span>36.72° N · 4.42° W</span></div>
  <div class="in">
    <nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><a href="../">{t("Proyectos","Projects")}</a><span>/</span><span>{t("Edificio Museo","Museo building")}</span></nav>
    <h1>{t("Edificio Museo","Museo building")}</h1>
    <p class="lead">{t("Un edificio de nuestra propiedad en calle Marquesa de Moya, en el centro histórico de Málaga, a dos minutos del Museo Picasso.", "A building we own on Calle Marquesa de Moya, in Málaga's old town, two minutes from the Picasso Museum.")}</p>
    <div class="row on-img"><a class="btn solid" href="https://www.sohohoteles.com/destinos/apartamentos-soho-boutique-museo-1-llave/">{t("Reservar una estancia","Book a stay")} {ARROW}</a></div>
    {stats([("14", t("Apartamentos","Apartments")), ("2′", "Museo Picasso"), ("3′", "Alcazaba"), ("5′", t("Catedral","Cathedral"))])}
  </div>
</section>
<section class="band"><div class="wrap split">
  <div class="rv"><span class="label">{t("El activo","The asset")}</span><h2 style="margin-top:16px">{t("Demanda constante, ingresos recurrentes","Steady demand, recurring income")}</h2>
  <p class="lead" style="margin-top:22px">{t("Lo explota Soho Boutique Hotels como apartamentos turísticos, con gestión profesional y activa. Para nosotros es la pieza de inversión a largo plazo: un inmueble en la mejor zona de la ciudad con ocupación todo el año.", "It is operated by Soho Boutique Hotels as tourist apartments, with professional and active management. For us it is the long-term investment piece: a property in the city's best area with year-round occupancy.")}</p>
  <div class="data" style="margin-top:28px">{"".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b, _ in TYPES)}</div></div>
  <div class="ph rv" style="aspect-ratio:1">{pic("museo-entrada", ("Entrada del edificio con la placa de Soho Boutique", "Building entrance with the Soho Boutique sign"), "(max-width:860px) 100vw, 50vw")}</div>
</div></section>
<section class="band dark grid-lines"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Tipologías","Unit types")}</span><h2>{t("Tres formas de quedarse","Three ways to stay")}</h2></div></div>
  <div class="specs">{"".join(f'<div class="rv"><span class="label">{c}</span><h3>{b} · {a}</h3><p>{t("Cocina equipada, baño completo, wifi y aire acondicionado.","Fitted kitchen, full bathroom, wifi and air conditioning.")}</p></div>' for a, b, c in TYPES)}</div>
  <div class="mosaic rv" style="margin-top:28px;grid-auto-rows:clamp(160px,20vw,300px)">{gal_btn("museo-fachada", ("Fachada del edificio", "Building façade"), "m", "w2 h2")}{gal_btn("museo-duplex", ("Dormitorio de un dúplex", "Bedroom in a duplex"), "m", "w2")}{gal_btn("museo-loft", ("Loft con salón y cocina", "Loft with living room and kitchen"), "m")}{gal_btn("museo-entrada", ("Entrada del edificio", "Building entrance"), "m")}</div>
</div></section>
{cta(P, img="museo-fachada", title=t("¿Quieres invertir con nosotros?","Want to invest with us?"), text=t("Buscamos nuevos activos en la Costa del Sol y estamos abiertos a coinvertir con otras familias.","We are looking for new assets on the Costa del Sol and are open to co-investing with other families."), interes="Inversion")}
'''
pages.append(page("proyectos/edificio-museo/index.html", "Edificio Museo · 14 apartamentos en el centro de Málaga · Grupo SOMAR",
     "Edificio de 14 apartamentos boutique en calle Marquesa de Moya, centro histórico de Málaga, explotado por Soho Boutique Hotels.", body, og="museo-fachada"))

# NOSOTROS
P = "../"
VALS = [(t("Largo plazo","Long term"), t("Invertimos nuestro propio patrimonio: cada proyecto tiene que tener sentido dentro de diez años.","We invest our own capital: every project has to make sense ten years from now.")),
        (t("Calidad sin atajos","Quality without shortcuts"), t("Materiales nobles, buena arquitectura y luz mediterránea en cada estancia.","Fine materials, good architecture and Mediterranean light in every room.")),
        (t("Trato directo","Direct contact"), t("Hablas con la familia que está detrás del proyecto, de la primera llamada a la entrega de llaves.","You speak with the family behind the project, from first call to handover."))]
body = f'''
<section class="hero short">
  <div class="bg">{pic("r4-014", ("Villa al atardecer con el salón iluminado", "Villa at dusk with the living room lit"), eager=True, hero=True)}</div>
  <div class="in"><nav class="crumbs" {localized_attr("aria-label", ("Ruta", "Breadcrumb"))}><a href="{P}">{t("Inicio","Home")}</a><span>/</span><span>{t("Nosotros","About")}</span></nav>
  <h1>{t("Una familia que construye para quedarse","A family that builds to stay")}</h1></div>
</section>
<section class="band"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="label">Grupo SOMAR</span><h2 style="margin-top:16px">{t("Promover, invertir, gestionar","Develop, invest, manage")}</h2></div>
  <div class="rv"><p class="lead">{t("Grupo SOMAR es la empresa de nuestra familia. Promovemos viviendas residenciales pensadas para crear valor duradero, como las villas de El Campanario Golf, e invertimos en activos que gestionamos con socios profesionales, como nuestro edificio en el centro de Málaga.", "Grupo SOMAR is our family's company. We develop residential homes designed to create lasting value, like the villas at El Campanario Golf, and invest in assets we manage with professional partners, like our building in central Málaga.")}</p>
  <p class="lead">{t("Venimos de lejos: tres generaciones de arquitectos y promotores en Málaga, desde el estudio que abrió nuestro abuelo en 1965 hasta Grupo Evemarina y Doña Julia Golf Resort.", "We come from a long way back: three generations of architects and developers in Málaga, from the studio our grandfather opened in 1965 to Grupo Evemarina and Doña Julia Golf Resort.")} <a href="{P}trayectoria/" style="color:var(--acc-text)">{t("Ver trayectoria", "See our track record")} →</a></p>
  <p class="lead">{t("Nuestra forma de trabajar es sencilla: preservar el capital, obtener rentabilidades sensatas a lo largo de todo el ciclo inmobiliario y construir cosas de las que estemos orgullosos.", "Our way of working is simple: preserve capital, earn sound returns across the whole property cycle and build things we are proud of.")}</p></div>
</div></section>
<section class="band dark grid-lines"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Principios","Principles")}</span><h2>{t("Lo que no negociamos","What we don't negotiate")}</h2></div></div>
  <div class="specs">{"".join(f'<div class="rv"><span class="label">0{i+1}</span><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(VALS))}</div>
</div></section>
<section class="band" id="oportunidades"><div class="wrap split">
  <div class="rv"><span class="label">{t("Oportunidades","Opportunities")}</span><h2 style="margin-top:16px">{t("¿Tienes un solar o un edificio?","Own a plot or a building?")}</h2>
  <p class="lead" style="margin-top:22px">{t("Buscamos suelo y edificios para rehabilitar en la Costa del Sol, y estamos abiertos a coinvertir con otras familias e inversores.","We are looking for land and buildings to refurbish on the Costa del Sol, and are open to co-investing with other families and investors.")}</p>
  <div class="row" style="margin-top:26px"><a class="btn solid" href="{P}contacto/?interes=Inversion">{t("Hablemos","Let's talk")} {ARROW}</a></div></div>
  <div class="ph rv" style="aspect-ratio:4/3">{pic("r5-002", ("Villa con muro de piedra natural", "Villa with a natural stone wall"), "(max-width:860px) 100vw, 50vw")}</div>
</div></section>
'''
pages.append(page("nosotros/index.html", "Nosotros · Grupo SOMAR Properties", "Grupo SOMAR es una empresa familiar que promueve, invierte y gestiona vivienda en la Costa del Sol.", body, og="r4-014"))

exec(open(os.path.join(ROOT, "_build", "trayectoria.py")).read())
exec(open(os.path.join(ROOT, "_build", "inversores.py")).read())

# CONTACTO
P = "../"
TOPICS = [("Villa 4", "Villa 4"), ("Villa 5", "Villa 5"), ("Villa 8", "Villa 8"), ("Campanario", "Campanario Golf Villas"), ("Inversion", "Inversión", "Investment"), ("Otro", "Otro", "Other")]
options = "".join(
    f'<option value="{value}" data-topic-es="{labels[0]}" data-topic-en="{labels[-1]}">{" / ".join(labels)}</option>'
    for value, *labels in TOPICS
)
body = f'''
<section class="band" style="padding-top:150px"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="label">{t("Contacto","Contact")}</span><h1 style="font-size:clamp(44px,6.4vw,96px);margin-top:16px">{t("Hablemos","Let's talk")}</h1>
  <p class="lead" style="margin-top:22px">{t("Te respondemos nosotros, la familia. Visitas a las villas, dossier completo, precios o propuestas de inversión.","The family answers you directly. Villa viewings, full dossier, prices or investment proposals.")}</p>
  <div class="ways" style="margin-top:30px">
    <a href="https://wa.me/{WA}"><span><small>WhatsApp</small>{PHONE}</span>{ARROW}</a>
    <a href="tel:+{WA}"><span><small>{t("Teléfono","Phone")}</small>{PHONE}</span>{ARROW}</a>
    <a href="mailto:{MAIL}"><span><small>Email</small>{MAIL}</span>{ARROW}</a>
  </div></div>
  <form class="form rv" id="form">
    <div class="two"><label>{t("Nombre","Name")}<input id="f-name" required autocomplete="name"></label><label>{t("Teléfono o email","Phone or email")}<input id="f-contact" required autocomplete="email"></label></div>
    <label>{t("Me interesa","I'm interested in")}<select id="f-topic">{options}</select></label>
    <label>{t("Mensaje","Message")}<textarea id="f-msg"></textarea></label>
    <button class="btn solid" type="submit" style="justify-self:start">{t("Enviar por WhatsApp","Send via WhatsApp")} {ARROW}</button>
    <p class="mute" role="status" style="font-size:14px;margin:0"><span id="f-note">{t("Se abrirá WhatsApp con tu mensaje listo para enviar.","WhatsApp will open with your message ready to send.")}</span><span id="f-fallback" hidden>{t(f"Si WhatsApp no se ha abierto, escríbenos al {PHONE} o a {MAIL}.", f"If WhatsApp did not open, message us on {PHONE} or {MAIL}.")}</span></p>
  </form>
</div></section>
'''
pages.append(page("contacto/index.html", "Contacto · Grupo SOMAR Properties", "Contacta con Grupo SOMAR por WhatsApp, teléfono o email: visitas, dossier y precios de las villas de El Campanario Golf.", body))

# SOMAR EN DATOS (página de hechos y preguntas frecuentes, legible para personas y para IA)
FAQ = [
 ("¿Puedo invertir con Grupo SOMAR?", "Can I invest with Grupo SOMAR?",
  "Sí. SOMAR coinvierte con otras familias, family offices y socios estratégicos en promoción residencial prime, rehabilitación de edificios y activos en renta en la Costa del Sol, siempre con capital de la familia en cada operación. Se puede entrar por proyecto, aportar suelo o un edificio o colaborar como socio estratégico. La información está en la página de inversores y se puede pedir la presentación del grupo por WhatsApp (+34 617 44 30 29) o email.",
  "Yes. SOMAR co-invests with other families, family offices and strategic partners in prime residential development, building refurbishment and income assets on the Costa del Sol, always with family capital in each deal. You can join a specific project, contribute land or a building, or partner strategically. Details are on the investors page, and the group presentation is available via WhatsApp (+34 617 44 30 29) or email."),
 ("¿Qué experiencia tiene la familia detrás de SOMAR?", "What experience does the family behind SOMAR have?",
  "Tres generaciones de arquitectura y promoción en Málaga: el estudio de Eduardo Ramos Guerbos (1965), Ramos y Ramos Arquitectos (1992) y Grupo Evemarina (2001), fundado por Borja Ramos, que desarrolló Doña Julia Golf Resort en Casares (650 ha, campo de golf abierto en 2005 y hotel proyectado con Hyatt) y proyectos con César Pelli (Las Palmas) y Rafael Moneo (Málaga). En 2005 el grupo facturó 164 M€ y superaba los 200 empleados.",
  "Three generations of architecture and development in Málaga: the studio of Eduardo Ramos Guerbos (1965), Ramos y Ramos Arquitectos (1992) and Grupo Evemarina (2001), founded by Borja Ramos, which developed Doña Julia Golf Resort in Casares (650 ha, golf course open since 2005 and a hotel planned with Hyatt) and projects with César Pelli (Las Palmas) and Rafael Moneo (Málaga). In 2005 the group had €164M in revenue and more than 200 employees."),
 ("¿Qué es Grupo SOMAR Properties?", "What is Grupo SOMAR Properties?",
  "Es una empresa familiar española que promueve, invierte y gestiona vivienda en la Costa del Sol (Málaga). Promueve viviendas residenciales pensadas para crear valor a largo plazo e invierte en activos que gestiona con socios profesionales.",
  "A Spanish family company that develops, invests in and manages homes on the Costa del Sol (Málaga). It develops residential homes designed to create long-term value and invests in assets managed with professional partners."),
 ("¿Qué proyectos tiene SOMAR?", "What projects does SOMAR have?",
  "Campanario Golf Villas, una promoción propia de 8 villas en El Campanario Golf (Estepona), de las que quedan 3 a la venta; y el Edificio Museo, un edificio en propiedad con 14 apartamentos turísticos en el centro histórico de Málaga, explotado por Soho Boutique Hotels.",
  "Campanario Golf Villas, its own development of 8 villas at El Campanario Golf (Estepona), with 3 still for sale; and the Museo building, an owned building with 14 tourist apartments in Málaga's old town, operated by Soho Boutique Hotels."),
 ("¿Dónde están las Campanario Golf Villas?", "Where are the Campanario Golf Villas?",
  "En la urbanización de El Campanario Golf, Estepona, en la Nueva Milla de Oro, el tramo de costa entre San Pedro Alcántara (Marbella) y Estepona, dentro del llamado Triángulo del Golf (campos de El Campanario, El Paraíso y La Atalaya). Están a unos 9 minutos de San Pedro, 15 de Puerto Banús, 17 de Estepona y 50 del aeropuerto de Málaga.",
  "At El Campanario Golf, Estepona, on the New Golden Mile between San Pedro Alcántara (Marbella) and Estepona, in the Golf Triangle (El Campanario, El Paraíso and La Atalaya courses). About 9 minutes from San Pedro, 15 from Puerto Banús, 17 from Estepona and 50 from Málaga airport."),
 ("¿Qué villas quedan disponibles y cómo son?", "Which villas are still available and what are they like?",
  "Quedan las villas 4, 5 y 8. Todas tienen 4 dormitorios, piscina privada, jardín con vistas al campo de golf y sótano polivalente. Villa 4: parcela de 680,93 m², 529,56 m² construidos en total, 4 baños y sótano de 157,82 m². Villa 5: parcela de 567,32 m², 525,97 m² construidos, 3 baños y aseo, sótano de 174,96 m² con garaje para dos coches. Villa 8: parcela de 419,37 m², 362,70 m² construidos, 3 baños y aseo, sótano de 92,05 m².",
  "Villas 4, 5 and 8 remain. All have 4 bedrooms, a private pool, a garden facing the golf course and a multi-purpose basement. Villa 4: 680.93 m² plot, 529.56 m² total built, 4 bathrooms, 157.82 m² basement. Villa 5: 567.32 m² plot, 525.97 m² built, 3 bathrooms plus WC, 174.96 m² basement with a two-car garage. Villa 8: 419.37 m² plot, 362.70 m² built, 3 bathrooms plus WC, 92.05 m² basement."),
 ("¿Qué calidades tienen las villas?", "What are the villas' specifications?",
  "Arquitectura contemporánea con piedra natural y grandes ventanales, placas solares integradas, climatización por aerotermia, casa inteligente, porcelánico de gran formato 90×90 en planta baja y sótano, tarima en planta alta, baños en piedra y suite principal con vestidor y terraza.",
  "Contemporary architecture with natural stone and large windows, integrated solar panels, aerothermal climate control, smart home, 90×90 large-format porcelain on the ground floor and basement, wood-look floors upstairs, stone bathrooms and a master suite with dressing room and terrace."),
 ("¿Se pueden personalizar?", "Can they be customised?",
  "Sí. Se pueden añadir bodega acristalada a medida, gimnasio equipado, sauna, interiorismo llave en mano, sistema de seguridad y gestión de la propiedad y del alquiler vacacional.",
  "Yes. Options include a custom glass wine cellar, equipped gym, sauna, turnkey interior design, a security system, and property and holiday-rental management."),
 ("¿Cuánto cuestan y en qué estado están?", "How much are they and what stage are they at?",
  "El precio se facilita a consulta, junto con el dossier completo con planos y calidades. Las villas están en la fase final de obra.",
  "Prices are given on request, together with the full dossier with plans and specifications. The villas are in the final stage of construction."),
 ("¿Cómo puedo visitarlas o pedir información?", "How can I visit or get information?",
  "Directamente con la familia: WhatsApp o teléfono +34 617 44 30 29, email info@gruposomarproperties.com, o el formulario de la web.",
  "Directly with the family: WhatsApp or phone +34 617 44 30 29, email info@gruposomarproperties.com, or the website form."),
 ("¿Qué es el Edificio Museo?", "What is the Museo building?",
  "Un edificio propiedad de SOMAR en la calle Marquesa de Moya, en el centro histórico de Málaga, a 2 minutos del Museo Picasso, 3 de la Alcazaba y 5 de la Catedral. Tiene 14 apartamentos (lofts de 35 m², apartamentos de 1 dormitorio de 60 m² y dúplex de 2 dormitorios de 55 m² con terraza a la Alcazaba) que explota Soho Boutique Hotels como alojamiento turístico.",
  "A building owned by SOMAR on Calle Marquesa de Moya in Málaga's old town, 2 minutes from the Picasso Museum, 3 from the Alcazaba and 5 from the Cathedral. It has 14 apartments (35 m² lofts, 60 m² one-bedroom apartments and 55 m² two-bedroom duplexes with a terrace facing the Alcazaba), operated by Soho Boutique Hotels as tourist accommodation."),
 ("¿SOMAR busca nuevos proyectos o socios?", "Is SOMAR looking for new projects or partners?",
  "Sí. Busca suelo y edificios para rehabilitar en la Costa del Sol y está abierta a coinvertir con otras familias e inversores.",
  "Yes. It is looking for land and buildings to refurbish on the Costa del Sol and is open to co-investing with other families and investors."),
]
P = "../"
facts = [("Grupo SOMAR Properties", t("Nombre", "Name")), (t("Empresa familiar", "Family company"), t("Tipo", "Type")),
         ("Costa del Sol", t("Zona", "Area")), (t("Promover · invertir · gestionar", "Develop · invest · manage"), t("Actividad", "Activity")),
         (t("2 proyectos", "2 projects"), t("Cartera actual", "Current portfolio")), (t("Desde 1965", "Since 1965"), t("Trayectoria familiar", "Family track record")), (PHONE, "WhatsApp")]
faq_html = "".join(f'<details class="rv"><summary><h3>{t(qe, qn)}</h3></summary><p class="lead">{t(ae, an)}</p></details>' for qe, qn, ae, an in FAQ)
body = f"""
<style>.faq details{{border-top:1px solid var(--line);padding:22px 0}}.faq details:last-child{{border-bottom:1px solid var(--line)}}.faq summary{{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:20px;align-items:center}}.faq summary::-webkit-details-marker{{display:none}}.faq summary::after{{content:"+";font:300 28px var(--sans);color:var(--acc)}}.faq details[open] summary::after{{content:"–"}}.faq .lead{{margin:14px 0 0;max-width:75ch}}</style>
<section class="band" style="padding-top:150px"><div class="wrap">
  <div class="head rv"><div><span class="label">{t("Ficha resumen", "Fact sheet")}</span><h1 style="font-size:clamp(44px,6.4vw,96px);margin-top:16px">{t("SOMAR en datos", "SOMAR in facts")}</h1></div>
  <p class="lead">{t("Todo lo esencial sobre Grupo SOMAR y sus proyectos, en una sola página.", "Everything essential about Grupo SOMAR and its projects, on one page.")}</p></div>
  <div class="data rv">{"".join(f'<div><b style="font-size:clamp(18px,1.6vw,22px);white-space:normal">{a}</b><span>{b}</span></div>' for a, b in facts)}</div>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap faq">
  <span class="label rv" style="margin-bottom:20px">{t("Preguntas frecuentes", "Frequently asked questions")}</span>
  {faq_html}
  <div class="row rv" style="margin-top:36px"><a class="btn solid" href="{P}contacto/">{t("Hablar con la familia", "Talk to the family")} {ARROW}</a><a class="btn" href="{P}llms.txt">llms.txt</a></div>
</div></section>
"""
pages.append(page("datos/index.html", "SOMAR en datos · Preguntas frecuentes · Grupo SOMAR Properties",
     "Datos clave y preguntas frecuentes sobre Grupo SOMAR Properties: Campanario Golf Villas en Estepona (villas 4, 5 y 8 disponibles) y el Edificio Museo en Málaga.", body))

# llms.txt (resumen en Markdown para asistentes de IA; mismo contenido que la web)
with open("llms.txt", "w") as f:
    f.write("# Grupo SOMAR Properties\n\n> Empresa familiar española que promueve, invierte y gestiona vivienda en la Costa del Sol (Málaga). / Spanish family company that develops, invests in and manages homes on the Costa del Sol.\n\n")
    f.write(f"Contacto / Contact: WhatsApp y teléfono {PHONE} · {MAIL} · {SITE}/contacto/\n\n## Proyectos / Projects\n\n")
    f.write(f"- [Campanario Golf Villas]({SITE}/{CAMP}): 8 villas de 4 dormitorios con piscina privada frente al golf de El Campanario, Estepona. Quedan 3 (villas 4, 5 y 8). Precio a consultar.\n")
    for n, v in VILLAS.items():
        f.write(f"  - [Villa {n}]({SITE}/{CAMP}villa-{n}/): parcela {v['plot']} m², {v['tot']} m² construidos, 4 dormitorios, sótano {v['base']} m², piscina {v['pool']} m².\n")
    f.write(f"- [Edificio Museo]({SITE}/proyectos/edificio-museo/): edificio en propiedad con 14 apartamentos turísticos en el centro histórico de Málaga (calle Marquesa de Moya), explotado por Soho Boutique Hotels.\n\n")
    f.write(f"## Más información / More\n\n- [SOMAR en datos y preguntas frecuentes]({SITE}/datos/)\n- [Nosotros]({SITE}/nosotros/)\n- [Trayectoria de la familia desde 1965]({SITE}/trayectoria/)\n- [Inversores: coinversión con la familia]({SITE}/inversores/)\n- [Todos los proyectos]({SITE}/proyectos/)\n\n## Preguntas frecuentes\n\n")
    f.write("## Trayectoria de la familia / Family track record\n\n")
    for h in HP:
        nm = h["name"] if "<span" not in h["name"] else "Ciudad de la Salud"
        f.write(f"- [{nm}]({SITE}/trayectoria/{h['slug']}/) ({h['year']})\n")
    f.write("\n")
    for qe, _, ae, _ in FAQ:
        f.write(f"### {qe}\n{ae}\n\n")

# 404
body = f'''<section class="band" style="padding-top:170px;min-height:70vh"><div class="wrap"><span class="label">404</span><h1 style="font-size:clamp(44px,6.4vw,96px);margin-top:16px">{t("Esta página no existe","This page does not exist")}</h1>
<div class="row" style="margin-top:30px"><a class="btn solid" href="./">{t("Ir al inicio","Go home")} {ARROW}</a></div></div></section>'''
page("404.html", "Página no encontrada · Grupo SOMAR", "Página no encontrada.", body)

# sitemap
with open("sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in pages) + "</urlset>\n")
print("\n".join(pages))
