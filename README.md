# Vedette Du Passer — site statique local

<!-- bloc-github:debut -->
> 📦 **Dépôt GitHub de la collection « Vedette_Du_Passer »** — fichiers texte uniquement ; les médias restent sur le site.

- 🌐 **Site en ligne** : <https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Vedette_Du_Passer/index.html>
- 💾 **En local** : copiez le dossier complet (avec les médias) et double-cliquez sur `index.html`.

## 📁 Contenu du dossier

| Dossier | Contenu (premier niveau) |
|---|---|
| racine | HTML : 2 · curseurs : 1 · sous-dossiers (non versionnés) : 4 |
| `assets/` | code : 3 |
| `Mp4/` | HTML : 2 · vidéos : 72 · sous-dossiers (non versionnés) : 1 |
| `musique/` | HTML : 2 · audio : 72 |
| `outils/` | code : 1 |

## 🚫 Ce que ce dépôt GitHub contient (et ne contient pas)

- Seuls les **fichiers texte** (HTML, CSS, JS, JSON, Markdown, TXT, scripts) de la racine et des sous-dossiers directs sont versionnés, 10 Mo maximum par fichier.
- **Ne sont pas versionnés** : images, audio, vidéos, polices, curseurs, PDF et ebooks, archives, exécutables, ainsi que tous les sous-dossiers de 2e niveau et plus.
- Un clone du dépôt ne contient donc pas les médias : la consultation complète se fait en ligne ou avec une copie locale du dossier.
<!-- bloc-github:fin -->


Site web 100 % HTML/CSS/JavaScript (sans framework) qui présente les **72 vidéos** et les **72 morceaux de musique**
du dossier, avec **23 thèmes de couleurs** et un curseur animé unique (`vedette-normal.ani`). Il s'ouvre directement depuis l'explorateur
de fichiers (`file://`) et fonctionne **sans connexion Internet**.

Charte visuelle : « atelier de bougies » : ivoire, rose cire, miel, vert sauge et cuivre doux, avec des coulures de cire,
de petites flammes, une texture papier kraft et des pochettes qui rappellent les sceaux de cire.

---

## 1. Structure du site

```
Vedette_Du_Passer/
├── index.html              ← ACCUEIL (point d'entrée)
├── lecteur.html            ← lecteur de musique (fenêtre indépendante)
├── README.md               ← ce fichier
├── vedette-normal.ani      ← LE curseur du site (seul curseur utilisé)
├── assets/
│   ├── site.css            ← styles communs (23 thèmes, 5 polices, mises en page)
│   ├── site.js             ← comportements communs (thèmes, police, musique, lightbox, curseur)
│   └── vedette-ani.js      ← copie de vedette-normal.ani encodée en base64 (générée automatiquement)
├── Mp4/
│   ├── index.html          ← Vidéos, page 1 (vidéos 1 à 36)
│   ├── page-2.html         ← Vidéos, page 2 (vidéos 37 à 72)
│   ├── miniatures/         ← 72 images d'aperçu générées (une par vidéo)
│   └── *.mp4               ← vidéos
├── musique/
│   ├── index.html          ← Musique, page 1 (morceaux 1 à 36)
│   ├── page-2.html         ← Musique, page 2 (morceaux 37 à 72)
│   └── *.mp3               ← morceaux
└── outils/
    └── generer_site.py     ← script qui régénère tout le site
```

Pagination : au-delà d'environ 50 médias, un dossier est découpé en pages de 36, reliées par
« ‹ Précédent / 1 / 2 / Suivant › » en haut et en bas de chaque galerie.

Chaque page a sa propre mise en page :

