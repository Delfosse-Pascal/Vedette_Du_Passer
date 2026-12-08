# -*- coding: utf-8 -*-
"""Génère le site statique « Vedette Du Passer » (HTML/CSS/JS, hors-ligne).

Usage : python outils/generer_site.py   (depuis n'importe où)
Requiert ffprobe/ffmpeg (métadonnées + miniatures vidéo).
"""
import base64, html, json, math, os, re, subprocess
from urllib.parse import quote

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAR_PAGE = 36  # > 50 médias → pagination (72 → 2 pages de 36)
EXT = {'video': ('.mp4', '.webm', '.mov', '.m4v'), 'audio': ('.mp3', '.ogg', '.wav', '.m4a', '.flac'),
       'image': ('.jpg', '.jpeg', '.png', '.gif', '.webp')}


def tri_naturel(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]


def esc(s):
    return html.escape(str(s), quote=True)


def taille(o):
    if o >= 1024 * 1024:
        return f"{o / 1048576:.1f} Mo".replace('.', ',')
    return f"{o / 1024:.0f} Ko"


def duree(s):
    if not s:
        return ''
    s = int(round(float(s)))
    h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"


def sonder(chemin):
    try:
        out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height',
                              '-of', 'json', chemin], capture_output=True, text=True, timeout=60).stdout
        d = json.loads(out or '{}')
    except Exception:
        return {}
    info = {'duree': d.get('format', {}).get('duration')}
    for st in d.get('streams', []):
        if st.get('codec_type') == 'video' and st.get('width'):
            info['l'], info['h'] = st['width'], st['height']
    return info


def miniature(video, sortie, dur):
    if os.path.exists(sortie):
        return True
    t = max(1.0, float(dur or 10) * 0.12)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1',
                        '-vf', 'scale=480:-2', '-q:v', '5', sortie], capture_output=True, timeout=120)
    return r.returncode == 0 and os.path.exists(sortie)


# ---------------------------------------------------------------- gabarits
EXTERNES = '''<link rel="canonical" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.png" type="image/png">
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.ico" type="image/x-icon">
<link rel="stylesheet" type="text/css" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/style.css">
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/script.js"></script>
<script src="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/menu.js" defer></script>
<link rel="stylesheet" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/basedusite.css">'''

SOCIAL = '''<nav class="social-menu" aria-label="Réseaux sociaux">
  <ul>
    <li><a href="https://fr.pinterest.com/pascal509/mes-tableaux-tous-genre/" target="_blank">Pinterest</a></li>
    <li><a href="https://www.flickr.com/photos/delfossepascal" target="_blank">Flickr</a></li>
    <li><a href="https://www.tumblr.com/lestoilesdepascal" target="_blank">Tumblr</a></li>
    <li><a href="https://x.com/PascalDelfossee" target="_blank">X</a></li>
    <li><a href="https://www.youtube.com/c/DelfossePascal" target="_blank">YouTube</a></li>
  </ul>
</nav>'''

# thème + police appliqués avant le rendu (pas de flash)
PRE = ('<script>(function(d){try{var t=localStorage.getItem("vdp-theme")||(matchMedia("(prefers-color-scheme: dark)")'
       '.matches?"sombre":"clair");d.setAttribute("data-theme",t);d.setAttribute("data-police",'
       'localStorage.getItem("vdp-police")||"0")}catch(e){d.setAttribute("data-theme","clair")}})(document.documentElement)</script>')


