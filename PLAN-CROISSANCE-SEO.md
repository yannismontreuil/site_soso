# Plan de croissance SEO local & acquisition patients — Sophia Montreuil

Le site technique est prêt (5 pages ciblées, données structurées `Physiotherapy` + `Person` + `FAQPage` + `BreadcrumbList`, `llms.txt` pour les IA, `robots.txt`, `sitemap.xml`, `_headers` de cache/sécurité, score mobile optimisé).

Pour **passer en tête sur Google / Google Maps** (actuellement 6ᵉ sur « kiné Thiais » et 5ᵉ sur « kiné sport Thiais ») et maximiser les rendez-vous Doctolib, voici le plan d’action concret par ordre d’impact.

---

## 1. Mettre le site en ligne gratuitement en 5 minutes

### Option A — Aperçu immédiat (sans attendre le domaine `.fr` ni le SIRET)
```bash
python publier.py --apercu https://sophia-kine.pages.dev site-apercu
```
Glisser-déposer le dossier `site-apercu/` dans **Cloudflare Pages** (gratuit, CDN mondial, HTTPS automatique, supporte `site/_headers` et `site/404.html`).

### Option B — Mise en ligne définitive (`sophiamontreuil.fr`)
1. Réserver **`sophiamontreuil.fr`** (OVHcloud, Gandi ou Cloudflare Registrar, ~8–12 €/an) sur un compte appartenant à Sophia.
2. Compléter `publication.json` à partir de `publication.exemple.json`.
3. Générer le dossier public :
   ```bash
   python publier.py publication.json site-public
   ```
4. Déployer `site-public/` sur **Cloudflare Pages** (ou Netlify) et connecter `sophiamontreuil.fr` en HTTPS.
5. Lancer la vérification automatisée :
   ```bash
   python verifier_publication.py https://sophiamontreuil.fr/
   ```

---

## 2. Passer dans le Top 3 Google Maps (« Local Pack ») — Le levier n°1

La majorité des patients qui cherchent « kiné Thiais » ou « kiné sport Thiais » cliquent sur les **3 premiers résultats Google Maps** avant même de descendre vers les sites web.

### Actions immédiates sur la fiche Google Business Profile de Sophia
- **Vérifier l’accès propriétaire** à la fiche individuelle (`Place ID : ChIJf7SS26F15kcR6iAfjTH62KQ`), distincte de celle du centre partagé.
- **Harmoniser les horaires** : Google Maps affichait une fermeture à 19 h alors que Doctolib affiche **mardi–samedi 9 h–20 h**. Les horaires doivent être strictement identiques partout (Google Maps, Doctolib, site).
- **Ajouter le site web** : renseigner `https://sophiamontreuil.fr/` et, dans le champ « Lien de rendez-vous », l’URL directe `https://www.doctolib.fr/masseur-kinesitherapeute/thiais/sophia-montreuil`.
- **Catégories Google** :
  - Catégorie principale : `Kinésithérapeute`
  - Catégories secondaires pertinentes : `Centre de rééducation` (si applicable au cabinet), `Kinésithérapeute du sport` (si proposé par Google).
- **Renseigner les « Services » dans Google Business Profile** (mots-clés exacts) :
  - Rééducation fonctionnelle et post-opératoire
  - Balnéothérapie / Rééducation en bassin
  - Rééducation sportive (entorse, LCA, tendinite, reprise course & tennis)
  - Rééducation du dos (lombalgie, cervicalgie, sciatique)
  - Rééducation respiratoire et abdominale
- **Ajouter 5 à 8 vraies photos** dès que possible : portrait chaleureux de Sophia, salle de rééducation, bassin de balnéothérapie, façade/entrée exacte à Thiais Village (rassure énormément les nouveaux patients).

---

## 3. Mettre en place une boucle d’avis Google naturelle

Les deux facteurs qui font grimper une fiche Google Maps de la 6ᵉ place au Top 3 sont : **la régularité des nouveaux avis** et **les mots employés par les patients dans leurs avis**.

- **Lien direct pour laisser un avis** (à transformer en QR code au cabinet ou à envoyer en fin de suivi) :
  ```
  https://search.google.com/local/writereview?placeid=ChIJf7SS26F15kcR6iAfjTH62KQ
  ```
- **Message court à envoyer aux patients satisfaits en fin de prise en charge** :
  > « Bonjour [Prénom], merci pour votre confiance pendant votre rééducation. Si vous avez 30 secondes, un petit avis sur Google aide beaucoup d’autres patients de Thiais à trouver le cabinet : [lien] — Sophia »
- **Répondre à chaque avis Google** en 2 phrases personnalisées et naturelles (ex. « Merci beaucoup pour votre retour, ravie que la reprise de la course se passe bien ! »). Google valorise les fiches actives.
- **Objectif réaliste** : viser **20 à 30 avis récents 5★** dans les 3–6 premiers mois. C’est souvent suffisant pour verrouiller le Top 3 local sur Thiais.

---

## 4. Indexation rapide Google, Bing et moteurs IA

Dès le jour de la mise en ligne sur `sophiamontreuil.fr` :
1. **Google Search Console** : ajouter la propriété, soumettre `https://sophiamontreuil.fr/sitemap.xml` et demander l’indexation des 5 URLs (`/`, `/reeducation-fonctionnelle/`, `/balneotherapie/`, `/reeducation-sportive/`, `/infos-pratiques/`).
2. **Bing Webmaster Tools** : importer directement depuis Google Search Console en 1 clic (alimente aussi **ChatGPT Search** et **Copilot**).
3. **Cohérence NAP (Nom / Adresse / Téléphone)** sur les annuaires de confiance :
   - Doctolib (ajouter le lien du site si l’option est disponible)
   - Annuaire Santé / Ameli
   - PagesJaunes / Mappy / Apple Business Connect (Plans sur iPhone — très utilisé sur mobile !)
   - Toujours utiliser exactement : `Sophia Montreuil` · `3 rue de la Résistance, 94320 Thiais` · `07 56 86 83 53`.

---

## 5. Audit conversion Doctolib (le point qui transforme les visites en patients)

Avoir 500 visiteurs/mois ne sert à rien si l’agenda Doctolib bloque un nouveau patient :
1. Ouvrir `https://www.doctolib.fr/masseur-kinesitherapeute/thiais/sophia-montreuil` en navigation privée sur téléphone.
2. Vérifier que les motifs sont limpides pour un patient qui ne connaît pas le jargon médical :
   - « Première séance de kinésithérapie (bilan) »
   - « Première séance — Balnéothérapie »
   - « Première séance — Kinésithérapie du sport »
   - « Séance de suivi »
3. Vérifier que les **nouveaux patients** voient bien des créneaux ouverts (notamment le soir 18 h–20 h et le samedi, qui sont les créneaux les plus demandés).

---

## 6. Routine de suivi (10 minutes par mois)

| Indicateur | Où regarder | Décision |
|---|---|---|
| Requêtes & clics organiques | Google Search Console | Renforcer les titres/FAQ sur les requêtes en position 4–10 |
| Appels, itinéraires & clics site | Google Business Profile | Suivre la montée dans le Top 3 sur « kiné Thiais » et « kiné sport Thiais » |
| Nouveaux patients / mois | Doctolib | Comparer avec le nombre de créneaux ouverts |
| Citations IA | Tester 1 fois/mois sur ChatGPT, Claude, Perplexity : *« Bon kiné balnéo ou sport à Thiais »* | Vérifier que Sophia et son lien Doctolib remontent bien |
