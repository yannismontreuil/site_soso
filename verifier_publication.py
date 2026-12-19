"""Vérifie les pages, les liens Doctolib et l'accès des robots après mise en ligne."""

import argparse
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

from publier import INFO_PAGES, SERVICES

DOCTOLIB = "https://www.doctolib.fr/masseur-kinesitherapeute/thiais/sophia-montreuil"
BOTS = ("Googlebot", "bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot")
ROBOTS_META = {"robots", *(bot.lower() for bot in BOTS)}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.robots_rules = []
        self.links = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "link" and attrs.get("rel", "").lower() == "canonical":
            self.canonicals.append(attrs.get("href"))
        if tag == "meta" and attrs.get("name", "").lower() in ROBOTS_META:
            self.robots_rules.append(attrs.get("content", "").lower())


def fetch(url, user_agent):
    request = Request(url, headers={"User-Agent": user_agent})
    with urlopen(request, timeout=12) as response:
        if response.status != 200 or response.url != url:
            raise ValueError(f"{url} → HTTP {response.status}, adresse finale {response.url}")
        return response.read().decode("utf-8"), response.headers


def check_page(url, agent):
    html, headers = fetch(url, agent)
    page = Page()
    page.feed(html)
    if page.canonicals != [url]:
        raise ValueError(f"{url} → URL canonique attendue {url}, trouvée {page.canonicals}")
    directives = page.robots_rules + headers.get_all("X-Robots-Tag", [])
    if any(re.search(r"\b(?:noindex|none)\b", rule, re.I) for rule in directives):
        raise ValueError(f"{url} → directive d’exclusion de l’index détectée")
    if DOCTOLIB not in page.links:
        raise ValueError(f"{url} → lien direct vers la fiche Doctolib absent")
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Racine HTTPS publique, par exemple https://sophiamontreuil.fr/")
    args = parser.parse_args()
    base = args.url.rstrip("/") + "/"
    target = urlsplit(base)
    if target.scheme != "https" or not target.hostname or target.path != "/" or target.query or target.fragment:
        parser.error("Indiquer la racine HTTPS du site.")
    sitemap_url = urljoin(base, "sitemap.xml")
    try:
        # L'agent générique vérifie la publication ordinaire, puis chaque agent
        # de recherche vérifie sa propre réponse depuis cette machine.
        identity = "SophiaSiteCheck/1.0"
        robots_url = urljoin(base, "robots.txt")
        robots, _ = fetch(robots_url, identity)
        rules = RobotFileParser(robots_url)
        rules.parse(robots.splitlines())
        if sitemap_url not in (rules.site_maps() or []):
            raise ValueError("robots.txt → sitemap public absent")
        xml, _ = fetch(sitemap_url, identity)
        live_pages = {node.text for node in ElementTree.fromstring(xml).findall("./{*}url/{*}loc")}
        sub_urls = {urljoin(base, route) for route in (*SERVICES, *INFO_PAGES)}
        expected = {base, *sub_urls}
        if not expected.issubset(live_pages):
            raise ValueError(f"Sitemap → pages manquantes : {', '.join(sorted(expected - live_pages))}")
        llms_url = urljoin(base, "llms.txt")
        llms_text, _ = fetch(llms_url, identity)
        if DOCTOLIB not in llms_text or "{{BASE_URL}}" in llms_text:
            raise ValueError("llms.txt → lien Doctolib absent ou URL de base non résolue")
        for page_url in sorted(expected):
            page = check_page(page_url, identity)
            if page_url == base:
                links = {urljoin(base, link) for link in page.links}
                if missing := sub_urls - links:
                    raise ValueError(f"Accueil → liens internes manquants : {', '.join(sorted(missing))}")
            for agent in BOTS:
                if not rules.can_fetch(agent, page_url):
                    raise ValueError(f"{page_url} → robots.txt bloque {agent}")
                check_page(page_url, agent)
        print("Pages publiques, sitemap, liens Doctolib et réponses aux agents de recherche vérifiés.")
        return 0
    except (OSError, ValueError, ElementTree.ParseError) as error:
        print(f"Vérification arrêtée : {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