def page(titre, racine, classe, corps, desc):
    return f'''<!DOCTYPE html>
<html lang="fr" data-racine="{racine}" data-theme="clair" data-police="0">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titre)} – Vedette Du Passer</title>
<meta name="description" content="{esc(desc)}">
{PRE}
{EXTERNES}
<link rel="stylesheet" href="{racine}assets/site.css">
<script src="{racine}assets/vedette-ani.js" defer></script>
<script src="{racine}assets/site.js" defer></script>
</head>
<body class="{classe}">
{SOCIAL}
<header>
  <div class="barre-outils" role="toolbar" aria-label="Barre d'outils">
    <button type="button" class="outil outil-musique" data-action="musique" title="Ouvrir le lecteur dans une fenêtre indépendante">&#9835; Musique</button>
    <button type="button" class="outil outil-police" data-action="police" title="Changer de police (5 au choix)"><span aria-hidden="true">Aa</span></button>
    <a class="outil outil-accueil" href="{racine}index.html" title="Retour à l'accueil">&#8962; Accueil</a>
    <button type="button" class="outil outil-theme" data-action="theme" title="Choisir parmi 23 thèmes">&#9680; Thèmes</button>
  </div>
</header>
<main id="contenu">
{corps}
</main>
<footer class="pied">
  <nav aria-label="Plan du site"><a href="{racine}index.html">Accueil</a> · <a href="{racine}Mp4/index.html">Vidéos</a> · <a href="{racine}Mp4/page-2.html">Vidéos II</a> · <a href="{racine}musique/index.html">Musique</a> · <a href="{racine}musique/page-2.html">Musique II</a></nav>
  <p>Vedette Du Passer — site local, fonctionne hors-ligne.</p>
</footer>
</body>
</html>
'''


def pagination(n, total):
    if total <= 1:
        return ''
    nom = lambda i: 'index.html' if i == 1 else f'page-{i}.html'
    p = ['<nav class="pagination" aria-label="Pages">']
    p.append(f'<a href="{nom(n - 1)}" rel="prev">&lsaquo; Précédent</a>' if n > 1 else '<span class="off" aria-hidden="true">&lsaquo; Précédent</span>')
    for i in range(1, total + 1):
        p.append(f'<a href="{nom(i)}" aria-current="page">{i}</a>' if i == n else f'<a href="{nom(i)}">{i}</a>')
    p.append(f'<a href="{nom(n + 1)}" rel="next">Suivant &rsaquo;</a>' if n < total else '<span class="off" aria-hidden="true">Suivant &rsaquo;</span>')
    return ''.join(p) + '</nav>'


def generer_dossier(nom, type_, fichiers, titre, intro, classes):
    dos = os.path.join(RACINE, nom)
    total = max(1, math.ceil(len(fichiers) / PAR_PAGE))
    pages = []
    for n in range(1, total + 1):
        lot = fichiers[(n - 1) * PAR_PAGE:n * PAR_PAGE]
        cartes = []
        for i, f in enumerate(lot):
            u, t = quote(f['nom']), esc(f['nom'])
            if type_ == 'video':
                meta = ' · '.join(x for x in (taille(f['octets']), f"{f.get('l')} × {f.get('h')}" if f.get('l') else '', duree(f.get('duree'))) if x)
                mini = 'miniatures/' + quote(f['mini']) if f.get('mini') else ''
                img = f'<img src="{mini}" alt="Aperçu de {t}" loading="lazy" width="480" height="270">' if mini else f'<span class="sans-mini">{t}</span>'
                cartes.append(f'''<article class="carte" style="--i:{i}">
  <a class="vignette" href="{u}" data-lb data-type="video" data-poster="{mini}" data-titre="{t}" data-meta="{esc(meta)}" aria-label="Agrandir et lire {t}">{img}<span class="lecture" aria-hidden="true">&#9654;</span></a>
  <div class="infos"><h3>{t}</h3><p>{esc(meta)}</p></div>
</article>''')
            else:
                meta = ' · '.join(x for x in (taille(f['octets']), duree(f.get('duree'))) if x)
                num = re.match(r'\d+', f['nom'])
                num = num.group(0) if num else str(i + 1)
                cartes.append(f'''<article class="carte" style="--i:{i};--h:{(int(num) * 47) % 360}">
  <a class="pochette" href="{u}" data-lb data-type="audio" data-num="{num}" data-titre="{t}" data-meta="{esc(meta)}" aria-label="Agrandir {t}"><span class="num">{num}</span><span class="flamme" aria-hidden="true"></span></a>
  <div class="infos"><h3>{t}</h3><p>{esc(meta)}</p><audio controls preload="none" src="{u}"></audio></div>
</article>''')
        pag = pagination(n, total)
        sous = ' — page {} / {}'.format(n, total) if total > 1 else ''
        corps = f'''<section class="intro">
  <h1>{esc(titre)}<small>{sous}</small></h1>
  {intro}
  <p class="fil"><a href="../index.html">Accueil</a> › <strong>{esc(titre)}</strong> · Voir aussi : <a href="../Mp4/index.html">Vidéos</a> · <a href="../musique/index.html">Musique</a></p>
</section>
{pag}
<section class="grille grille-{type_}" aria-label="{esc(titre)}">
{chr(10).join(cartes)}
</section>
{pag}'''
        fn = 'index.html' if n == 1 else f'page-{n}.html'
        with open(os.path.join(dos, fn), 'w', encoding='utf-8') as fh:
            fh.write(page(f'{titre}{sous}', '../', f'{classes[(n - 1) % len(classes)]} page-media', corps, re.sub(r'<[^>]+>', '', intro)))
        pages.append(f'{nom}/{fn}')
    return pages


