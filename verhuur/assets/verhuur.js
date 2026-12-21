/* UNITE AV – verhuurcatalogus. Geen externe scripts, geen cookies, geen tracking. */
(() => {
  'use strict';
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Menu op de telefoon */
  const btn = document.getElementById('menuBtn');
  const list = document.getElementById('menuList');
  if (btn && list) {
    btn.addEventListener('click', () => {
      const open = list.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
    list.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      list.classList.remove('open'); btn.setAttribute('aria-expanded', 'false');
    }));
  }

  /* Spotlicht in de vitrine volgt de muis */
  const v = document.querySelector('.vitrine');
  if (v && !reduce && window.matchMedia('(pointer: fine)').matches) {
    v.addEventListener('pointermove', e => {
      const r = v.getBoundingClientRect();
      v.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100).toFixed(1) + '%');
      v.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100).toFixed(1) + '%');
    });
  }

  /* Vaste knop onderaan op de telefoon: pas tonen als de knoppen bovenaan uit beeld zijn,
     en weer verbergen bij het offerteformulier */
  const bar = document.querySelector('.mbar');
  const cta = document.querySelector('.p-info .cta');
  const offer = document.getElementById('offerte');
  if (bar && cta && offer && 'IntersectionObserver' in window) {
    let ctaVisible = true, offerVisible = false;
    const upd = () => bar.classList.toggle('show', !ctaVisible && !offerVisible);
    new IntersectionObserver(([e]) => { ctaVisible = e.isIntersecting || e.boundingClientRect.top > 0; upd(); }).observe(cta);
    new IntersectionObserver(([e]) => { offerVisible = e.isIntersecting; upd(); }, { threshold: 0.15 }).observe(offer);
  }

  /* Overzicht: filter per categorie (werkt ook met #licht, #geluid enz. in de link) */
  const items = [...document.querySelectorAll('.catalog .item')];
  const fbtns = [...document.querySelectorAll('.filters .f')];
  const status = document.getElementById('fstatus');
  const setFilter = (f, push) => {
    if (!fbtns.some(b => b.dataset.f === f)) f = 'alles';
    fbtns.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.f === f)));
    let n = 0;
    items.forEach(it => {
      const show = f === 'alles' || it.dataset.cat === f;
      it.hidden = !show;
      if (show) { n++; it.classList.remove('in'); void it.offsetWidth; it.classList.add('in'); }
    });
    if (status) status.textContent = n + ' producten';
    if (push) history.replaceState(null, '', f === 'alles' ? location.pathname : '#' + f);
  };
  if (fbtns.length) {
    fbtns.forEach(b => b.addEventListener('click', () => setFilter(b.dataset.f, true)));
    setFilter(location.hash.slice(1), false);
    if (fbtns.some(b => b.dataset.f === location.hash.slice(1))) {
      const fl = document.querySelector('.filters');
      window.scrollTo({ top: fl.getBoundingClientRect().top + window.scrollY - 90, behavior: 'auto' });
    }
    window.addEventListener('hashchange', () => setFilter(location.hash.slice(1), false));
  }

  /* Overzicht: "Op mijn lijst". Alleen in het geheugen van deze pagina, niets wordt opgeslagen. */
  const picked = new Map();
  const listEl = document.getElementById('myList');
  const listBtn = document.getElementById('listBtn');
  const listN = document.getElementById('listN');
  const renderList = () => {
    if (!listEl) return;
    listEl.replaceChildren();
    if (!picked.size) {
      const li = document.createElement('li'); li.className = 'empty'; li.textContent = 'Nog niets op je lijst.'; listEl.append(li);
    }
    picked.forEach(v => {
      const li = document.createElement('li');
      const img = document.createElement('img'); img.src = v.img; img.alt = ''; img.width = 40; img.height = 40;
      const t = document.createElement('span'); t.textContent = v.name;
      const s = document.createElement('small'); s.textContent = v.art;
      li.append(img, t, s); listEl.append(li);
    });
    if (listBtn) {
      listBtn.hidden = !picked.size;
      listN.textContent = picked.size;
      listBtn.classList.remove('bump'); void listBtn.offsetWidth; listBtn.classList.add('bump');
    }
  };
  document.querySelectorAll('.item .add').forEach(b => b.addEventListener('click', () => {
    const it = b.closest('.item'); const key = it.dataset.name;
    if (picked.has(key)) picked.delete(key);
    else picked.set(key, { name: it.dataset.name, art: it.dataset.art, img: it.querySelector('img').getAttribute('src') });
    const on = picked.has(key);
    b.setAttribute('aria-pressed', String(on));
    b.querySelector('.lbl').textContent = on ? 'Op je lijst' : 'Op mijn lijst';
    renderList();
  }));

  /* Offerteformulier: opent het mailprogramma, met het product of je lijst al ingevuld.
     Er wordt niets naar een server gestuurd. */
  const form = document.getElementById('quoteForm');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const f = new FormData(form);
      const clean = s => String(s || '').replace(/[\r\n]+/g, ' ').trim().slice(0, 200);
      const datum = f.get('datum') ? new Date(f.get('datum')).toLocaleDateString('nl-NL') : '';
      let lines, subject;
      if (form.dataset.list) {
        const list = [...picked.values()].map(v => '- ' + clean(v.name) + ' (' + clean(v.art) + ')');
        lines = ['Mijn lijst:', ...(list.length ? list : ['- nog niets gekozen'])];
        subject = 'Offerteaanvraag huur' + (datum ? ' op ' + datum : '');
      } else {
        const product = clean(form.dataset.product);
        lines = ['Product: ' + product + ' (' + clean(form.dataset.art) + ')', 'Aantal: ' + clean(f.get('aantal'))];
        subject = 'Offerteaanvraag huur: ' + product + (datum ? ' op ' + datum : '');
      }
      const body = [...lines,
        'Datum: ' + datum,
        'Naam: ' + clean(f.get('naam')),
        'Telefoon: ' + clean(f.get('telefoon')),
        'Plaats en soort event: ' + clean(f.get('plaats')),
        '',
        String(f.get('bericht') || '').slice(0, 2000)
      ].join('\n');
      window.location.href = 'mailto:info@uniteav.nl?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    });
  }

  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

