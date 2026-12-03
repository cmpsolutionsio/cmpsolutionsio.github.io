"""Genera llms-full.txt: el texto de cada página del sitio, en Markdown, para modelos de lenguaje.

Lee las URLs de sitemap.xml, abre el HTML de cada una en este repo, se queda con el
contenido de <main> (sin menú, formularios, demo, botones ni recuadros para brokers)
y lo pasa a Markdown. Así llms-full.txt dice siempre lo mismo que las páginas.

Correr desde la raíz de web/ cada vez que cambie una página o se sume una nota:

    uv run --with beautifulsoup4 --with markdownify python _scripts/generar-llms-full.py
"""

import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlparse
from xml.etree import ElementTree

from bs4 import BeautifulSoup
from markdownify import markdownify

RAIZ = Path(__file__).resolve().parent.parent
BASE = "https://cmpsolutions.info/"
SALIDA = RAIZ / "llms-full.txt"

# Páginas del sitemap que no suman para un modelo de lenguaje.
EXCLUIR = {"/blog/", "/privacidad.html"}

# Lo que se saca de cada página antes de pasarla a Markdown.
SACAR = [
    ".cel",  # frases cortas que solo se ven en el celular: repiten lo de la compu
    "script", "style", "noscript", "svg", "img", "picture", "form", "button",
    "input", "select", "textarea", "iframe", "nav",
    ".demo", ".para-broker", ".cta", ".more", ".toc", ".crumbs",
    "#blog", "#form", "#segui-leyendo",
]

MAQUETAS = "[role=img], .hero-card, .chat, .ia-chat, .phone, .mock, .mocks"

RESUMEN = (
    "> CMP Solutions es una empresa de software inmobiliario de Buenos Aires, Argentina. Arma "
    "soluciones a medida para inmobiliarias: WhatsApp con IA, Próximo Paso (un CRM a medida) y "
    "Una Sola Lista (las listas de precios de varias desarrolladoras en una sola, comparable y al día)."
)


def urls_del_sitemap():
    arbol = ElementTree.parse(RAIZ / "sitemap.xml")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [loc.text.strip() for loc in arbol.findall(".//s:loc", ns)]


def archivo_de(url):
    ruta = urlparse(url).path
    if ruta.endswith("/"):
        ruta += "index.html"
    return RAIZ / ruta.lstrip("/")


def a_markdown(url, html):
    sopa = BeautifulSoup(html, "html.parser")
    titulo = sopa.title.get_text(strip=True) if sopa.title else url
    main = sopa.find("main") or sopa.body
    # Las maquetas (pantallas, chats y tarjetas de ejemplo) se reemplazan por su descripción.
    for nodo in main.select(MAQUETAS):
        if nodo.decomposed:
            continue
        etiqueta = nodo.get("aria-label", "")
        if "ficticios" in etiqueta:
            nodo.replace_with(BeautifulSoup(f"<p><em>Ejemplo: {etiqueta}.</em></p>", "html.parser"))
        else:
            nodo.decompose()
    for selector in SACAR:
        for nodo in main.select(selector):
            nodo.decompose()
    # Una sola cabecera por página: el <title> va arriba y los <h1> pasan a <h2>.
    for h1 in main.find_all("h1"):
        h1.name = "h2"
    # Las tarjetas que son un link entero se dejan como texto.
    for link in main.find_all("a"):
        if link.find(["h2", "h3", "h4", "p", "div"]):
            link.unwrap()
    # En pantalla los separa el CSS; en texto hace falta un espacio después de cada uno.
    for nodo in main.find_all(["b", "strong", "s", "small", "span"]):
        siguiente = nodo.next_sibling
        if siguiente is not None and not str(siguiente)[:1].isspace():
            nodo.insert_after(" ")
    # Los <s> del precio tachado se leen como "antes": se dejan como texto.
    for nodo in main.find_all("s"):
        nodo.unwrap()
    for link in main.find_all("a", href=True):
        href = link["href"]
        if href.startswith(("mailto:", "tel:", "https://wa.me")):
            continue
        link["href"] = urljoin(url, href)
    texto = markdownify(str(main), heading_style="ATX", bullets="-")
    texto = re.sub(r"[ \t]+\n", "\n", texto)
    texto = re.sub(r"\n{3,}", "\n\n", texto).strip()
    return titulo, texto


def main():
    partes = [
        "# CMP Solutions: texto completo del sitio",
        "",
        RESUMEN,
        "",
        f"Texto de las páginas de {BASE}, al {date.today():%d/%m/%Y}. "
        f"El índice corto está en {BASE}llms.txt. Si algo no coincide, vale lo que dice cada página.",
    ]
    faltan = []
    for url in urls_del_sitemap():
        if urlparse(url).path in EXCLUIR:
            continue
        archivo = archivo_de(url)
        if not archivo.exists():
            faltan.append(url)
            continue
        titulo, texto = a_markdown(url, archivo.read_text(encoding="utf-8"))
        partes += ["", "---", "", f"# {titulo}", "", f"URL: {url}", "", texto]
    if faltan:
        sys.exit("No encuentro el HTML de: " + ", ".join(faltan))
    SALIDA.write_text("\n".join(partes) + "\n", encoding="utf-8")
    print(f"{SALIDA.name}: {SALIDA.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