def scanner():
    """Dossiers exploitables : contiennent des médias reconnus (hors dossiers techniques)."""
    res = {}
    for d in sorted(os.listdir(RACINE)):
        p = os.path.join(RACINE, d)
        if not os.path.isdir(p) or d in ('assets', 'outils') or d.startswith('.'):
            continue
        fs = sorted((f for f in os.listdir(p) if os.path.isfile(os.path.join(p, f))), key=tri_naturel)
        for type_, exts in EXT.items():
            m = [f for f in fs if f.lower().endswith(exts)]
            if m:
                res.setdefault(d, (type_, m))
    return res


def main():
    produits = []
    dossiers = scanner()
    pistes = []
    for d, (type_, noms) in dossiers.items():
        p = os.path.join(RACINE, d)
        fichiers = []
        if type_ == 'video':
            os.makedirs(os.path.join(p, 'miniatures'), exist_ok=True)
        for f in noms:
            info = sonder(os.path.join(p, f)) if type_ != 'image' else {}
            info.update(nom=f, octets=os.path.getsize(os.path.join(p, f)))
            if type_ == 'video':
                mini = os.path.splitext(f)[0] + '.jpg'
                if miniature(os.path.join(p, f), os.path.join(p, 'miniatures', mini), info.get('duree')):
                    info['mini'] = mini
            fichiers.append(info)
            print(d, f, info.get('duree'), flush=True)
        if type_ == 'video':
            produits += generer_dossier(d, 'video', fichiers, 'Vidéos',
                '<p>Les films de la collection, coulés un à un comme des bougies dans leur moule. Cliquez sur une miniature pour l\'agrandir et la lire ; <kbd>Échap</kbd> ferme la visionneuse, les flèches <kbd>←</kbd> <kbd>→</kbd> passent d\'une vidéo à l\'autre.</p>',
                ('p-videos-1', 'p-videos-2'))
        elif type_ == 'audio':
            produits += generer_dossier(d, 'audio', fichiers, 'Musique',
                '<p>Chaque morceau a sa pochette de cire colorée. Écoutez directement dans la carte, ou utilisez le bouton <strong>Musique</strong> en haut : il ouvre un lecteur indépendant qui continue de jouer pendant que vous naviguez.</p>',
                ('p-musique-1', 'p-musique-2'))
            pistes = [{'t': f['nom'].rsplit('.', 1)[0].replace('_', ' '), 's': f'{d}/' + quote(f['nom']), 'd': duree(f.get('duree'))} for f in fichiers]
    # curseur unique : vedette-normal.ani (racine), embarqué en base64 car file:// interdit fetch()
    ani = os.path.join(RACINE, 'vedette-normal.ani')
    if os.path.exists(ani):
        with open(ani, 'rb') as fh, open(os.path.join(RACINE, 'assets', 'vedette-ani.js'), 'w', encoding='utf-8') as out:
            out.write('/* vedette-normal.ani encodé en base64 (généré par outils/generer_site.py) */\nwindow.VDP_ANI="'
                      + base64.b64encode(fh.read()).decode('ascii') + '";\n')
    # lecteur (fenêtre indépendante)
    with open(os.path.join(RACINE, 'lecteur.html'), 'w', encoding='utf-8') as fh:
        fh.write(LECTEUR.replace('/*PISTES*/[]', json.dumps(pistes, ensure_ascii=False)))
    produits.append('lecteur.html')
    # accueil
    vids = dossiers.get('Mp4', ('', []))[1]
    mini = lambda k: 'Mp4/miniatures/' + quote(os.path.splitext(vids[k])[0] + '.jpg') if len(vids) > k else ''
    accueil = ACCUEIL.format(nv=len(vids), na=len(pistes), m1=mini(0), m2=mini(PAR_PAGE),
                             bande=''.join(f'<a href="Mp4/{"index.html" if k < PAR_PAGE else "page-2.html"}" style="--k:{j}"><img src="{mini(k)}" alt="" loading="lazy"></a>'
                                           for j, k in enumerate(range(0, len(vids), 6))))
    with open(os.path.join(RACINE, 'index.html'), 'w', encoding='utf-8') as fh:
        fh.write(page('Accueil', '', 'p-accueil', accueil, 'Vedette Du Passer : vidéos et musique, à parcourir hors-ligne.'))
    produits.insert(0, 'index.html')
    print('\nGénération terminée :', *produits, sep='\n  ')


