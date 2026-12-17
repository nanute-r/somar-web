#!/usr/bin/env python3
"""Puerta de calidad de la web de Grupo SOMAR.

Uso:  python3 _build/build.py && python3 _build/check.py
Comprueba las «Decisiones cerradas» de AGENTS.md y que los enlaces internos existen.
Termina con «OK» o con la lista de fallos (código de salida 1).
"""
import html, json, os, re, struct, sys
from pathlib import Path
from urllib.parse import urlparse, unquote
from xml.etree import ElementTree

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"fonts", "img", ".git", "_build", "docs", "node_modules"}
fails = []
exec(open(os.path.join(ROOT, "_build", "prensa.py"), encoding="utf-8").read())
PRESS = prensa(lambda es, en: f'<span lang="es">{es}</span><span lang="en">{en}</span>')

def fail(msg):
    fails.append(msg)

# Los GLB públicos son autónomos y no llevan autoría, rutas ni nombres de escena.
def check_model(path):
    try:
        with path.open("rb") as glb:
            magic, version, total, length, tag = struct.unpack("<4sIII4s", glb.read(20))
            if (magic, version, total, tag) != (b"glTF", 2, path.stat().st_size, b"JSON") or length > total - 20:
                raise ValueError
            model = json.loads(glb.read(length))
        if re.search(r'"(name|generator|extras|copyright|uri|author|location|address|latitude|longitude)"\s*:', json.dumps(model), re.I):
            fail(f"{path.name}: revisa los metadatos y enlaces del modelo")
        return model
    except (OSError, ValueError, struct.error):
        fail(f"{path.name}: falta el modelo o el formato GLB no es válido")

for suffix in ("", "-movil"):
    check_model(Path(ROOT, "img", "casa-chilches", "modelo", f"vivienda-web{suffix}.glb"))
    path = Path(ROOT, "img", "almendrales", "modelo", f"vivienda-web{suffix}.glb")
    model = check_model(path)
    if model is not None:
        if path.stat().st_size > (5 if suffix else 12) * 1_000_000:
            fail(f"Los Almendrales: {path.name} supera su límite de descarga")
        scenes = model.get("scenes", [])
        if len(scenes) != 1 or len(scenes[0].get("nodes", [])) != 5:
            fail(f"Los Almendrales: {path.name} debe separar parcela, sótano, baja, alta y cubierta")
for folder in ("docs", "img", "proyectos", "assets"):
    for item in Path(ROOT, folder).rglob("*"):
        if item.name.lower() in {"privacidad.md", "ficha.json"} and "_privado" not in item.parts:
            fail(f"{item.name}: documento de referencia fuera de la carpeta privada")

pages = []
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith(".")]
    for f in files:
        if f.endswith(".html") and not (d == ROOT and f.startswith("google") and len(f) == 27):
            pages.append(os.path.join(d, f))
if not pages:
    print("No hay páginas generadas: ejecuta antes python3 _build/build.py"); sys.exit(1)

def rel(p):
    return os.path.relpath(p, ROOT)

def visible_text(src):
    src = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", src)
    src = re.sub(r"(?s)<[^>]+>", " ", src)
    return html.unescape(re.sub(r"\s+", " ", src))

# Frases que no pueden aparecer en ningún sitio (texto visible, atributos, JSON-LD, llms.txt)
BANNED = [
    (r"\b200[89]\b", "fecha excluida (decisión 4)"),
    (r"\batta\b", "nombre ATTA (decisión 1)"),
    (r"\bcrisis\b", "mención a la crisis (decisión 4)"),
    (r"\b(concurso|deudas?|insolvency|bankruptcy|debts?)\b|obras? (parada|paralizada)|abandoned", "contenido excluido (decisión 4)"),
    (r"\bconrad\b", "mención al Conrad (decisión 4)"),
    (r"\bhyatt\b", "mención a Hyatt (decisión 4)"),
    (r"abandonad", "mención a abandono (decisión 4)"),
    (r"600[.,\s]?000\s*(?:€|euros?|EUR)|prompt\s+maestro|master\s+prompt|la casa de tu\s+padre|your father.s house|Dossier_Villa_Los_Almendrales|/_privado/", "material privado (decisión 10b)"),
    (r"\+?10\.000\s*(viviendas|homes)", "cifra antigua de viviendas (decisión 5)"),
    (r"164\s*M€|€164M", "cifra antigua de facturación (decisión 5)"),
    (r"200\s*(empleados|employees)", "cifra antigua de empleados (decisión 5)"),
    (r"Guerbos\b", "Guerbós sin tilde (decisión 7)"),
    (r"planes urbanísticos en toda la Costa del Sol", "texto antiguo del hito 1965 (decisión 7)"),
    (r"cada villa hay seis", "«cada villa» en vez de «cada hogar» (decisión 8)"),
    (r"Invierte junto a la familia|Invest alongside the family", "llamada a inversores demasiado obvia (decisión 11)"),
    (r"Solicitar presentación|Request a presentation", "llamada a inversores demasiado obvia (decisión 11)"),
]

