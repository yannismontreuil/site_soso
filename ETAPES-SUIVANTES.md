# Étapes restantes pour passer n°1 sur Thiais & maximiser les RDV

Le site est déjà **en ligne, indexable et complet** à l’adresse :
**https://yannismontreuil.github.io/site_soso/**

Tout le socle technique est prêt (5 pages ciblées, portrait et visuel balnéo optimisés AVIF/WebP, données structurées `Physiotherapy` / `Person` / `FAQPage` / `BreadcrumbList`, `sitemap.xml`, `robots.txt`, `llms.txt` pour les IA, déploiement automatique GitHub Pages).

Voici les **seules étapes hors-code** qu’il reste à faire pour transformer le site en machine à rendez-vous — classées par impact décroissant.

---

## Priorité 1 — Google Business Profile / Google Maps (impact le plus fort)

Aujourd’hui, Sophia apparaît 6ᵉ sur « kiné Thiais » et 5ᵉ sur « kiné sport Thiais ». Passer dans le **Top 3 Google Maps** génère le plus gros volume de nouveaux patients.

- [ ] **Relier le site à la fiche Google Maps individuelle de Sophia** (`Place ID : ChIJf7SS26F15kcR6iAfjTH62KQ`) : ajouter l’URL du site dans le champ *Site web* et le lien Doctolib individuel (`https://www.doctolib.fr/masseur-kinesitherapeute/thiais/sophia-montreuil`) dans *Lien de rendez-vous*.
- [ ] **Harmoniser les horaires** : Google Maps affichait 19 h alors que Doctolib affiche **mardi – samedi, 9 h – 20 h**. Les horaires doivent être identiques partout.
- [ ] **Remplir l’onglet « Services » de Google Business Profile** avec les mots-clés exacts : *Rééducation fonctionnelle et post-opératoire*, *Balnéothérapie (rééducation en bassin)*, *Kinésithérapie du sport*, *Mal de dos / lombalgie / sciatique*.
- [ ] **Ajouter 5 à 8 vraies photos sur la fiche Google** : portrait de Sophia, salle de rééducation, bassin de balnéothérapie, entrée exacte à Thiais Village.
- [ ] **Lancer la boucle d’avis patients** (objectif 20–30 avis récents 5★) avec le lien direct :
  `https://search.google.com/local/writereview?placeid=ChIJf7SS26F15kcR6iAfjTH62KQ`
  Répondre à chaque avis en 1–2 phrases naturelles.

---

## Priorité 2 — Déclarer le site à Google, Bing et Apple Plans (10 minutes)

- [ ] **Google Search Console** (https://search.google.com/search-console) :
  - Ajouter la propriété URL `https://yannismontreuil.github.io/site_soso/` (ou `https://sophiamontreuil.fr/` une fois le domaine acheté).
  - Soumettre le sitemap : `sitemap.xml`.
  - Demander l’indexation des 5 pages (`/`, `/reeducation-fonctionnelle/`, `/balneotherapie/`, `/reeducation-sportive/`, `/infos-pratiques/`).
- [ ] **Bing Webmaster Tools** (https://www.bing.com/webmasters) :
  - Importer directement depuis Google Search Console en 1 clic *(c’est ce qui accélère aussi l’indexation dans **ChatGPT Search** et **Copilot**)*.
- [ ] **Apple Business Connect** (https://businessconnect.apple.com/) :
  - Revendiquer la fiche sur Apple Plans (très utilisé sur iPhone) avec le même nom, adresse, téléphone, horaires et site web.

---

## Priorité 3 — Vérifier le tunnel Doctolib sur téléphone (5 minutes)

- [ ] Ouvrir `https://www.doctolib.fr/masseur-kinesitherapeute/thiais/sophia-montreuil` en **navigation privée sur mobile** (comme un nouveau patient).
- [ ] Vérifier que les motifs sont clairs (*Première séance / bilan*, *Balnéothérapie*, *Kinésithérapie du sport*) et que des créneaux sont bien visibles pour les nouveaux patients (notamment en soirée 18 h–20 h et le samedi).
- [ ] Si Doctolib propose un champ « Site internet », y ajouter l’URL du site.

---

## Priorité 4 — Passer sur un vrai nom de domaine `.fr` (recommandé pour le SEO long terme)

L’URL GitHub Pages (`yannismontreuil.github.io/site_soso/`) fonctionne immédiatement et gratuitement, mais un domaine propre comme **`sophiamontreuil.fr`** (~10 €/an) inspire encore plus confiance et renforce le référencement.

- [ ] Réserver **`sophiamontreuil.fr`** (OVHcloud, Gandi ou Cloudflare Registrar) au nom de Sophia.
- [ ] Dans GitHub : **Settings → Pages → Custom domain** → saisir `sophiamontreuil.fr` et cocher **Enforce HTTPS**.
- [ ] Compléter `publication.json` (SIRET, numéro d’Ordre, hébergeur, honoraires/accessibilité si souhaité — le RPPS `10112298491` est déjà rempli) pour générer les **mentions légales** complètes.

---

## Optionnel — Activer la note Google Maps en temps réel (live)

Aujourd’hui le site affiche `5,0 ★★★★★ Google Maps ↗` (cliquable vers la fiche). Pour que la note et le nombre exact d’avis se mettent à jour automatiquement en direct :

- [ ] Créer une clé navigateur dans Google Cloud Console (**Maps JavaScript API** + **Places API New** activées, restreinte au domaine du site — gratuit dans le quota mensuel Google Maps).
- [ ] Dans GitHub : **Settings → Secrets and variables → Actions → New repository secret** → Nom : `GOOGLE_MAPS_BROWSER_KEY`, Valeur : la clé.
- [ ] Relancer le workflow dans l’onglet **Actions**.

---

## Optionnel — Remplacer le visuel d’illustration balnéo

- [ ] Dès que Sophia dispose d’une vraie photo lumineuse du bassin de Thiais Village, remplacer `site/assets/balneo-thiais.webp` (et `.avif`) et retirer la mention « Illustration » dans `site/balneotherapie/index.html` (guide pas-à-pas dans [MODIFIER-LE-SITE.md](MODIFIER-LE-SITE.md)).
- [ ] Confirmer avec Sophia qu’elle autorise la diffusion de son portrait actuel sur le site public.