ACCUEIL = '''<section class="hero">
  <div class="flammes" aria-hidden="true"><i></i><i></i><i></i></div>
  <h1 class="titre-anime"><span>Vedette</span> <span>Du</span> <span>Passer</span></h1>
  <p class="accroche">Un atelier de cire chaude où l'on coule des images et des sons.</p>
  <svg class="coulures" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0H1200V18C1150 18 1140 52 1120 52S1095 20 1060 20 1010 40 990 40 960 16 900 16 840 58 815 58 790 22 740 22 690 36 670 36 640 14 580 14 530 48 505 48 480 20 430 20 380 44 355 44 330 18 280 18 230 56 205 56 180 22 130 22 80 38 60 38 30 18 0 18Z"/></svg>
</section>
<section class="presentation">
  <p><strong>Vedette Du Passer</strong> rassemble <strong>{nv} vidéos</strong> et <strong>{na} morceaux</strong> à parcourir directement depuis votre ordinateur, même sans connexion. Les pages sont pensées comme les étapes d'un atelier de bougies : on fait fondre, on parfume, on coule, on démoule… puis on range ses créations bien alignées sur l'étagère.</p>
  <p>Ouvrez le <strong>lecteur Musique</strong> pour une ambiance sonore qui continue pendant toute la visite, changez de <strong>police</strong> ou choisissez parmi <strong>23 thèmes</strong> avec la barre en haut de page.</p>
  <p class="cta"><button type="button" class="bouton-musique" data-action="musique">&#9835; Musique</button></p>
</section>
<section class="etagere" aria-label="Rubriques du site">
  <a class="case case-a" href="Mp4/index.html"><span class="etape">Étape 1 · Couler</span><img src="{m1}" alt="" loading="lazy"><strong>Vidéos I</strong><em>vidéos 1 à 36</em></a>
  <a class="case case-b" href="musique/index.html"><span class="etape">Étape 2 · Parfumer</span><span class="sceau" aria-hidden="true">&#9835;</span><strong>Musique I</strong><em>morceaux 1 à 36</em></a>
  <button type="button" class="case case-c" data-action="theme"><span class="etape">Étape 3 · Teinter</span><span class="sceau sceau-theme" aria-hidden="true">&#9680;</span><strong>Thèmes</strong><em>23 ambiances au choix</em></button>
  <a class="case case-d" href="Mp4/page-2.html"><span class="etape">Étape 4 · Démouler</span><img src="{m2}" alt="" loading="lazy"><strong>Vidéos II</strong><em>vidéos 37 à 72</em></a>
  <a class="case case-e" href="musique/page-2.html"><span class="etape">Étape 5 · Couper</span><span class="sceau" aria-hidden="true">&#9834;</span><strong>Musique II</strong><em>morceaux 37 à 72</em></a>
  <button type="button" class="case case-f" data-action="musique"><span class="etape">Étape 6 · Savourer</span><span class="sceau" aria-hidden="true">&#9654;</span><strong>Lecteur</strong><em>fenêtre indépendante</em></button>
</section>
<section class="bande" aria-label="Quelques images">
  <h2>Copeaux de pellicule</h2>
  <div class="bande-defile">{bande}</div>
</section>'''