| Page | Mise en page |
|------|--------------|
| Accueil | grand titre animé sur dégradé cuivré, coulures de cire, « étagère » de 6 cases de formes différentes (une par étape d'atelier, dont « Thèmes »), bande défilante de miniatures |
| Vidéos I | grille de cartes « bougies pilier », liseré miel |
| Vidéos II | étiquettes kraft légèrement inclinées, une carte sur cinq en grand format |
| Musique I | pochettes rondes façon sceau de cire avec petite flamme |
| Musique II | cartes horizontales, pochette à gauche, liseré sauge |

Aucune page n'est orpheline : barre d'outils (Accueil), fil d'Ariane, pagination et pied de page
(plan du site) relient toutes les pages entre elles.

---

## 2. Ouvrir le site localement

1. Ouvrez le dossier `Vedette_Du_Passer` dans l'Explorateur Windows.
2. Double-cliquez sur **`index.html`** : il s'ouvre dans votre navigateur par défaut.
3. Navigateurs conseillés : Chrome, Edge ou Firefox récents.

Aucun serveur ni installation n'est nécessaire. Gardez la structure des dossiers telle quelle,
car tous les liens sont relatifs.

> **Pop-up :** la première fois que vous cliquez sur **Musique**, le navigateur peut bloquer la fenêtre du lecteur.
> Autorisez les fenêtres pop-up pour ce fichier (icône dans la barre d'adresse), puis cliquez de nouveau.

---

## 3. Fonctionnalités

### Barre d'outils (en haut de chaque page, centrée, sur une seule ligne)

| Bouton | Action |
|--------|--------|
| **♫ Musique** (rectangle multicolore) | ouvre le lecteur dans une **fenêtre indépendante**. Si elle est déjà ouverte, elle passe simplement au premier plan, sans recharger ni couper la musique. |
| **Aa Police** | fait défiler 5 polices : *Calligraphie* (par défaut), Georgia, Palatino, Segoe UI, Courier. Le nom de la police active s'affiche sur le bouton. Choix mémorisé. |
| **⌂ Accueil** | retour à `index.html` (racine). |
| **◐ Thèmes** | ouvre un menu de **23 thèmes** (aperçu en pastilles de couleur) : choix appliqué tout de suite, mémorisé (`localStorage`) et suivi par toutes les pages et le lecteur. **Échap** ou clic à l'extérieur pour fermer. |

Au-dessus de la barre se trouve le **menu des réseaux sociaux** (Pinterest, Flickr, Tumblr, X, YouTube), centré lui aussi.
Quand Internet est disponible, le script distant `menu.js` ajoute en plus le menu général du site de Pascal
(Accueil, Menu Rapide, Aléatoire…), centré et replié sur plusieurs lignes si l'écran est étroit.

### Lecteur de musique (`lecteur.html`)
- Liste des 72 morceaux avec leur durée, lecture/pause, précédent, suivant, mode aléatoire, bouton ◐ pour choisir le thème.
- Enchaîne automatiquement les morceaux et retient le dernier écouté.
- **Pas de lecture automatique** : rien ne joue tant que vous n'avez pas cliqué.
- Comme il vit dans sa propre fenêtre, la musique **continue pendant que vous changez de page** sur le site.

### Galeries vidéo et musique
- Grille adaptative (CSS Grid `auto-fill`) qui s'ajuste à la largeur de l'écran.
- Sous chaque média : **nom du fichier**, **taille** (Ko/Mo), **dimensions** (largeur × hauteur pour les vidéos) et **durée**.
- **Vidéos** : miniature cliquable → visionneuse plein écran avec le lecteur vidéo HTML5.
- **Musique** : lecteur audio HTML5 dans chaque carte ; clic sur la pochette → visionneuse avec grande pochette et lecteur.
- Visionneuse (lightbox) : **Échap** ou clic à l'extérieur pour fermer, flèches **←/→** ou boutons ‹ › pour passer au média précédent/suivant.
- Un seul son à la fois : lancer un média met les autres en pause.

### Les 23 thèmes

| Clairs | Sombres |
|--------|---------|
| Clair (ivoire cire) — thème par défaut | Sombre (cire brûlée) |
| Lavande de Provence | Nuit d'encre |
| Menthe glacée | Forêt profonde |
| Coucher de soleil | Braise |
| Lagon | Abysses |
| Papier journal | Ardoise |
| Barbe à papa | Néon rétro |
| Sable du désert | Chocolat chaud |
| Citron pressé | Terminal vert |
| Givre nordique | Aurore boréale |
| Cerise | Vin de Bourgogne |
| | Minuit doré |

Chaque thème redéfinit le fond, les surfaces, les textes, l'accent, les bordures et le style des contrôles natifs
(lecteurs audio/vidéo clairs ou sombres). Le contraste a été **calculé pour chacun** sur 12 paires texte/fond
(texte, texte secondaire, liens, page active, étiquettes, notifications) : **toutes ≥ 4,5:1** (norme WCAG AA).
Les éléments à couleurs fixes (bouton Musique multicolore, titre de l'accueil, cases colorées) gardent un texte
foncé ou clair adapté, quel que soit le thème.

### Curseur : `vedette-normal.ani`
Toutes les pages (y compris le lecteur) utilisent **uniquement** `vedette-normal.ani`, placé à la racine du site.
- Le CSS le déclare directement (`cursor: url(vedette-normal.ani)`).
- Les navigateurs actuels (Chrome, Edge, Firefox) n'affichent pas les `.ani` en CSS : `assets/site.js` lit donc
  ce même fichier, en décode les 16 images (format Windows 32 bits) et les fait défiler au rythme écrit dans le fichier.
  Le point actif est celui du fichier (centre de l'image).
- Comme `file://` interdit au navigateur de lire un fichier avec `fetch`, le `.ani` est recopié en base64 dans
  `assets/vedette-ani.js`. Pour changer de curseur, remplacez `vedette-normal.ani` puis relancez le script de génération.

---

## 4. Ressources externes

Chaque page charge dans son `<head>` les ressources du site de Pascal hébergées sur `filedn.eu` :
`style.css`, `basedusite.css`, `script.js`, `menu.js`, les favicons et le lien canonique.

- **Hors-ligne**, ces fichiers échouent silencieusement : aucune page ne casse. Le site garde son apparence,
  ses menus centrés et tous ses boutons, car tout ce qui est indispensable est dans `assets/` (local).
- **En ligne**, elles ajoutent les icônes et l'effet d'onde du menu social (`script.js`) et le menu général (`menu.js`).
- La feuille locale `assets/site.css` est chargée **après** les feuilles distantes et verrouille les couleurs importantes
  (texte, fonds, boutons, menus). Une feuille externe ne peut donc pas rendre un texte illisible, quel que soit le thème.
- `script.js` remplace le titre de l'onglet par « … – Le site de Pascal Delfosse - Artiste Contemporain » : c'est voulu par ce script distant.
- Les boutons de la barre réagissent même après que `menu.js` a réécrit l'en-tête (écoute globale des clics).

Contraste vérifié par calcul (WCAG) : tous les textes ont un ratio ≥ 4,5:1, dans les 23 thèmes.

---

## 5. Ajouter des médias / régénérer le site

Après avoir ajouté, renommé ou supprimé des fichiers dans `Mp4/` ou `musique/` (ou créé un nouveau dossier de médias) :

```bash
python outils/generer_site.py
```

Le script (Python 3, `ffprobe`/`ffmpeg` dans le PATH) :
- détecte les dossiers contenant des médias ;
- lit tailles, dimensions et durées ;
- crée les miniatures vidéo manquantes dans `Mp4/miniatures/` ;
- régénère toutes les pages et le lecteur ;
- réencode `vedette-normal.ani` dans `assets/vedette-ani.js`.

> Note : les choix de thème et de police sont gardés par le navigateur. Avec Firefox en `file://`, ils peuvent
> ne pas être partagés entre dossiers ; avec Chrome et Edge, ils le sont.