/* Foto's nooit inzoomen: hele foto tonen. Galerij in rijen van 3, elke foto in zijn eigen verhouding, rijen even hoog. */
(function () {
  document.querySelectorAll('.d-photo img').forEach(function (img) {
    var fig = img.parentNode;
    function zet() {
      if (!img.naturalWidth) return;
      fig.style.aspectRatio = img.naturalWidth + ' / ' + img.naturalHeight;
      if (img.naturalHeight > img.naturalWidth) fig.classList.add('staand');
    }
    if (img.complete) zet(); else img.addEventListener('load', zet);
  });
  document.querySelectorAll('.gal').forEach(function (gal) {
    var items = Array.prototype.slice.call(gal.children);
    gal.classList.add('rij-gal');
    for (var r = 0; r < items.length; r += 3) {
      var rij = document.createElement('div');
      rij.className = 'gal-rij';
      gal.appendChild(rij);
      items.slice(r, r + 3).forEach(function (el) { rij.appendChild(el); });
      for (var k = items.slice(r, r + 3).length; k < 3; k++) {
        var leeg = document.createElement('span');
        leeg.className = 'gal-leeg';
        rij.appendChild(leeg);
      }
    }
    items.forEach(function (el) {
      var img = el.querySelector('img'), fig = el.tagName === 'FIGURE' ? el : el.querySelector('figure');
      function zet() {
        if (!img.naturalWidth) return;
        var v = img.naturalWidth / img.naturalHeight;
        el.style.flexGrow = v;
        fig.style.aspectRatio = img.naturalWidth + ' / ' + img.naturalHeight;
      }
      img.loading = 'eager';
      if (img.complete) zet(); else img.addEventListener('load', zet);
    });
  });
})();
