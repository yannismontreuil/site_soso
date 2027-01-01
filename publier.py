"""Construit un dossier de publication statique (aperçu ou production)."""
import argparse
import json
import os
import re
import shutil
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).parent
PREVIEW = ROOT / "site"
DEFAULT_GA4_ID = "G-WJ4MW47MVF"
SERVICES = {
    "reeducation-fonctionnelle/": (
        "Rééducation fonctionnelle, cancer du sein, abdominale & respiratoire à Thiais",
        "Rééducation fonctionnelle, orthopédique, post-opératoire, ondes de choc, técarthérapie, cancer du sein, abdominale et respiratoire",
        "Rééducation fonctionnelle",
    ),
    "ondes-de-choc-tecartherapie/": (
        "Ondes de choc & técarthérapie à Thiais Village",
        "Ondes de choc et técarthérapie pour tendinopathies, épine calcanéenne et douleurs musculaires",
        "Ondes de choc & técarthérapie",
    ),
    "balneotherapie/": (
        "Balnéothérapie à Thiais Village",
        "Kiné balnéo, balnéothérapie et rééducation en eau chaude",
        "Balnéothérapie",
    ),
    "reeducation-sportive/": (
        "Kinésithérapie du sport, réathlétisation & performance physique à Thiais",
        "Kinésithérapie du sport, réathlétisation, ondes de choc, técarthérapie, performance sportive et condition physique",
        "Kiné du sport & réathlétisation",
    ),
}
INFO_PAGES = {
    "infos-pratiques/": "Infos pratiques",
}
REQUIRED_KEYS = {
    "domaine",
    "editeur",
    "siret",
    "email_pro",
    "numero_ordre",
    "rpps",
    "paiement",
    "hebergeur",
}
OPTIONAL_KEYS = {"accessibilite", "honoraires"}
ALL_KEYS = REQUIRED_KEYS | OPTIONAL_KEYS


def validate_domain(raw_domain, parser, allow_subpath=False):
    domain = urlsplit(raw_domain.strip())
    valid_host = re.fullmatch(r"[a-z0-9][a-z0-9.-]*\.[a-z0-9-]+", domain.netloc, re.I)
    if domain.scheme != "https" or not valid_host or domain.query or domain.fragment:
        parser.error("Indiquer une URL HTTPS valide (ex. https://sophiamontreuil.fr/).")
    if not allow_subpath and domain.path not in ("", "/"):
        parser.error("Indiquer la racine HTTPS du domaine public, sans sous-dossier (ex. https://sophiamontreuil.fr/).")
    path = domain.path.rstrip("/")
    return f"https://{domain.netloc.lower()}{path}/"


def add_page_metadata(html, site_url, page_url, legal_link="", extra_metadata="", indexable=True):
    if indexable:
        html = html.replace(
            '<meta name="robots" content="noindex">',
            '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">',
        )
    html = html.replace(
        "  <!-- Release metadata -->",
        f'  <link rel="canonical" href="{page_url}">\n'
        f'  <meta property="og:url" content="{page_url}">\n'
        f'  <meta property="og:image" content="{site_url}assets/partage.jpg">\n'
        '  <meta property="og:image:type" content="image/jpeg">\n'
        '  <meta property="og:image:width" content="1200">\n'
        '  <meta property="og:image:height" content="630">\n'
        '  <meta property="og:image:alt" content="Sophia Montreuil, kinésithérapeute, 3 rue de la Résistance, CC Thiais Village, 94320 Thiais">\n'
        '  <meta name="twitter:card" content="summary_large_image">\n'
        f"{extra_metadata}",
    )
    if legal_link:
        html = html.replace(
            "        <!-- Release legal link -->",
            f'        <a href="{legal_link}">Mentions légales</a>',
        )
    return html


def build_analytics_embed(asset_prefix=""):
    ga_id = os.environ.get("GA4_MEASUREMENT_ID", DEFAULT_GA4_ID).strip()
    if ga_id and not re.fullmatch(r"G-[A-Z0-9]+", ga_id):
        raise ValueError("GA4_MEASUREMENT_ID doit avoir le format G-XXXXXXXXXX.")
    if not ga_id:
        return ""
    return (
        f'  <script async src="https://www.googletagmanager.com/gtag/js?id={ga_id}"></script>\n'
        "  <script>\n"
        "    window.dataLayer = window.dataLayer || [];\n"
        "    function gtag(){dataLayer.push(arguments);}\n"
        "    gtag('js', new Date());\n"
        f"    gtag('config', '{ga_id}');\n"
        "  </script>\n"
        f'  <script defer src="{asset_prefix}assets/analytics.js"></script>\n'
    )