# La ruta de publicación se deduce de la página y el dominio de GitHub Pages.
with open(os.path.join(ROOT, "CNAME"), encoding="utf-8") as domain:
    site = "https://" + domain.read().strip() + "/"
published = set()
metadata = {"título ES": set(), "título EN": set(), "descripción": set()}

for p in pages:
    raw = open(p, encoding="utf-8").read()
    text = visible_text(raw)
    blob = text + " " + html.unescape(raw)
    restricted = blob
    if rel(p) == "proyectos/los-almendrales/index.html":
        cameras = "aerea cenital acceso olivar glorieta piscina porche padel noche salon cocina dormitorio".split()
        renders = re.findall(r'data-gal="concept"[^>]*data-full="[^"]*/almendrales/([a-z]+)\.jpg"', raw)
        captions = re.findall(r'<figcaption><span class="camera">(\d+)</span>', raw)
        if (raw.count('data-gal="concept"') != len(cameras) or renders != cameras
                or captions != [f"{n:02d}" for n in range(1, len(cameras) + 1)]):
            fail("Los Almendrales: comprueba el orden y los pies de las doce cámaras del plano")
        plans = ["implantacion.jpg", "explanacion.jpg", "secciones.jpg", "baja.webp", "primera.webp", "sotano.webp"]
        sheets = re.findall(r'data-gal="concept-plans"[^>]*data-full="[^"]*/almendrales/([^"]+)"', raw)
        if raw.count('data-gal="concept-plans"') != len(plans) or sheets != plans:
            fail("Los Almendrales: revisa las tres láminas de la parcela y las tres plantas")
        vertical = re.search(r'<img src="[^"]*/almendrales/cenital\.jpg"[^>]*width="(\d+)" height="(\d+)"', raw)
        if not vertical or int(vertical[1]) >= int(vertical[2]):
            fail("Los Almendrales: la cámara 02 debe mostrar la parcela en vertical")
        if not all(x in text for x in ("levantamiento topográfico", "topographical survey")):
            fail("Los Almendrales: falta la nota sobre las cotas orientativas")
        if not all(x in text for x in ("Imágenes conceptuales", "Conceptual images", "Montes de Málaga")):
            fail("Los Almendrales: faltan los rótulos de proyecto conceptual")
        if re.search(r'geocoordinates|latitude|longitude|streetAddress|/docs/almendrales/|catastro|\.glb\b|class="cmap"', raw, re.I):
            fail("Los Almendrales: comprueba la privacidad y la carga bajo demanda del modelo")
    # Solo los dos titulares autorizados, con su fecha y URL exactas.
    # Incluso en Prensa se comprueban las demás exclusiones.
    if rel(p) == "trayectoria/index.html":
        if raw.count(PRESS) != 1:
            fail("trayectoria: revisa los dos enlaces de Prensa autorizados")
        rest = raw.replace(PRESS, "", 1)
        restricted = visible_text(rest) + " " + html.unescape(rest)
    for pat, why in BANNED:
        scope = restricted if pat in (r"\b200[89]\b", r"\bhyatt\b") else blob
        m = re.search(pat, scope, re.I if pat != r"Guerbos\b" else 0)
        if m:
            fail(f"{rel(p)}: {why} → «{m.group(0)}»")
    if "slide-toggle" in raw:
        fail(f"{rel(p)}: hay botón de pausa/play en el carrusel (decisión 15)")
    if re.search(r'<a[^>]+href="[^"]*llms\.txt"[^>]*class="[^"]*btn|class="[^"]*btn[^"]*"[^>]+href="[^"]*llms\.txt"', raw):
        fail(f"{rel(p)}: hay un botón a llms.txt (decisión 16)")
    if re.search(r"Geist|monospace", raw):
        fail(f"{rel(p)}: aparece Geist o una fuente monoespaciada (decisión 13)")
    for label, pattern in (
        ("título ES", r"<title\b[^>]*>([^<]+)</title>"),
        ("título EN", r'<title\b[^>]*\bdata-en="([^"]+)"'),
        ("descripción", r'<meta name="description" content="([^"]+)"'),
    ):
        values = re.findall(pattern, raw)
        if len(values) != 1 or not values[0].strip() or values[0] in metadata[label]:
            fail(f"{rel(p)}: {label} ausente o duplicado")
        metadata[label].update(values)
    if rel(p) == "404.html":
        if '<meta name="robots" content="noindex">' not in raw or 'rel="canonical"' in raw:
            fail("404.html: debe mantener noindex y omitir la URL canónica")
    else:
        url = site + rel(p).replace(os.sep, "/").removesuffix("index.html")
        published.add(url)
        if (re.findall(r'<link rel="canonical" href="([^"]+)"', raw) != [url]
                or re.findall(r'<meta property="og:url" content="([^"]+)"', raw) != [url]):
            fail(f"{rel(p)}: la URL canónica y og:url deben coincidir con {url}")

    # Comprobar también las variantes de pantalla, el visor y sus miniaturas.
    markup = re.sub(r"(?is)<script\b.*?</script>", " ", raw)
    links = re.findall(r'\s(?:href|src|data-full|data-preview)="([^"#]+)', markup)
    # Las vistas de respaldo y los mapas de luz se piden solo al abrir el visor.
    if rel(p) == "proyectos/los-almendrales/index.html":
        stills = re.findall(r'data-still="([^"]+)"', markup)
        if ('id="studio"' not in markup or len(stills) != 4 or 'img/almendrales/modelo/' not in markup
                or sorted(re.findall(r'data-floor="(-?\d+)"', markup)) != ["-1", "0", "1", "2"]):
            fail("Los Almendrales: revisa las cuatro vistas de la maqueta y sus alternativas estáticas")
        links.extend(stills)
        links.append("/assets/scene/almendrales.js")
    elif rel(p) == "proyectos/casa-chilches/index.html":
        if not all(markup.count(f'data-gal="{group}"') == count for group, count in
                   (("concept", 10), ("maqueta", 13), ("concept-plans", 2))):
            fail("Casa Chilches: se requieren 10 imágenes, 13 vistas y 2 planos")
        if 'id="studio"' not in markup or sorted(re.findall(r'data-floor="(-?\d+)"', markup)) != ["-1", "0", "1"]:
            fail("Casa Chilches: se requieren las tres vistas de la maqueta")
        links.extend(re.findall(r'data-still="([^"]+)"', markup))
        links.extend("/img/casa-chilches/modelo/vivienda-web" + suffix + ".glb" for suffix in ("", "-movil"))
        if re.search(r'streetAddress|GeoCoordinates|latitude|longitude|catastro|class="cmap"|\.glb', raw, re.I):
            fail("Casa Chilches: comprueba la privacidad y la carga bajo demanda")
    elif 'id="studio"' in markup:
        villa = re.search(r'data-villa="(\d+)"', markup)
        base = re.search(r'data-base="([^"]+)"', markup)
        if not villa or not base or sorted(re.findall(r'data-floor="(-?\d+)"', markup)) != ["-1", "0", "1", "2"]:
            fail(f"{rel(p)}: faltan datos del visor o alguna de sus cuatro vistas")
        else:
            links.extend(f"{base[1]}{key}.webp" for key in ("all", "0", "1", "2"))
            links.append(f"/assets/villas/light/{villa[1]}-house.webp")
            links.extend(f"/assets/villas/light/{villa[1]}-{i}.webp" for i in range(3))
        for render in re.findall(r'data-image="([^"]+)"', markup):
            if not any(url.endswith(f"/{render}.webp") for url in links):
                fail(f"{rel(p)}: el render {render} no está en la galería")
    for srcset in re.findall(r'\s(?:image)?srcset="([^"]+)"', markup):
        links.extend(item.split()[0] for item in srcset.split(",") if item.strip())
    for attr in links:
        u = urlparse(attr)
        if u.scheme in ("http", "https"):
            if u.netloc.endswith("gruposomarproperties.com"):
                attr = u.path
            else:
                continue
        if u.scheme in ("mailto", "tel", "data", "javascript") or attr.startswith("//"):
            continue
        path = unquote(attr.split("?")[0])
        target = os.path.join(ROOT, path.lstrip("/")) if path.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(p), path))
        if os.path.isdir(target):
            target = os.path.join(target, "index.html")
        if not os.path.exists(target):
            fail(f"{rel(p)}: enlace roto → {attr}")