LECTEUR = '''<!DOCTYPE html>
<html lang="fr" data-theme="clair" data-police="0" data-lecteur="1">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lecteur – Vedette Du Passer</title>
''' + PRE + '''
<link rel="icon" href="https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/Site_Web/favicondepascal.png" type="image/png">
<link rel="stylesheet" href="assets/site.css">
<script src="assets/vedette-ani.js" defer></script>
<script src="assets/site.js" defer></script>
</head>
<body class="p-lecteur">
<main class="lecteur">
  <h1>&#9835; Lecteur</h1>
  <p class="lec-titre" id="titre">Choisissez un morceau</p>
  <audio id="audio" controls preload="none"></audio>
  <div class="lec-btns">
    <button type="button" id="prec" title="Précédent">&#9198;</button>
    <button type="button" id="lire" title="Lecture / pause">&#9654;</button>
    <button type="button" id="suiv" title="Suivant">&#9197;</button>
    <button type="button" id="alea" aria-pressed="false" title="Aléatoire">&#8644;</button>
    <button type="button" id="theme" data-action="theme" title="Choisir un thème">&#9680;</button>
  </div>
  <p class="lec-aide">Laissez cette fenêtre ouverte : la musique continue pendant que vous naviguez sur le site.</p>
  <ol id="liste" class="lec-liste"></ol>
</main>
<script>
(function(){
  var P = /*PISTES*/[], a = document.getElementById('audio'), liste = document.getElementById('liste');
  var i = 0, alea = false;
  function lsG(k){try{return localStorage.getItem(k)}catch(e){return null}}
  function lsS(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  P.forEach(function(p, k){
    var li = document.createElement('li'), b = document.createElement('button');
    b.type = 'button'; b.textContent = p.t + (p.d ? '  ·  ' + p.d : '');
    b.onclick = function(){ charger(k, true); };
    li.appendChild(b); liste.appendChild(li);
  });
  function charger(k, jouer){
    if (!P.length) return;
    i = (k + P.length) % P.length;
    a.src = P[i].s; document.getElementById('titre').textContent = P[i].t;
    [].forEach.call(liste.children, function(li, n){ li.classList.toggle('actif', n === i); });
    liste.children[i].scrollIntoView({block:'nearest'});
    lsS('vdp-piste', i);
    if (jouer) a.play().catch(function(){});
  }
  function suivant(){ charger(alea ? Math.floor(Math.random() * P.length) : i + 1, true); }
  document.getElementById('prec').onclick = function(){ charger(i - 1, true); };
  document.getElementById('suiv').onclick = suivant;
  document.getElementById('lire').onclick = function(){ if (!a.src) charger(i, true); else if (a.paused) a.play(); else a.pause(); };
  document.getElementById('alea').onclick = function(){ alea = !alea; this.setAttribute('aria-pressed', alea); };
  a.addEventListener('ended', suivant);
  a.addEventListener('play', function(){ document.getElementById('lire').innerHTML = '&#10074;&#10074;'; });
  a.addEventListener('pause', function(){ document.getElementById('lire').innerHTML = '&#9654;'; });
  // pas de lecture automatique : on se replace sur la dernière piste sans jouer
  charger(parseInt(lsG('vdp-piste'), 10) || 0, false);
  // signal de présence : les pages savent que le lecteur est déjà ouvert
  setInterval(function(){ lsS('vdp-lecteur-ping', Date.now()); }, 1000);
})();
</script>
</body>
</html>
'''

if __name__ == '__main__':
    main()
