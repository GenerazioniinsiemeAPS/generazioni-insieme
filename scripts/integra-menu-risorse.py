from pathlib import Path
from bs4 import BeautifulSoup
from formato_html import serialize_html

R = Path(__file__).resolve().parents[1]
for p in R.glob("*.html"):
    s = BeautifulSoup(p.read_text(), "html.parser")
    nav = s.select_one("nav#navlinks")
    if not nav or nav.select_one('a[href="archivio.html"]'):
        continue
    nav.append(
        BeautifulSoup(
            '<div class="nav-group"><button aria-expanded="false" class="nav-trigger" type="button">Risorse<span aria-hidden="true" class="nav-chevron">⌄</span></button><div class="nav-submenu"><a href="archivio.html">Archivio</a><a href="sala-stampa.html">Notizie e sala stampa</a><a href="modulistica.html">Modulistica</a><a href="link-utili.html">Link utili</a><a href="nel-mondo.html">Generazioni Insieme nel mondo</a><a href="redazione.html">Redazione</a></div></div><a href="cerca.html">Cerca</a>',
            "html.parser",
        )
    )
    c = s.select_one(".accessibility-controls")
    if c and not c.select_one('a[href="cerca.html"]'):
        c.append(
            BeautifulSoup(
                '<a class="utility-search" href="cerca.html">Cerca nel sito</a>', "html.parser"
            )
        )
    p.write_text(serialize_html(s))
