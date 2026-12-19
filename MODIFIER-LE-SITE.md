# Modifier le site facilement (sans savoir coder)

Le site se met à jour **tout seul en 30 secondes** dès qu’une modification est enregistrée sur GitHub. Vous n’avez besoin d’installer aucun logiciel : tout se fait directement depuis votre navigateur.

---

## Comment modifier un texte (en 4 clics)

1. Ouvrez le fichier correspondant dans le tableau ci-dessous.
2. Cliquez sur l’icône **crayon ✏️** (*Edit this file*) en haut à droite.
3. Modifiez uniquement le **texte en français** (ne touchez pas aux mots entre `<...>`).
4. Cliquez sur le bouton vert **Commit changes…** puis confirmez.  
   → Le site public se met à jour automatiquement en ~30 secondes.

---

## Quel fichier modifier selon ce que vous voulez changer ?

| Ce que vous voulez modifier | Fichier à ouvrir sur GitHub |
|---|---|
| **Page d’accueil** (titre, présentation, horaires, téléphone, parcours, accès, FAQ) | [`site/index.html`](site/index.html) |
| **Page Rééducation fonctionnelle** (dos, cheville, cancer du sein, abdo, respiratoire) | [`site/reeducation-fonctionnelle/index.html`](site/reeducation-fonctionnelle/index.html) |
| **Page Balnéothérapie** (rééducation en eau chaude, affaires à prévoir) | [`site/balneotherapie/index.html`](site/balneotherapie/index.html) |
| **Page Kiné du sport & performance** (reprise du sport, blessures, condition physique) | [`site/reeducation-sportive/index.html`](site/reeducation-sportive/index.html) |
| **Page Infos pratiques** (ordonnance, remboursement, trajets) | [`site/infos-pratiques/index.html`](site/infos-pratiques/index.html) |
| **Fiche résumée pour les IA** (ChatGPT, Claude, Perplexity) | [`site/llms.txt`](site/llms.txt) |
| **Couleurs du site** (fond crème, vert foncé) | [`site/assets/site.css`](site/assets/site.css) (lignes 19 à 27) |

---

## Exemples rapides dans `site/index.html`

Pour retrouver rapidement une info dans `site/index.html`, appuyez sur **`Ctrl + F`** (ou **`Cmd + F`** sur Mac) et cherchez :

- **Horaires** → cherchez `9 h – 20 h` *(pensez aussi à mettre à jour la même info dans `site/infos-pratiques/index.html` et `site/llms.txt`)*
- **Téléphone** → cherchez `07 56 86 83 53`
- **Mon parcours** → cherchez `<!-- PARCOURS -->`
- **Questions fréquentes (FAQ)** → cherchez `<!-- FAQ -->`
- **Note Google affichée par défaut** → cherchez `rating-score`

---

## Changer la photo de Sophia

1. Allez dans le dossier [`site/assets/`](site/assets/).
2. Cliquez sur **Add file → Upload files**.
3. Glissez votre nouvelle photo nommée exactement **`sophia-montreuil.webp`** (et idéalement `sophia-montreuil.avif`, ou supprimez simplement les lignes `<source type="image/avif" ...>` dans `site/index.html` si vous utilisez uniquement un `.webp` ou `.jpg`).
4. Cliquez sur **Commit changes**.

---

## Activer la note Google Maps en direct (automatique)

Une fois que vous avez une clé navigateur Google Maps (*Maps JavaScript API* + *Places API New*) :

1. Dans ce dépôt GitHub, ouvrez **Settings → Secrets and variables → Actions**.
2. Cliquez sur **New repository secret**.
3. Nom : `GOOGLE_MAPS_BROWSER_KEY` · Valeur : votre clé Google Maps.
4. Relancez un déploiement dans l’onglet **Actions → Déployer sur GitHub Pages → Run workflow**.

---

## Connecter plus tard un nom de domaine (ex. `sophiamontreuil.fr`)

1. Chez votre registrar (OVH, Gandi, Cloudflare…), pointez le domaine vers GitHub Pages.
2. Dans GitHub : **Settings → Pages → Custom domain**, entrez `sophiamontreuil.fr` et cochez **Enforce HTTPS**.
3. Le site générera automatiquement le `sitemap.xml`, les liens canoniques et `llms.txt` avec votre nouveau domaine.