for extra in ["llms.txt", "sitemap.xml", "robots.txt"]:
    fp = os.path.join(ROOT, extra)
    if not os.path.exists(fp):
        fail(f"falta {extra}")
        continue
    s = open(fp, encoding="utf-8").read()
    if extra == "sitemap.xml":
        try:
            locations = [node.text for node in ElementTree.fromstring(s).iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
            if sorted(locations) != sorted(published):
                fail("sitemap.xml: las URL deben coincidir con las páginas públicas, sin duplicados")
        except (ElementTree.ParseError, TypeError):
            fail("sitemap.xml: XML o URL no válidos")
    if extra == "robots.txt" and f"Sitemap: {site}sitemap.xml" not in s.splitlines():
        fail("robots.txt: falta la referencia al sitemap del dominio")
    for pat, why in BANNED:
        if re.search(pat, s, re.I if pat != r"Guerbos\b" else 0):
            fail(f"{extra}: {why}")

# Decisiones de estructura
if os.path.exists(os.path.join(ROOT, "trayectoria", "park-hyatt-casares")):
    fail("existe trayectoria/park-hyatt-casares (decisión 4)")

home = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
if not 6 <= home.count('class="work-card"') <= 8:
    fail("index.html: la selección debe incluir entre seis y ocho proyectos")
if 'class="invest' in home:
    fail("index.html: tarjeta de inversión en la portada (decisión 11)")
if not re.search(r'href="inversores/"[^>]*>\s*(<span lang="es">)?Inversión', home):
    fail("index.html: el menú debe decir «Inversión» (decisión 11)")
foot = home[home.find("<footer"):]
if "Marbella" not in foot or re.search(r"Estepona\s*[·,]\s*Málaga", foot):
    fail("index.html: la sede del pie debe ser Marbella (decisión 3)")
# Distinguir la sede de la organización de la dirección del inmueble.
for p in pages:
    if rel(p) == "404.html":
        continue
    raw = open(p, encoding="utf-8").read()
    try:
        data = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
        graph = json.loads(data[1])["@graph"] if data else []
        company = next(n for n in graph if n.get("@type") == "Organization")
        if company["address"]["addressLocality"] != "Marbella":
            fail(f"{rel(p)}: la sede debe ser Marbella (decisión 3)")
        if re.search(r"/villa-\d+/", rel(p)):
            villa = next(n["mainEntity"] for n in graph if n.get("@type") == "WebPage")
            if villa["@type"] != "SingleFamilyResidence" or villa["address"]["addressLocality"] != "Estepona":
                fail(f"{rel(p)}: la villa debe estar en Estepona (decisiones 1 y 3)")
    except (ValueError, StopIteration, KeyError, TypeError):
        fail(f"{rel(p)}: datos estructurados incompletos o no válidos")

proj = open(os.path.join(ROOT, "proyectos", "index.html"), encoding="utf-8").read()
def card_pos(h):
    m = re.search(r'<a class="card[^"]*" href="' + re.escape(h) + '"', proj)
    return m.start() if m else -1
order = [card_pos(h) for h in ("campanario-golf-villas/", "edificio-museo/", "los-almendrales/", "casa-chilches/", "../trayectoria/", "../nosotros/#oportunidades")]
if -1 in order or order != sorted(order):
    fail("proyectos/index.html: orden de tarjetas debe ser Campanario, Museo, Los Almendrales, Casa Chilches, Trayectoria, Próximo proyecto (decisión 12)")

# Historia familiar. Los hitos no pueden sustituir el nombre ni el alcance del estudio.
story_path = os.path.join(ROOT, "trayectoria", "index.html")
story = open(story_path, encoding="utf-8").read()
# Cada ficha y cada lámina de archivo deben tener un destino en el selector.
destinations = re.findall(r'<article class="mcard"[^>]*>\s*<a href="../trayectoria/([^"]+)"', story)
for path in published:
    if path.startswith(site + "trayectoria/") and path != site + "trayectoria/":
        if path.removeprefix(site + "trayectoria/") not in destinations:
            fail(f"mapa: falta la ficha {path}")
for anchor in re.findall(r'<figure class="acard" id="([^"]+)"', story):
    if "#" + anchor not in destinations:
        fail(f"mapa: falta la imagen de archivo {anchor}")
for folder, slug in [("limonar", "el-limonar")]:
    cover = os.path.isfile(os.path.join(ROOT, "img", folder, "portada.jpg"))
    if (site + "proyectos/" + slug + "/" in published) != cover or (card_pos(slug + "/") >= 0) != cover:
        fail(f"{slug}: la publicación de la ficha y la tarjeta debe coincidir con su portada")
entries = re.findall(r"<li\b[^>]*>.*?</li>", story, re.S)
if not any(all(phrase in visible_text(entry) for phrase in (
        "1965", "Eduardo Ramos Guerbós", "en toda la provincia de Málaga, de la costa a Ronda"
)) for entry in entries):
    fail("trayectoria: revisa el fundador y el texto del hito de 1965 (decisión 7)")
if "Detrás de cada hogar hay seis décadas de oficio" not in visible_text(story):
    fail("trayectoria: falta la frase sobre los hogares de la familia (decisión 8)")
for name in ("Edificio Bahía", "Edificio San Juan Bosco"):
    rows = [entry for entry in entries if name in visible_text(entry)]
    if len(rows) != 1 or "<a " in rows[0] or visible_text(story).count(name) != 1:
        fail(f"trayectoria: {name} solo debe aparecer como fila sin ficha (decisión 9)")

# Tanto los símbolos como los códigos de moneda pueden ir antes o después.
# El signo de euro al final de una frase no es un límite de palabra.
camp = os.path.join(ROOT, "proyectos", "campanario-golf-villas")
for d, _, files in os.walk(camp):
    for f in files:
        if not f.endswith(".html"):
            continue
        path = os.path.join(d, f)
        raw = open(path, encoding="utf-8").read()
        text = visible_text(raw)
        if re.search(r"\d\s*(?:€|EUR\b)|(?:€|\bEUR)\s*\d", html.unescape(raw) + " " + text, re.I):
            fail(f"{rel(path)}: aparece un precio (decisión 2)")
        if re.search(r'"(?:price|lowPrice|highPrice)"\s*:\s*"?\d', raw):
            fail(f"{rel(path)}: aparece un precio en datos estructurados (decisión 2)")
        if not all(label in text.lower() for label in ("precio a consultar", "price on request")):
            fail(f"{rel(path)}: falta el precio a consultar en ES o EN (decisión 2)")

investment = open(os.path.join(ROOT, "inversores", "index.html"), encoding="utf-8").read()
if "no constituye una oferta de inversión" not in visible_text(investment):
    fail("inversión: falta el aviso informativo (decisión 10)")
for source in ("Aena", "Colegio de Registradores", "Savills", "Knight Frank"):
    if source not in visible_text(investment):
        fail(f"inversión: falta la fuente de mercado {source} (decisión 10)")

contact = open(os.path.join(ROOT, "contacto", "index.html"), encoding="utf-8").read()
if 'class="cways"' not in contact:
    fail("contacto: falta la lista .cways (decisión 17)")
block = re.search(r"<form\b[^>]*>.*?</form>", contact, re.S)
form = block[0] if block else ""
buttons = [(channel, visible_text(label)) for channel, label in
           re.findall(r'<button\b[^>]*data-via="([^"]+)"[^>]*>(.*?)</button>', form, re.S)]
if [key for key, _ in buttons] != ["mail", "wa"] or any(
    label not in item for (_, item), label in zip(buttons, ("Enviar por email", "Enviar por WhatsApp"))
):
    fail("contacto: «Enviar por email» debe ir antes (izquierda) que WhatsApp (decisión 18)")
if "✓ Enviado correctamente" not in visible_text(form) or "mailto:" in form.lower():
    fail("contacto: revisa la confirmación del formulario y el envío directo (decisión 18)")

# Las fichas deben abrir el formulario con el proyecto que se acaba de consultar.
topics = set(re.findall(r'<option\b[^>]*value="([^"]+)"', form))
for p in pages:
    raw = open(p, encoding="utf-8").read()
    for value in re.findall(r'contacto/\?interes=([^"&]+)', raw):
        if unquote(value) not in topics:
            fail(f"{rel(p)}: motivo de contacto desconocido → {value}")

js = open(os.path.join(ROOT, "assets", "site.js"), encoding="utf-8").read()
if "formsubmit.co/ajax/" not in js:
    fail("site.js: el formulario debe enviar por FormSubmit AJAX (decisión 18)")
if "mailto:" in js.lower():
    fail("site.js: el formulario no debe abrir mailto (decisión 18)")

for sheet in ("site.css", "portfolio.css", "chilches.css", "almendrales.css"):
    css = open(os.path.join(ROOT, "assets", sheet), encoding="utf-8").read()
    for bad, why in [("#46e0d4", "turquesa antiguo"), ("#00a99d", "turquesa antiguo"), ("Geist", "fuente Geist")]:
        if bad.lower() in css.lower():
            fail(f"{sheet}: {why} (decisión 13)")

if fails:
    print(f"FALLOS ({len(fails)}):")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"OK · {len(pages)} páginas revisadas")

# Verificación de Google Search Console: no borrar.
if not os.path.isfile(os.path.join(ROOT, "google579d9c370d34b9f9.html")):
    fail("falta el archivo de verificación de Google Search Console (google579d9c370d34b9f9.html)")