def build_maps_embed(asset_prefix=""):
    maps_key = os.environ.get("GOOGLE_MAPS_BROWSER_KEY", "").strip()
    if maps_key and not re.fullmatch(r"[a-zA-Z0-9_-]+", maps_key):
        raise ValueError("GOOGLE_MAPS_BROWSER_KEY doit contenir une clé navigateur Google Maps.")
    if not maps_key:
        return "", ""
    maps_embed = (
        f'  <meta name="google-maps-browser-key" content="{maps_key}">\n'
        f'  <script type="module" src="{asset_prefix}assets/google-reviews.js"></script>\n'
    )
    maps_privacy = (
        '<p>La note peut être affichée par un composant Google Maps qui charge des ressources '
        'depuis les serveurs de Google. Consultez les '
        '<a href="https://maps.google.com/help/terms_maps/">conditions de Google Maps</a> et '
        'la <a href="https://policies.google.com/privacy?hl=fr">politique de confidentialité de Google</a>.</p>'
    )
    return maps_embed, maps_privacy


def build_service_jsonld(url, service_url, name, service_type, breadcrumb_label):
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": service_url + "#service",
                "name": name,
                "serviceType": service_type,
                "url": service_url,
                "provider": {"@id": url + "#cabinet-sophia-montreuil"},
                "areaServed": [
                    {"@type": "City", "name": "Thiais"},
                    {"@type": "AdministrativeArea", "name": "Val-de-Marne"},
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil", "item": url},
                    {"@type": "ListItem", "position": 2, "name": breadcrumb_label, "item": service_url},
                ],
            },
        ],
    }
    return (
        '  <script type="application/ld+json">\n'
        f'{json.dumps(data, ensure_ascii=False, indent=2)}\n'
        "  </script>"
    )


def build_breadcrumb_jsonld(url, page_url, breadcrumb_label):
    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": url},
            {"@type": "ListItem", "position": 2, "name": breadcrumb_label, "item": page_url},
        ],
    }
    return (
        '  <script type="application/ld+json">\n'
        f'{json.dumps(data, ensure_ascii=False, indent=2)}\n'
        "  </script>"
    )


