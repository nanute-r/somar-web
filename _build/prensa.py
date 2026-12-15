"""Única excepción de prensa, compartida por el generador y la comprobación."""
NOTICIAS = (
    ("El Confidencial",
     "https://www.elconfidencial.com/mercados/2008-01-30/grupo-evemarina-vende-el-hotel-hyatt-por-70-millones-a-un-fondo-de-inversion-especializado_857704/",
     "Grupo Evemarina vende el hotel Hyatt a un fondo de inversión especializado",
     "Grupo Evemarina sells the Hyatt hotel to a specialist investment fund"),
    ("La Opinión de Málaga",
     "https://www.laopiniondemalaga.es/economia/2008/01/30/grupo-evemarina-vende-hotel-hyatt-29126848.html",
     "Grupo Evemarina vende el hotel Hyatt",
     "Grupo Evemarina sells the Hyatt hotel"),
)


def prensa(t):
    date = t("30 de enero de 2008", "30 January 2008")
    rows = "".join(
        f'<a href="{url}"><div>{source}<time datetime="2008-01-30">{date}</time></div>'
        f'<h3>{t(es, en)}</h3></a>' for source, url, es, en in NOTICIAS
    )
    return f'<section class="coverage wrap" id="prensa"><h2>{t("Prensa", "Press")}</h2>{rows}</section>'
