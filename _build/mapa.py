# Mapa interactivo de la Costa del Sol (SVG propio, sin librerías). Se ejecuta desde build.py antes de las páginas.
def _xy(lon, lat):
    return round((lon + 5.40) * 804, 1), round((36.82 - lat) * 1000, 1)

COAST = [(-5.32, 36.22), (-5.28, 36.28), (-5.25, 36.33), (-5.21, 36.37), (-5.17, 36.40), (-5.14, 36.42), (-5.08, 36.45), (-5.02, 36.47),
         (-4.95, 36.49), (-4.88, 36.505), (-4.80, 36.50), (-4.72, 36.49), (-4.65, 36.52), (-4.61, 36.55), (-4.56, 36.58), (-4.50, 36.61),
         (-4.46, 36.65), (-4.42, 36.70), (-4.37, 36.72), (-4.30, 36.72), (-4.25, 36.725)]
CITIES = [("Sotogrande", -5.27, 36.29, "r"), ("Estepona", -5.146, 36.427, "r"), ("Marbella", -4.885, 36.51, "b"),
          ("Fuengirola", -4.625, 36.54, "r"), ("Málaga", -4.42, 36.72, "t")]

def map_pins(P):
    return [
     ("now", -5.04, 36.485, "Campanario Golf Villas", t("En venta · Estepona", "For sale · Estepona"),
      t("8 villas de 4 dormitorios frente al golf. Quedan 3.", "8 four-bedroom villas on the golf course. 3 left."), f"{P}{CAMP}"),
     ("now", -4.414, 36.724, t("Edificio Museo", "Museo building"), t("En gestión · Málaga centro", "Managed · Central Málaga"),
      t("14 apartamentos junto al Museo Picasso.", "14 apartments next to the Picasso Museum."), f"{P}proyectos/edificio-museo/"),
     ("past", -5.228, 36.388, "Doña Julia Golf Resort", t("2002 · Casares", "2002 · Casares"),
      t("650 ha, golf de 18 hoyos y ≈ 7.000 viviendas planificadas.", "650 ha, an 18-hole course and ≈ 7,000 planned homes."), f"{P}trayectoria/dona-julia-golf-resort/"),
     ("past", -5.252, 36.412, "Park Hyatt Casares", t("2006 · Hotel", "2006 · Hotel"),
      t("Proyectado con Hyatt; hoy se transforma en el Conrad Costa del Sol.", "Planned with Hyatt; now becoming the Conrad Costa del Sol."), f"{P}trayectoria/park-hyatt-casares/"),
     ("past", -5.285, 36.44, t("Ciudad de la Salud", "Health City"), t("2008 · Casares", "2008 · Casares"),
      t("Hospital universitario, campus y parque tecnológico en ≈ 700 ha.", "University hospital, campus and tech park on ≈ 700 ha."), f"{P}trayectoria/ciudad-de-la-salud/"),
     ("past", -5.268, 36.295, "Isla Carey", t("2005 · Sotogrande", "2005 · Sotogrande"),
      t("Áticos y dúplex sobre la marina.", "Penthouses and duplexes on the marina."), f"{P}trayectoria/#archivo"),
     ("past", -4.70, 36.565, "La Hacienda de Mijas Golf", t("2006 · Mijas", "2006 · Mijas"),
      t("260 apartamentos y áticos en el Valle del Golf.", "260 apartments and penthouses in the Golf Valley."), f"{P}trayectoria/#archivo"),
     ("past", -4.434, 36.714, "Hoyo de Esparteros", t("2008 · Málaga centro", "2008 · Central Málaga"),
      t("Hotel y oficinas con anteproyecto de Rafael Moneo.", "Hotel and offices with a preliminary design by Rafael Moneo."), f"{P}trayectoria/hoyo-de-esparteros/"),
     ("past", -4.372, 36.734, "Cortijo de Mazas", t("2008 · Málaga", "2008 · Málaga"),
      t("Chalés pareados con jardín y vistas al mar.", "Semi-detached houses with gardens and sea views."), f"{P}trayectoria/cortijo-de-mazas/"),
    ]

def costa_map(P, title=None):
    coast = " ".join(f"{x},{y}" for x, y in (_xy(*c) for c in COAST))
    land = f"M0,0 L0,600 L{coast.replace(' ', ' L')} L925,0 Z"
    cities = ""
    for n, lon, lat, pos in CITIES:
        x, y = _xy(lon, lat)
        dx, dy, anchor = {"r": (-14, 4, "end"), "b": (0, -16, "middle"), "t": (10, -16, "start")}[pos]
        cities += f'<circle cx="{x}" cy="{y}" r="2.5" class="cdot"/><text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}" class="ctxt">{n.upper()}</text>'
    pins = map_pins(P)
    pins_html = ""
    for g, lon, lat, name, kind, desc, href in pins:
        x, y = _xy(lon, lat)
        esc = lambda s: html.escape(s, quote=True)
        pins_html += (f'<a class="mpin {g}" href="{href}" data-g="{g}" data-t="{esc(name)}" data-k="{esc(kind)}" data-d="{esc(desc)}" '
                      f'style="left:{x/925*100:.2f}%;top:{y/600*100:.2f}%"><span class="pr"></span><span class="sr">{name}</span></a>')
    g0, _, _, n0, k0, d0, h0 = pins[0]
    return f'''<div class="cmap rv" data-f="all">
  <div class="mtop"><div class="mfilter" role="group" {localized_attr("aria-label", ("Filtrar el mapa", "Filter the map"))}>
    <button type="button" data-f="all" aria-pressed="true">{t("Todo", "All")}</button><button type="button" data-f="now" aria-pressed="false"><i class="now"></i>{t("Hoy", "Today")}</button><button type="button" data-f="past" aria-pressed="false"><i class="past"></i>{t("Trayectoria", "Track record")}</button></div>
    <span class="mono mhud">36.2°–36.8° N · 4.3°–5.4° W</span></div>
  <div class="mstage"><div class="mplot">
    <svg viewBox="0 0 925 600" aria-hidden="true" preserveAspectRatio="xMidYMid meet">
      <defs><pattern id="mgrid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" class="gl"/></pattern>
      <pattern id="mdots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" class="ld"/></pattern></defs>
      <rect width="925" height="600" fill="url(#mgrid)"/>
      <path d="{land}" class="land"/><path d="{land}" fill="url(#mdots)"/>
      <polyline points="{coast}" class="coast"/>
      <text x="300" y="540" class="sea">MAR MEDITERRÁNEO</text>
      {cities}
    </svg>
    {pins_html}</div>
    <div class="mcard"><span class="mc-k label">{k0}</span><h3 class="mc-t">{n0}</h3><p class="mc-d">{d0}</p><a href="{h0}">{t("Ver ficha", "View details")} {ARROW}</a></div>
  </div>
</div>'''