def build_sitemap(url):
    today = date.today().isoformat()
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        f"  <url><loc>{url}</loc><lastmod>{today}</lastmod></url>",
    ]
    for page in (*SERVICES, *INFO_PAGES):
        lines.append(f"  <url><loc>{url}{page}</loc><lastmod>{today}</lastmod></url>")
    lines.append("</urlset>\n")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apercu",
        metavar="URL",
        help="Génère un dossier d’aperçu en ligne (noindex) pour cette URL HTTPS, sans fichier JSON complet.",
    )
    parser.add_argument(
        "--live",
        metavar="URL",
        help="Génère un dossier public indexable (ex. GitHub Pages) pour cette URL HTTPS, sans fichier JSON complet.",
    )
    parser.add_argument("infos", nargs="?", type=Path, help="Fichier JSON complété avec Sophia (mode production)")
    parser.add_argument("sortie", type=Path, help="Nouveau dossier à publier")
    args = parser.parse_args()

    if args.apercu and args.live:
        parser.error("Choisir soit --apercu, soit --live.")
    if args.apercu or args.live:
        if args.infos is not None:
            parser.error("En mode --apercu / --live, indiquer uniquement l’URL et le dossier de sortie.")
        url = validate_domain(args.apercu or args.live, parser, allow_subpath=True)
        infos = None
        indexable = bool(args.live)
    else:
        if args.infos is None:
            parser.error("Indiquer le fichier JSON (production) ou utiliser --apercu / --live URL.")
        try:
            raw = json.loads(args.infos.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            parser.error(str(error))
        if not isinstance(raw, dict):
            parser.error("Le fichier doit contenir un objet JSON.")
        missing = sorted(key for key in REQUIRED_KEYS if not str(raw.get(key) or "").strip())
        if missing:
            parser.error("Champs obligatoires à compléter : " + ", ".join(missing))
        if any(not isinstance(raw.get(key, ""), str) for key in ALL_KEYS):
            parser.error("Les valeurs doivent être des chaînes de caractères.")
        infos = {key: str(raw.get(key, "")).strip() for key in ALL_KEYS}
        url = validate_domain(infos["domaine"], parser)
        indexable = True
        if not re.fullmatch(r"[0-9]{11}", infos["rpps"]):
            parser.error("Le RPPS doit comporter 11 chiffres.")
        if not re.fullmatch(r"[0-9]{14}", infos["siret"]):
            parser.error("Le SIRET doit comporter 14 chiffres.")
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", infos["email_pro"]):
            parser.error("Indiquer une adresse électronique professionnelle valide.")

    if args.sortie.exists() or args.sortie.is_symlink() or PREVIEW in args.sortie.resolve().parents:
        parser.error("Choisir un nouveau dossier en dehors de site/.")

    try:
        maps_embed, maps_privacy = build_maps_embed("")
        home_analytics = build_analytics_embed("") if indexable else ""
        sub_analytics = build_analytics_embed("../") if indexable else ""
    except ValueError as error:
        parser.error(str(error))

    has_legal = infos is not None
    html = (PREVIEW / "index.html").read_text(encoding="utf-8")
    html = add_page_metadata(
        html,
        url,
        url,
        legal_link="mentions-legales.html" if has_legal else "",
        extra_metadata=home_analytics + maps_embed,
        indexable=indexable,
    )
    html = html.replace(
        '"@id": "#cabinet-sophia-montreuil",',
        f'"@id": "{url}#cabinet-sophia-montreuil",\n        "url": "{url}",\n        "logo": "{url}assets/logo.png",\n        "image": "{url}assets/sophia-montreuil.webp",',
    )
    rpps = infos["rpps"] if infos else "10112298491"
    html = html.replace(
        '"@id": "#sophia-montreuil",',
        f'"@id": "{url}#sophia-montreuil",\n'
        f'        "url": "{url}",\n'
        f'        "image": "{url}assets/sophia-montreuil.webp",\n'
        '        "identifier": {\n'
        '          "@type": "PropertyValue",\n'
        '          "propertyID": "RPPS",\n'
        f'          "value": "{rpps}"\n'
        '        },',
    )
    html = html.replace(
        '"employee": {"@id": "#sophia-montreuil"}',
        f'"employee": {{"@id": "{url}#sophia-montreuil"}}',
    )
    html = html.replace(
        '"worksFor": {"@id": "#cabinet-sophia-montreuil"}',
        f'"worksFor": {{"@id": "{url}#cabinet-sophia-montreuil"}}',
    )

    if infos:
        data = {key: escape(value) for key, value in infos.items()}
        if data["accessibilite"]:
            html = html.replace(
                "          <!-- Release accessibility -->",
                f'          <div class="accessibility"><h3>Accessibilité du cabinet</h3><p>{data["accessibilite"]}</p></div>',
            )
        fee_parts = []
        if data["honoraires"]:
            fee_parts.append(f'Honoraires du cabinet\u00a0: {data["honoraires"]}')
        if data["paiement"]:
            fee_parts.append(f'Moyens de paiement\u00a0: {data["paiement"]}')
        if fee_parts:
            html = html.replace(
                "          <!-- Release fees -->",
                f'          <p>{" ".join(fee_parts)}</p>',
            )

    service_pages = {}
    for path, (name, service_type, breadcrumb_label) in SERVICES.items():
        service_url = url + path
        service_file = Path(path) / "index.html"
        service_pages[service_file] = add_page_metadata(
            (PREVIEW / service_file).read_text(encoding="utf-8"),
            url,
            service_url,
            legal_link="../mentions-legales.html" if has_legal else "",
            extra_metadata=sub_analytics + build_service_jsonld(url, service_url, name, service_type, breadcrumb_label),
            indexable=indexable,
        )

    for path, breadcrumb_label in INFO_PAGES.items():
        info_url = url + path
        info_file = Path(path) / "index.html"
        service_pages[info_file] = add_page_metadata(
            (PREVIEW / info_file).read_text(encoding="utf-8"),
            url,
            info_url,
            legal_link="../mentions-legales.html" if has_legal else "",
            extra_metadata=sub_analytics + build_breadcrumb_jsonld(url, info_url, breadcrumb_label),
            indexable=indexable,
        )

    shutil.copytree(PREVIEW, args.sortie)
    (args.sortie / "index.html").write_text(html, encoding="utf-8")
    for service_file, service_html in service_pages.items():
        (args.sortie / service_file).write_text(service_html, encoding="utf-8")

    not_found = args.sortie / "404.html"
    if not_found.exists():
        base_path = urlsplit(url).path
        not_found.write_text(
            not_found.read_text(encoding="utf-8")
            .replace('href="/assets/', f'href="{base_path}assets/')
            .replace('href="/"', f'href="{base_path}"'),
            encoding="utf-8",
        )

    llms_path = args.sortie / "llms.txt"
    if llms_path.exists():
        llms_path.write_text(
            llms_path.read_text(encoding="utf-8").replace("{{BASE_URL}}", url),
            encoding="utf-8",
        )

    if indexable:
        with (args.sortie / "robots.txt").open("a", encoding="utf-8") as robots:
            robots.write(f"\nSitemap: {url}sitemap.xml\n")
        (args.sortie / "sitemap.xml").write_text(build_sitemap(url), encoding="utf-8")
        if has_legal:
            (args.sortie / "mentions-legales.html").write_text(
                (ROOT / "mentions-legales.template.html").read_text(encoding="utf-8").format(
                    url=url, maps_privacy=maps_privacy, **data
                ),
                encoding="utf-8",
            )
        print(f"Dossier de production prêt : {args.sortie.resolve()}")
    else:
        print(f"Dossier d’aperçu (noindex) prêt : {args.sortie.resolve()}")


if __name__ == "__main__":
    main()
