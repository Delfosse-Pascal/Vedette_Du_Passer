/* Vedette Du Passer — comportements communs (thèmes, police, musique, lightbox, curseur vedette-normal.ani).
   Tout passe par délégation sur document : menu.js (externe) réécrit le <header> via innerHTML,
   ce qui détruirait des écouteurs posés directement sur les boutons. */
(function () {
  'use strict';
  var R = document.documentElement;
  var racine = R.getAttribute('data-racine') || '';
  var POLICES = ['Calligraphie', 'Georgia', 'Palatino', 'Segoe UI', 'Machine à écrire'];

  function lsG(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lsS(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  var toastEl, toastT;
  function toast(msg) {
    if (!toastEl) { toastEl = document.createElement('div'); toastEl.className = 'toast'; toastEl.setAttribute('role', 'status'); document.body.appendChild(toastEl); }
    toastEl.textContent = msg; toastEl.classList.add('vu');
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove('vu'); }, 1800);
  }

  /* ---------- musique : fenêtre indépendante, jamais rechargée si déjà ouverte ---------- */
  function ouvrirLecteur() {
    var url = new URL(racine + 'lecteur.html', location.href).href;
    var w = window.open('', 'vdpLecteur', 'width=440,height=680,menubar=no,toolbar=no,location=no,status=no,resizable=yes,scrollbars=yes');
    if (!w) { toast('Autorisez les fenêtres pop-up pour ouvrir le lecteur.'); return; }
    var vierge;
    try { vierge = w.location.href === 'about:blank'; }
    catch (e) { vierge = Date.now() - (parseInt(lsG('vdp-lecteur-ping'), 10) || 0) > 2500; } // autre origine (file://)
    if (vierge) w.location.href = url;
    w.focus();
  }

  var actions = {
    musique: ouvrirLecteur,
    police: function () {
      var p = ((parseInt(R.getAttribute('data-police'), 10) || 0) + 1) % POLICES.length;
      R.setAttribute('data-police', p); lsS('vdp-police', p); toast('Police : ' + POLICES[p]);
    },
    theme: basculerThemes
  };

  /* ---------- 23 thèmes : menu de pastilles (chaque bouton porte son propre data-theme) ---------- */
  var THEMES = [['clair', 'Clair (ivoire cire)'], ['sombre', 'Sombre (cire brûlée)'], ['lavande', 'Lavande de Provence'],
    ['encre', 'Nuit d’encre'], ['menthe', 'Menthe glacée'], ['foret', 'Forêt profonde'], ['peche', 'Coucher de soleil'],
    ['braise', 'Braise'], ['lagon', 'Lagon'], ['abysses', 'Abysses'], ['journal', 'Papier journal'], ['ardoise', 'Ardoise'],
    ['papa', 'Barbe à papa'], ['neon', 'Néon rétro'], ['sable', 'Sable du désert'], ['chocolat', 'Chocolat chaud'],
    ['citron', 'Citron pressé'], ['terminal', 'Terminal vert'], ['givre', 'Givre nordique'], ['aurore', 'Aurore boréale'],
    ['cerise', 'Cerise'], ['vin', 'Vin de Bourgogne'], ['or', 'Minuit doré']];
  var pop;
  function basculerThemes(el) {
    if (pop && !pop.hidden) { pop.hidden = true; return; }
    if (!pop) {
      pop = document.createElement('div');
      pop.className = 'pop-themes'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Choisir un thème');
      pop.innerHTML = '<p class="pop-titre">Choisissez votre ambiance (' + THEMES.length + ' thèmes)</p><div class="pop-grille">' +
        THEMES.map(function (t) { return '<button type="button" class="pop-choix" data-theme="' + t[0] + '" data-theme-choix="' + t[0] + '"><span class="pastilles" aria-hidden="true"><i></i><i></i><i></i></span>' + t[1] + '</button>'; }).join('') + '</div>';
      document.body.appendChild(pop);
    }
    var cur = R.getAttribute('data-theme');
    [].forEach.call(pop.querySelectorAll('.pop-choix'), function (b) { b.setAttribute('aria-current', b.getAttribute('data-theme-choix') === cur); });
    var r = el.getBoundingClientRect();
    pop.classList.toggle('centre', r.bottom + 8 > innerHeight * 0.45);
    pop.style.top = Math.max(12, r.bottom + 8) + 'px';
    pop.hidden = false;
    (pop.querySelector('[aria-current="true"]') || pop.querySelector('.pop-choix')).focus();
  }
  function appliquerTheme(t) {
    R.setAttribute('data-theme', t); lsS('vdp-theme', t);
    for (var k = 0; k < THEMES.length; k++) if (THEMES[k][0] === t) toast('Thème : ' + THEMES[k][1]);
  }
  // le lecteur et les autres onglets suivent le thème choisi
  addEventListener('storage', function (e) { if (e.key === 'vdp-theme' && e.newValue) R.setAttribute('data-theme', e.newValue); });

  document.addEventListener('click', function (e) {
    if (!e.target.closest) return;
    var c = e.target.closest('[data-theme-choix]');
    if (c) { appliquerTheme(c.getAttribute('data-theme-choix')); pop.hidden = true; return; }
    var b = e.target.closest('[data-action]');
    if (pop && !pop.hidden && !e.target.closest('.pop-themes') && !(b && b.getAttribute('data-action') === 'theme')) pop.hidden = true;
    if (b && actions[b.getAttribute('data-action')]) { e.preventDefault(); actions[b.getAttribute('data-action')](b); return; }
    var l = e.target.closest('[data-lb]');
    if (l) { e.preventDefault(); ouvrirLb(l); }
  });

  // une seule source sonore à la fois sur la page
  document.addEventListener('play', function (e) {
    [].forEach.call(document.querySelectorAll('audio, video'), function (m) { if (m !== e.target) m.pause(); });
  }, true);

  /* ---------- lightbox ---------- */
  var lb, items = [], idx = 0;
  function construireLb() {
    lb = document.createElement('div');
    lb.className = 'lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', 'Visionneuse');
    lb.innerHTML = '<button type="button" class="lb-btn lb-fermer" aria-label="Fermer (Échap)">&#10005;</button>' +
      '<button type="button" class="lb-btn lb-prec" aria-label="Précédent">&#8249;</button>' +
      '<figure class="lb-contenu"></figure>' +
      '<button type="button" class="lb-btn lb-suiv" aria-label="Suivant">&#8250;</button>';
    document.body.appendChild(lb);
    lb.addEventListener('click', function (e) {
      if (e.target === lb) fermerLb();
      else if (e.target.closest('.lb-fermer')) fermerLb();
      else if (e.target.closest('.lb-prec')) afficher(idx - 1);
      else if (e.target.closest('.lb-suiv')) afficher(idx + 1);
    });
  }
  function afficher(i) {
    idx = (i + items.length) % items.length;
    var el = items[idx], c = lb.querySelector('.lb-contenu'), type = el.getAttribute('data-type'), src = el.getAttribute('href');
    var h = '';
    if (type === 'video') {
      h = '<video controls autoplay playsinline preload="metadata"></video>';
    } else if (type === 'audio') {
      h = '<div class="lb-pochette" style="--h:' + (getComputedStyle(el.parentNode).getPropertyValue('--h') || 30) + '"><span>' + el.getAttribute('data-num') + '</span></div><audio controls autoplay></audio>';
    } else {
      h = '<img alt="">';
    }
    c.innerHTML = h + '<figcaption><strong></strong><span></span></figcaption>';
    var m = c.querySelector('video, audio, img');
    m.src = src;
    if (type === 'video' && el.getAttribute('data-poster')) m.poster = el.getAttribute('data-poster');
    if (type === 'image') m.alt = el.getAttribute('data-titre') || '';
    c.querySelector('figcaption strong').textContent = el.getAttribute('data-titre') || '';
    c.querySelector('figcaption span').textContent = (el.getAttribute('data-meta') || '') + '  ·  ' + (idx + 1) + ' / ' + items.length;
  }
  function ouvrirLb(el) {
    if (!lb) construireLb();
    items = [].slice.call(document.querySelectorAll('[data-lb]'));
    lb.classList.add('ouvert'); document.body.classList.add('lb-actif');
    afficher(items.indexOf(el));
    lb.querySelector('.lb-fermer').focus();
  }
  function fermerLb() {
    if (!lb || !lb.classList.contains('ouvert')) return;
    lb.classList.remove('ouvert'); document.body.classList.remove('lb-actif');
    var m = lb.querySelector('video, audio'); if (m) m.pause();
    lb.querySelector('.lb-contenu').innerHTML = '';
    var el = items[idx]; if (el) el.focus();
  }
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && pop && !pop.hidden) { pop.hidden = true; return; }
    if (!lb || !lb.classList.contains('ouvert')) return;
    if (e.key === 'Escape') fermerLb();
    else if (e.key === 'ArrowLeft') afficher(idx - 1);
    else if (e.key === 'ArrowRight') afficher(idx + 1);
  });

  /* ---------- curseur : vedette-normal.ani ----------
     Les navigateurs actuels ignorent les .ani en CSS. On lit donc le fichier lui-même (embarqué en base64
     dans assets/vedette-ani.js, car file:// interdit fetch), on décode ses images et on les fait défiler
     au rythme indiqué dans le fichier. */
  function decoderAni(b64) {
    var bin = atob(b64), u = new Uint8Array(bin.length);
    for (var k = 0; k < bin.length; k++) u[k] = bin.charCodeAt(k);
    var dv = new DataView(u.buffer), images = [], rate = null, seq = null, jif = 6;
    var id = function (o) { return String.fromCharCode(u[o], u[o + 1], u[o + 2], u[o + 3]); };
    var icone = function (d) { // un .cur : on prend l'entrée la plus proche de 32 px
      var n = dv.getUint16(d + 4, true), best = -1, bw = 0;
      for (var i = 0; i < n; i++) { var w = u[d + 6 + 16 * i] || 256; if (best < 0 || Math.abs(w - 32) < Math.abs(bw - 32)) { best = i; bw = w; } }
      var e = d + 6 + 16 * best, hx = dv.getUint16(e + 4, true), hy = dv.getUint16(e + 6, true), p = d + dv.getUint32(e + 12, true);
      if (u[p] === 0x89 && u[p + 1] === 0x50) { // entrée PNG
        var t = ''; for (var q = 0; q < dv.getUint32(e + 8, true); q++) t += String.fromCharCode(u[p + q]);
        return { url: 'data:image/png;base64,' + btoa(t), hx: hx, hy: hy };
      }
      var W = dv.getInt32(p + 4, true), H = dv.getInt32(p + 8, true) / 2, bpp = dv.getUint16(p + 14, true);
      if (bpp !== 32) return null; // shortcut: seuls les .cur 32 bits (cas de vedette-normal.ani) sont décodés
      var cv = document.createElement('canvas'); cv.width = W; cv.height = H;
      var cx = cv.getContext('2d'), img = cx.createImageData(W, H), px = p + dv.getUint32(p, true);
      for (var y = 0; y < H; y++) for (var x = 0; x < W; x++) {
        var s = px + ((H - 1 - y) * W + x) * 4, o = (y * W + x) * 4;
        img.data[o] = u[s + 2]; img.data[o + 1] = u[s + 1]; img.data[o + 2] = u[s]; img.data[o + 3] = u[s + 3];
      }
      cx.putImageData(img, 0, 0);
      return { url: cv.toDataURL('image/png'), hx: hx, hy: hy };
    };
    (function lire(deb, fin) {
      for (var o = deb; o + 8 <= fin;) {
        var c = id(o), n = dv.getUint32(o + 4, true), d = o + 8;
        if (c === 'RIFF' || c === 'LIST') lire(d + 4, d + n);
        else if (c === 'anih') jif = dv.getUint32(d + 28, true) || jif;
        else if (c === 'rate' || c === 'seq ') { var a = []; for (var k2 = 0; k2 < n / 4; k2++) a.push(dv.getUint32(d + 4 * k2, true)); if (c === 'rate') rate = a; else seq = a; }
        else if (c === 'icon') images.push(icone(d));
        o = d + n + (n & 1);
      }
    })(0, u.length);
    var ordre = seq || images.map(function (_, i) { return i; });
    return ordre.map(function (i, k) { return { img: images[i], jif: rate ? rate[k] : jif }; }).filter(function (f) { return f.img; });
  }
  if (window.VDP_ANI) {
    try {
      var cadres = decoderAni(window.VDP_ANI), regles = cadres.map(function (f) {
        return 'html,html *{cursor:url("' + f.img.url + '") ' + f.img.hx + ' ' + f.img.hy + ',auto!important}';
      });
      var st = document.createElement('style'); st.id = 'vdp-curseur'; document.head.appendChild(st);
      var n0 = 0, tic = function () {
        if (!document.hidden) st.textContent = regles[n0];
        setTimeout(tic, Math.max(30, cadres[n0].jif * 1000 / 60)); // 1 jiffy = 1/60 s
        n0 = (n0 + 1) % cadres.length;
      };
      if (cadres.length) tic();
    } catch (e) { /* fichier illisible : curseur CSS de secours */ }
  }
})();
