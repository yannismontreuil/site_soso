# Sophia Montreuil · Vitrine du cabinet à Thiais

> **Vous voulez modifier un texte, un horaire ou une photo sans savoir coder ?**  
> Suivez le guide simple pas-à-pas : **[MODIFIER-LE-SITE.md](MODIFIER-LE-SITE.md)**

## Ouvrir la prévisualisation

```bash
python -m http.server 8765 --bind 127.0.0.1 --directory site
```

Ouvrir http://127.0.0.1:8765/. La prévisualisation porte une balise `noindex`. Le CV fourni, le dossier d’étude et les modèles de publication se trouvent hors du dossier servi.

[Prévisualiser la page rééducation fonctionnelle](http://127.0.0.1:8765/reeducation-fonctionnelle/) · [Prévisualiser la page balnéothérapie](http://127.0.0.1:8765/balneotherapie/) · [Prévisualiser la page rééducation sportive](http://127.0.0.1:8765/reeducation-sportive/) · [Prévisualiser les infos pratiques](http://127.0.0.1:8765/infos-pratiques/)

[Plan de croissance SEO local & Google Maps](PLAN-CROISSANCE-SEO.md) · [Étude locale et plan de rendez-vous](ETUDE-LOCALE.md)

## Partager un aperçu en ligne (sans infos légales)

Pour déployer immédiatement une version d’aperçu (`noindex`) sur Cloudflare Pages, Netlify, Vercel ou GitHub Pages sans attendre le domaine final ni le SIRET :

```bash
python publier.py --apercu https://votre-apercu.pages.dev site-apercu
```

[Étude locale et plan de rendez-vous](ETUDE-LOCALE.md)

## Préparer la publication

Domaine recommandé : `sophiamontreuil.fr`. Lors de la consultation du registre AFNIC le 19 décembre 2026, aucune inscription n’était renvoyée pour ce nom. La disponibilité est à confirmer lors de la réservation et Sophia doit pouvoir gérer le domaine. [Registre AFNIC](https://rdap.nic.fr/domain/sophiamontreuil.fr)

1. Copier `publication.exemple.json` vers `publication.json`. Le RPPS est renseigné d’après l’Annuaire Santé. Confirmer avec Sophia l’identité et le SIRET de l’éditeur du site, le numéro d’inscription à l’Ordre, les honoraires, les modes de paiement et l’accessibilité du cabinet. Pour l’hébergeur, renseigner la raison sociale, l’adresse et le téléphone. Si le siège de l’éditeur diffère de l’adresse du cabinet, l’indiquer dans les mentions légales. Valider aussi les horaires et les motifs proposés sur Doctolib.
2. Exécuter `python publier.py publication.json site-public`. Publier le contenu de `site-public/` à la racine du domaine HTTPS déclaré. Le script génère les mentions légales, le sitemap, l’URL canonique et les métadonnées de partage à partir de ce domaine. Lors d’une mise à jour, générer un nouveau dossier.
3. Exécuter `python verifier_publication.py https://sophiamontreuil.fr/` avec le domaine retenu. Le contrôle vérifie les URL publiques, les directives d’indexation, le sitemap et le lien Doctolib, en simulant les identifiants de quatre robots de recherche. Si l’hébergeur ou le CDN filtre aussi par IP, vérifier ses journaux ou utiliser l’outil d’inspection de Google et Bing.
4. Soumettre `sitemap.xml` dans Google Search Console et Bing Webmaster Tools. Vérifier l’indexation de l’URL canonique. Ajouter le site aux fiches vérifiées de Sophia lorsque l’interface et le titulaire de la fiche le permettent. Faire valider les mentions légales selon le statut de l’éditeur et la configuration réelle de l’hébergement.
5. Depuis un téléphone sans session Doctolib ouverte, suivre « Réserver sur Doctolib » jusqu’au choix du motif. Vérifier qu’un nouveau patient peut voir les bons motifs et des créneaux, puis quitter le parcours. La fiche de Sophia répondait au test technique, puis Doctolib a renvoyé un HTTP 429 au chargement automatisé de l’agenda.

La photo de bassin est une illustration créditée dans le pied de page de l’accueil et de la page balnéothérapie. Lors du remplacement, produire les versions AVIF et WebP en 480 et 800 pixels, ajuster le texte alternatif et le crédit, mettre à jour l’image de partage `site/assets/partage.jpg` (1200 × 630) et régénérer le dossier public. Si le nouvel hébergement ajoute une mesure d’audience ou conserve des journaux, adapter les mentions à sa configuration réelle.

Sur l’accueil, la mesure locale est passée de 363 à 192 ko transférés. Le LCP médian est passé de 2,05 à 1,19 s sur cinq chargements Chrome avec cache désactivé, écran de 390 px à densité 2, réseau simulé à 1,6 Mbit/s et 120 ms de latence, et processeur ralenti quatre fois. Le composant Google Maps était désactivé pendant ce test. Les vitesses réellement observées dépendront de l’hébergement et des appareils utilisés.

## Activer la note Google Maps en direct

1. Dans le projet Google Cloud de Sophia, activer la facturation, **Maps JavaScript API** et **Places UI Kit API**. Créer une clé **navigateur**, la limiter au domaine public avec les restrictions de sites web et la limiter à ces deux API. Fixer un quota et une alerte de budget adaptés. [Configuration Places UI Kit](https://developers.google.com/maps/documentation/javascript/places-ui-kit/get-started)
2. Fournir la clé comme variable `GOOGLE_MAPS_BROWSER_KEY` à la commande `python publier.py publication.json site-public`. Cette clé est destinée au navigateur et figure dans le HTML généré. Utiliser uniquement la clé restreinte.
3. Vérifier depuis le domaine public que la note et le nombre d’avis se chargent sous la réservation. Google fournit ces valeurs lors de l’affichage du composant. Sans clé, sans JavaScript ou en cas d’échec de chargement, le lien ouvre directement les avis de Sophia sur Google Maps.
