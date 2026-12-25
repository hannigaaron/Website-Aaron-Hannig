(() => {
  'use strict';

  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $  = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const hasGSAP = !reduced && typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined';

  document.documentElement.classList.add(hasGSAP ? 'js-gsap' : 'no-gsap');

  if (hasGSAP) {
    gsap.registerPlugin(ScrollTrigger);
    document.documentElement.classList.add('js-gsap');
  }

  /* ======================================================================
     Inhalte, die aus Daten entstehen
     ====================================================================== */

  const STAR = 'M12 2.6l2.9 5.9 6.5.9-4.7 4.6 1.1 6.4-5.8-3-5.8 3 1.1-6.4L2.6 9.4l6.5-.9z';
  $$('.stars, .q-stars').forEach(el => {
    el.innerHTML = Array.from({ length: 5 }, () =>
      `<svg viewBox="0 0 24 24"><path d="${STAR}"/></svg>`).join('');
  });

  /* ---------- Das Prinzip: ein Jahr, zwei Wege ----------
     Ein Schalter, eine Reihe mit zwoelf Monaten, ein Satz als Ergebnis.
     In drei Monaten kommt etwas dazwischen. Ohne Mindeststandard fallen sie
     ganz aus, mit Mindeststandard bleiben sie klein bestehen. */
  const MONTH_LETTERS = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'];
  const HARD = [2, 6, 9];

  const yearBox = $('#lab-year');
  const yearOut = $('#lab-line');

  if (yearBox && yearOut) {
    yearBox.innerHTML = MONTH_LETTERS.map((m, i) => `
      <span class="lab-month${HARD.includes(i) ? ' is-hard' : ''}">
        <span class="lab-bar"></span>
        <span class="lab-m">${m}</span>
      </span>`).join('');

    const paint = (mode) => {
      yearBox.dataset.mode = mode;
      yearOut.innerHTML = mode === 'mit'
        ? '<b class="good">12 von 12 Monaten</b> dran geblieben — auch in den drei schwierigen.'
        : '<b>9 von 12 Monaten</b> dran geblieben. Drei Monate sind ganz ausgefallen.';
    };
    paint('ohne');

    $$('.lab-opt').forEach(btn => {
      btn.addEventListener('click', () => {
        $$('.lab-opt').forEach(b => {
          b.classList.toggle('is-on', b === btn);
          b.setAttribute('aria-pressed', String(b === btn));
        });
        paint(btn.dataset.mode);
      });
      btn.setAttribute('aria-pressed', String(btn.classList.contains('is-on')));
    });
  }

  /* ---------- Kundenstimmen als Laufband ----------
     Die Karten haengen zweimal aneinander, damit die Schleife nahtlos ist. */
  /* Die Kundenstimmen stehen im HTML, damit auch Suchmaschinen und KI-Crawler
     sie lesen, die kein JavaScript ausfuehren. Fuers Laufband wird die Reihe
     einmal verdoppelt; die Kopie ist fuer Screenreader ausgeblendet. */
  const qTrack = $('#quote-track');
  if (qTrack) {
    $$('.quote', qTrack).forEach(q => {
      const c = q.cloneNode(true);
      c.setAttribute('aria-hidden', 'true');
      qTrack.appendChild(c);
    });
  }

  /* ======================================================================
     Lenis — weiches Scrollen mit Nachlauf
     ====================================================================== */
  let lenis = null;
  if (!reduced && typeof Lenis !== 'undefined') {
    lenis = new Lenis({
      duration: 1.05,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      smoothWheel: true,
      touchMultiplier: 1.6
    });
    if (hasGSAP) {
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add((t) => lenis.raf(t * 1000));
      gsap.ticker.lagSmoothing(0);
    } else {
      const loop = (t) => { lenis.raf(t); requestAnimationFrame(loop); };
      requestAnimationFrame(loop);
    }
  }

  // Sprungmarken: Lenis übernimmt, mit Versatz für die klebende Navigation
  const navOffset = () => (innerWidth <= 820 ? -72 : -86);
  $$('a[href^="#"]').forEach(a => {
    a.addEventListener('click', (e) => {
      const id = a.getAttribute('href');
      if (id === '#' || id.length < 2) return;
      const target = $(id);
      if (!target) return;
      e.preventDefault();
      if (lenis) lenis.scrollTo(target, { offset: navOffset(), duration: 1.1 });
      else target.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth' });
      history.replaceState(null, '', id);
    });
  });

  /* ---------- Menü auf dem Handy ---------- */
  const toggle = $('#nav-toggle'), menu = $('#nav-links');
  if (toggle && menu) {
    const setMenu = (open) => {
      menu.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü');
    };
    toggle.addEventListener('click', () => setMenu(!menu.classList.contains('is-open')));
    menu.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
    addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && menu.classList.contains('is-open')) { setMenu(false); toggle.focus(); }
    });
    document.addEventListener('pointerdown', (e) => { if (!e.target.closest('#nav')) setMenu(false); });
  }

  /* ======================================================================
     Scroll-Fortschritt, klebende Navigation, mitlaufender Button
     ====================================================================== */
  const progress = $('#progress'), nav = $('#nav'), sticky = $('#sticky-cta');
  const termin = $('#kontakt');
  const ctas = $$('.row-cta .btn');
  let ticking = false;
  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      const max = document.documentElement.scrollHeight - innerHeight;
      progress.style.width = (max > 0 ? (scrollY / max) * 100 : 0) + '%';
      nav.classList.toggle('is-stuck', scrollY > 8);
      /* Die Leiste kommt erst, wenn der erste Buchungsknopf nach dem Hero (Stimmen)
         vorbei ist, und macht Platz, solange ein anderer im Bild steht. Nie zwei
         gleiche Knoepfe uebereinander. */
      if (sticky && ctas.length) {
        const pos = ctas.map(b => b.getBoundingClientRect());
        sticky.classList.toggle('is-shown', pos[0].bottom < 0
          && !pos.some(r => r.bottom > 0 && r.top < innerHeight)
          && termin.getBoundingClientRect().top > innerHeight * .7);
      }
      ticking = false;
    });
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ======================================================================
     Einblendungen — GSAP wenn da, sonst IntersectionObserver
     ====================================================================== */
  const revealables = $$('.reveal').filter(el => !el.closest('.hero'));

  if (hasGSAP) {
    gsap.set(revealables, { opacity: 0, y: 30 });
    const show = (els, stagger = { each: .09, amount: .7 }) => gsap.to(els, {
      opacity: 1, y: 0, duration: .8, stagger, ease: 'power3.out', overwrite: true,
      onStart: () => els.forEach(el => el.classList.add('is-visible'))
    });
    ScrollTrigger.batch(revealables, { start: 'top 88%', onEnter: (b) => show(b) });

    // Sicherheitsnetz: bei Sprungmarken oder sehr schnellem Scrollen kann die
    // Staffel-Animation einen Abschnitt ueberspringen. Was im Bild steht und
    // noch unsichtbar ist, wird hier nachgezogen.
    const catchUp = () => {
      const late = revealables.filter(el => {
        if (el.classList.contains('is-visible')) return false;
        const r = el.getBoundingClientRect();
        return r.top < innerHeight * .95 && r.bottom > 0;
      });
      if (late.length) show(late, { each: .04, amount: .35 });
    };
    let catchTimer;
    addEventListener('scroll', () => {
      clearTimeout(catchTimer);
      catchTimer = setTimeout(catchUp, 180);
    }, { passive: true });
    ScrollTrigger.addEventListener('refresh', catchUp);
    setTimeout(catchUp, 600);
  } else if (reduced || !('IntersectionObserver' in window)) {
    revealables.forEach(el => el.classList.add('is-visible'));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const sibs = [...entry.target.parentElement.children].filter(c => c.classList.contains('reveal'));
        entry.target.style.transitionDelay = Math.min(sibs.indexOf(entry.target), 6) * 75 + 'ms';
        entry.target.classList.add('is-visible');
        io.unobserve(entry.target);
      });
    }, { threshold: .12, rootMargin: '0px 0px -60px' });
    revealables.forEach(el => io.observe(el));
  }

  /* ---------- Aktiver Abschnitt in der Navigation ---------- */
  const links = $$('.nav-links a[href^="#"]');
  const sections = links.map(a => $(a.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window && sections.length) {
    const spy = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        links.forEach(a => a.classList.toggle('is-current', a.getAttribute('href') === '#' + e.target.id));
      });
    }, { threshold: .3 });
    sections.forEach(s => spy.observe(s));
  }

  /* ======================================================================
     GSAP: die scroll-gesteuerten Effekte
     ====================================================================== */
  /* Text in Wörter zerlegen, jedes in einem Maskenkasten — damit sie
     einzeln von unten hereinfahren können, ohne über die Zeile zu ragen. */
  const splitWords = (el) => {
    if (!el || el.dataset.splitDone) return [];
    el.dataset.splitDone = '1';
    const words = el.textContent.trim().split(/\s+/);
    el.textContent = '';
    return words.map((w, i) => {
      const wrap = document.createElement('span');
      wrap.className = 'word-wrap';
      const inner = document.createElement('span');
      inner.className = 'word';
      inner.textContent = w;
      wrap.appendChild(inner);
      el.appendChild(wrap);
      if (i < words.length - 1) el.appendChild(document.createTextNode(' '));
      return inner;
    });
  };

  if (hasGSAP) {

    /* ---------- Auftakt ----------------------------------------------------
       Zwei Flaechen teilen sich entlang derselben Neigung, die auch die
       Bildmarke, das Hero-Foto und die Abschnittskanten haben. Dahinter faehrt
       die Headline auf, ein Wischer gibt das Foto frei. Der Schleier wird per
       Skript eingesetzt: Ohne JavaScript gibt es ihn gar nicht erst, und die
       Seite ist sofort lesbar. Ein Tippen, Scrollen oder eine Taste
       ueberspringt ihn.
       --------------------------------------------------------------------- */
    const firstVisit = (() => {
      try {
        if (sessionStorage.getItem('pca-intro')) return false;
        sessionStorage.setItem('pca-intro', '1');
      } catch (e) { /* privates Fenster: dann eben jedes Mal */ }
      return true;
    })();

    /* Die Bildmarke als Pfade, aus logo-mark.png nachgezeichnet */
    const MARK = ['M0 453L253 102L351 156L137 453Z', 'M401 322L266 322L388 149L267 80L321 1L542 123Z',
      'M1134 453L939 453L621 276L613 282L543 383L755 383L879 453L356 451L578 143Z'];

    let curtain = null;
    if (firstVisit) {
      curtain = document.createElement('div');
      curtain.className = 'curtain';
      curtain.setAttribute('aria-hidden', 'true');
      curtain.innerHTML =
        '<div class="curtain-plate curtain-top"></div>' +
        '<div class="curtain-plate curtain-bot"></div>' +
        '<svg class="curtain-mark" viewBox="0 0 1136 453">' + MARK.map(d => `<path pathLength="1" d="${d}"/>`).join('') + '</svg>' +
        '<span class="curtain-skip">Überspringen</span>';
      document.body.appendChild(curtain);
    }

    const titleLines = $$('.hero-title .line > span');
    const intro = gsap.timeline({ defaults: { ease: 'power3.out' } });

    const dropCurtain = () => {
      curtain && curtain.remove();
      curtain = null;
    };

    gsap.set('.hero-title', { transformOrigin: '18% 50%' });
    gsap.set(titleLines, { y: 0, yPercent: 108, opacity: 0 });
    gsap.set(['.eyebrow', '.hero .lead', '.hero-cta', '.cta-note', '.hero .rating', '.stats'], { opacity: 0, y: 22 });
    gsap.set('.hero-media img', { scale: 1.22, opacity: 0, transformOrigin: '60% 30%' });
    gsap.set('.hero-wipe', { scaleY: 1 });
    gsap.set('.title-rule', { scaleX: 0 });

    if (curtain) {
      intro
        .to('.curtain-mark path', { strokeDashoffset: 0, duration: .72, stagger: .07, ease: 'power2.inOut' }, 0)
        .to('.curtain-mark path', { fillOpacity: 1, duration: .3, stagger: .05, ease: 'power1.out' }, .55)
        .to('.curtain-skip', { opacity: 1, duration: .3 }, .1)
        .to(['.curtain-mark', '.curtain-skip'], { opacity: 0, duration: .2, ease: 'power2.in' }, 1)
        .to('.curtain-top', { yPercent: -104, duration: .8, ease: 'expo.inOut' }, .98)
        .to('.curtain-bot', { yPercent: 104, duration: .8, ease: 'expo.inOut' }, 1.01)
        .add(dropCurtain, 1.82);
    }

    const t0 = curtain ? 1.12 : 0;

    intro
      .to(titleLines, { yPercent: 0, opacity: 1, duration: 1.1, stagger: .11, ease: 'expo.out' }, t0)
      .from('.hero-title', {
        scale: 1.9, xPercent: 6, yPercent: 8, filter: 'blur(14px)',
        duration: 2.1, ease: 'expo.out'
      }, t0)
      .from('.hero-title .accent span', { color: '#2e2e2e', duration: 1.1, ease: 'power2.out' }, t0 + .85)
      .to('.title-rule', { scaleX: 1, duration: .9, ease: 'expo.out' }, t0 + .92)
      .to('.hero-media img', { scale: 1, opacity: 1, duration: 1.8, ease: 'power3.out' }, t0 + .3)
      .to('.hero-wipe', { scaleY: 0, duration: 1.15, ease: 'expo.inOut' }, t0 + .34)
      .to('.eyebrow', { opacity: 1, y: 0, duration: .7 }, t0 + .55)
      .to('.hero .lead', { opacity: 1, y: 0, duration: .7 }, t0 + .7)
      .to('.hero-cta', { opacity: 1, y: 0, duration: .7 }, t0 + .82)
      .to('.cta-note', { opacity: 1, y: 0, duration: .7 }, t0 + .88)
      .to('.hero .rating', { opacity: 1, y: 0, duration: .7,
          onStart: () => $('.hero .rating')?.classList.add('is-visible') }, t0 + .94)
      .to('.stats', { opacity: 1, y: 0, duration: .7,
          onStart: () => $('.stats')?.classList.add('is-visible') }, t0 + 1.02);

    if (curtain) {
      /* Wer nicht warten will, kommt sofort durch */
      const skip = () => {
        ['pointerdown', 'wheel', 'touchstart', 'keydown'].forEach(
          ev => removeEventListener(ev, skip));
        intro.progress(Math.max(intro.progress(), .62));
        dropCurtain();
      };
      ['pointerdown', 'wheel', 'touchstart', 'keydown'].forEach(
        ev => addEventListener(ev, skip, { once: true, passive: true }));
      /* Notbremse: Der Schleier verschwindet auf jeden Fall */
      setTimeout(dropCurtain, 4000);
    }

    /* ---------- Das Hero-Foto zieht sich beim Scrollen auf die Headline zusammen ----
       Beim Oeffnen steht es gross da. Sobald gescrollt wird, schrumpft es auf
       die Hoehe der Headline, und seine Oberkante wandert auf deren Hoehe.
       Beide Werte werden im Ruhezustand gemessen statt geraten, damit es auf
       jeder Fensterhoehe passt.

       Wichtig: fromTo mit immediateRender:false. Sonst uebernimmt der Effekt
       den Zwischenwert der Ladeanimation (das Foto faehrt dort von 1.22 auf 1)
       als Startwert — und das Foto wuerde beim Scrollen erst groesser.

       Auf schmalen Schirmen bleibt alles wie es ist; dort steht das Foto
       ohnehin klein neben der Headline. */
    const heroImg  = $('.hero-media img');
    const heroHead = $('.hero-title-zoom');
    if (heroImg && heroHead && matchMedia('(min-width: 901px)').matches) {
      let ziel = { scale: 1, y: 0 };
      const messen = () => {
        const sc = gsap.getProperty(heroImg, 'scale');
        const ty = gsap.getProperty(heroImg, 'y');
        gsap.set(heroImg, { scale: 1, y: 0 });
        const img  = heroImg.getBoundingClientRect();
        const head = heroHead.getBoundingClientRect();
        gsap.set(heroImg, { scale: sc, y: ty });
        ziel = {
          scale: gsap.utils.clamp(.5, 1, head.height / img.height),
          y: Math.max(0, head.top - img.top)
        };
      };
      messen();

      gsap.fromTo(heroImg,
        { scale: 1, y: 0 },
        {
          scale: () => ziel.scale,
          y: () => ziel.y,
          ease: 'none', immediateRender: false, invalidateOnRefresh: true,
          transformOrigin: 'right top',
          scrollTrigger: {
            trigger: '.hero', start: 'top top', end: '+=240', scrub: .45,
            onRefresh: messen
          }
        });
    }

    /* ---------- Die Headline schrumpft beim Scrollen ---------- */
    const heroZoom = $('.hero-title-zoom');
    if (heroZoom) {
      gsap.fromTo(heroZoom, { scale: 1 }, {
        scale: matchMedia('(max-width: 820px)').matches ? .82 : .66,
        yPercent: -4, ease: 'none',
        scrollTrigger: { trigger: '.hero', start: 'top top', end: '+=560', scrub: .55 }
      });
    }

    /* ---------- Jede Abschnitts-Headline startet gross und zieht sich zusammen ----------
       Vorzeile und Headline stecken zusammen in einem Kasten, der von seiner
       Unterkante aus nach OBEN waechst, in den ohnehin freien Raum ueber dem
       Abschnitt. Der Text darunter wird nie beruehrt, und in Ruhe bleibt keine
       Luecke stehen. Wie weit der Kasten wachsen darf, wird gemessen: nach
       rechts bis zum Rand, nach oben bis zum naechsten Element. */
    const boxes = $$('h2').map(h2 => {
      const box = document.createElement('div');
      box.className = 'head-box';
      const vor = h2.previousElementSibling;
      h2.parentElement.insertBefore(box, vor || h2);
      if (vor) box.appendChild(vor);
      box.appendChild(h2);
      return box;
    });

    const lineWidth = (el) => {
      const r = document.createRange();
      r.selectNodeContents(el);
      const rects = [...r.getClientRects()];
      return rects.length ? Math.max(...rects.map(x => x.width)) : el.offsetWidth;
    };

    /* Freier Raum ueber dem Kasten: bis zum vorigen Element oder zum Abschnittsanfang */
    const roomAbove = (box) => {
      const top = box.getBoundingClientRect().top;
      const sec = box.closest('section');
      let limit = sec.getBoundingClientRect().top + (sec.classList.contains('cut-top') ? innerWidth * .05 : 0);
      for (let n = box; n && n !== sec; n = n.parentElement) {
        for (let p = n.previousElementSibling; p; p = p.previousElementSibling) {
          const b = p.getBoundingClientRect();
          if (b.bottom <= top + 1 && b.height) limit = Math.max(limit, b.bottom);
        }
      }
      return Math.max(0, top - limit - 12);
    };

    const startOf = new Map();
    const measure = () => {
      const wish = matchMedia('(max-width: 820px)').matches ? 1.3 : 1.5;
      const view = document.documentElement.clientWidth;
      boxes.forEach(box => {
        gsap.set(box, { scale: 1 });
        const h2 = $('h2', box);
        const left = h2.getBoundingClientRect().left;
        startOf.set(box, Math.max(1, Math.min(wish,
          (Math.min(view - 12, box.parentElement.getBoundingClientRect().right) - left) / Math.max(1, lineWidth(h2)),
          1 + roomAbove(box) / (box.offsetHeight || 1))));
      });
    };

    measure();
    /* Die Webschrift kommt spaeter als das Skript — danach noch einmal messen,
       sonst rechnet der Zoom mit den Zeilenbreiten der Ersatzschrift. */
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(() => { measure(); ScrollTrigger.refresh(); });
    }

    boxes.forEach(box => {
      gsap.fromTo(box,
        { scale: () => startOf.get(box) || 1 },
        { scale: 1, ease: 'none', invalidateOnRefresh: true,
          scrollTrigger: { trigger: box.parentElement, start: 'top 97%', end: 'top 45%', scrub: .5 } });
    });

    let remeasure;
    addEventListener('resize', () => {
      clearTimeout(remeasure);
      remeasure = setTimeout(() => { measure(); ScrollTrigger.refresh(); }, 220);
    });

    /* ---------- Überschriften fahren Wort für Wort herein ---------- */
    $$('h2[data-split]').forEach(h2 => {
      const words = splitWords(h2);
      if (!words.length) return;
      gsap.set(words, { yPercent: 115, opacity: 0 });
      ScrollTrigger.create({
        trigger: h2, start: 'top 86%', once: true,
        onEnter: () => gsap.to(words, {
          yPercent: 0, opacity: 1, duration: .85, stagger: .055, ease: 'expo.out'
        })
      });
    });

    /* ---------- Vorzeilen schieben sich seitlich herein ---------- */
    $$('.kicker').forEach(k => {
      ScrollTrigger.create({
        trigger: k, start: 'top 92%', once: true,
        onEnter: () => gsap.from(k, { x: -22, opacity: 0, duration: .7, ease: 'power3.out' })
      });
    });

    /* ---------- FAQ: Zeilen klappen nacheinander auf ---------- */
    ScrollTrigger.batch('.faq details', {
      start: 'top 92%', once: true,
      onEnter: b => gsap.from(b, { y: 22, duration: .6, stagger: .06, ease: 'power3.out' })
    });

    /* ---------- Szene "one day … oder day one" ----------
       Die Buehne klebt per position:sticky (kein Pin, das ruckelt auf dem
       iPhone). Beim Scrollen zieht die blaue Flaeche hoch, die zwei Woerter
       fahren zusammen und Aaron kommt von unten davor. */
    if ($('.scene')) {
      gsap.timeline({
        defaults: { ease: 'none' },
        scrollTrigger: { trigger: '.scene', start: 'top 35%', end: 'bottom bottom', scrub: .4 }
      })
        .from('.scene-a span', { yPercent: 60, opacity: 0, stagger: .05, duration: .2, ease: 'power2.out' }, 0)
        .fromTo('.scene-wash', { '--w': '130%' }, { '--w': '0%', duration: .42, ease: 'power1.inOut' }, .28)
        .from('.scene-or', { opacity: 0, duration: .1 }, .56)
        .from('.scene-b span:first-child', { xPercent: -70, duration: .4, ease: 'power3.out' }, .42)
        .from('.scene-b span:last-child', { xPercent: 70, duration: .4, ease: 'power3.out' }, .42)
        .from('.scene-man', { yPercent: 75, scale: .86, transformOrigin: '50% 100%', duration: .42, ease: 'power3.out' }, .46)
        .to({}, { duration: .12 });
    }

    /* ---------- Die grosse Stimme faerbt sich beim Lesen Wort fuer Wort ein ---------- */
    const voice = $('.feature blockquote p');
    if (voice) {
      const words = [];
      const walk = (node) => [...node.childNodes].forEach(n => {
        if (n.nodeType !== 3) { walk(n); return; }
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(t => {
          if (!t.trim()) { frag.append(t); return; }
          const s = document.createElement('span');
          s.textContent = t; words.push(s); frag.append(s);
        });
        n.replaceWith(frag);
      });
      walk(voice);
      gsap.from(words, {
        color: '#b4c9d1', stagger: .12, ease: 'none',
        scrollTrigger: { trigger: voice, start: 'top 80%', end: 'bottom 52%', scrub: .4 }
      });
    }

    /* ---------- Kennst du das: die Antwort schiebt sich hinter dem Pfeil hervor ---------- */
    $$('.turn .wird').forEach(el => {
      gsap.fromTo(el, { clipPath: 'inset(-10% 100% -10% 0%)' }, {
        clipPath: 'inset(-10% 0% -10% 0%)', duration: .95, delay: .2, ease: 'power3.inOut',
        scrollTrigger: { trigger: el, start: 'top 86%', once: true }
      });
    });

    /* ---------- Das Preisfoto oeffnet sich entlang seiner Schnittkante ---------- */
    gsap.fromTo('.price-media', { '--open': '55%' }, {
      '--open': '0%', ease: 'none',
      scrollTrigger: { trigger: '.price-media', start: 'top 92%', end: 'top 42%', scrub: .5 }
    });

    // Hero: Text und Bild wandern beim Scrollen unterschiedlich schnell
    gsap.to('.hero-inner', {
      yPercent: -14, opacity: .35, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .6 }
    });
    gsap.to('.hero-media', {
      yPercent: 10, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .6 }
    });

    // Hero-Foto: schiebt sich beim Wegscrollen leicht hoch.
    // Kein scale hier — das steuert der Effekt weiter oben, der das Foto auf
    // die Hoehe der Headline zusammenzieht. Zwei Tweens auf derselben
    // Eigenschaft wuerden sich gegenseitig aufheben.
    gsap.to('.hero-media img', {
      yPercent: -6, ease: 'none',
      scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: .5 }
    });

    // Coach-Foto und die Fläche dahinter laufen gegeneinander
    gsap.fromTo('.coach-media img', { yPercent: 6 }, {
      yPercent: -6, ease: 'none',
      scrollTrigger: { trigger: '.coach-media', start: 'top bottom', end: 'bottom top', scrub: true }
    });
    gsap.fromTo('.coach-shape', { yPercent: -8, xPercent: -3 }, {
      yPercent: 8, xPercent: 3, ease: 'none',
      scrollTrigger: { trigger: '.coach-media', start: 'top bottom', end: 'bottom top', scrub: true }
    });

    // Foto im Preisabschnitt: langsamer Zug nach oben
    gsap.fromTo('.price-media img', { yPercent: 0 }, {
      yPercent: -7, ease: 'none',
      scrollTrigger: { trigger: '.price-media', start: 'top bottom', end: 'bottom top', scrub: true }
    });

    // Die drei Guide-Titel faechern sich beim Hereinscrollen auf
    gsap.from('.b-covers img', {
      rotation: 0, x: 0, y: 40, duration: .9, stagger: .08, ease: 'expo.out',
      scrollTrigger: { trigger: '.b-guides', start: 'top 78%', once: true }
    });

    /* ---------- Kundenstimmen laufen von rechts nach links ---------- */
    if (qTrack) {
      const qLoop = gsap.to(qTrack, {
        xPercent: -50, repeat: -1, duration: 92, ease: 'none'
      });
      const rail = $('#quote-rail');
      const hold = () => qLoop.timeScale(0);
      const go   = () => qLoop.timeScale(1);
      rail.addEventListener('pointerenter', hold);
      rail.addEventListener('pointerleave', go);
      rail.addEventListener('focusin', hold);
      rail.addEventListener('focusout', go);
    }

    // Kacheln und Zitate: zusaetzliche Staffelung.
    // Wichtig: ohne opacity — die gehoert der Einblendung oben, sonst
    // starten sich beide gegenseitig neu und die Elemente flackern.
    [['.quote', .09]].forEach(([sel, st]) => {
      ScrollTrigger.batch(sel, {
        start: 'top 90%', once: true,
        onEnter: b => gsap.from(b, { y: 34, scale: .985, duration: .8, stagger: st, ease: 'power3.out' })
      });
    });

    // Kennzahlen im Hero: laufen von links herein
    ScrollTrigger.batch('.stat', {
      start: 'top 92%', once: true,
      onEnter: b => gsap.from(b, { x: -18, duration: .7, stagger: .08, ease: 'power3.out' })
    });

    // Die diagonalen Schnittkanten neigen sich beim Durchscrollen leicht mit
    $$('.cut-top').forEach(sec => {
      gsap.fromTo(sec, { '--cut': '4.4vw' }, {
        '--cut': '1.6vw', ease: 'none',
        scrollTrigger: { trigger: sec, start: 'top bottom', end: 'top 40%', scrub: .5 }
      });
    });

    addEventListener('load', () => ScrollTrigger.refresh());
  }

  /* ======================================================================
     Magnetische Buttons
     ====================================================================== */
  if (!reduced && matchMedia('(pointer: fine)').matches) {
    $$('.btn').forEach(el => el.addEventListener('pointerenter', (e) => {
      const r = el.getBoundingClientRect();
      el.style.setProperty('--mx', e.clientX - r.left + 'px');
      el.style.setProperty('--my', e.clientY - r.top + 'px');
    }));
    $$('.magnetic').forEach(el => {
      el.addEventListener('mousemove', (e) => {
        const r = el.getBoundingClientRect();
        const dx = e.clientX - (r.left + r.width / 2);
        const dy = e.clientY - (r.top + r.height / 2);
        if (hasGSAP) gsap.to(el, { x: dx * .18, y: dy * .26, duration: .4, ease: 'power3.out' });
        else el.style.transform = `translate(${dx * .18}px, ${dy * .26}px)`;
      });
      el.addEventListener('mouseleave', () => {
        if (hasGSAP) gsap.to(el, { x: 0, y: 0, duration: .6, ease: 'elastic.out(1, .4)' });
        else el.style.transform = '';
      });
    });
  }

  /* ======================================================================
     Fotos neigen sich leicht zur Maus — kostet nichts, wirkt raeumlich
     ====================================================================== */
  if (hasGSAP && matchMedia('(pointer: fine)').matches) {
    $$('.hero-media img, .coach-media img').forEach(el => {
      el.classList.add('tilt-3d');
      const zone = el.parentElement;
      zone.addEventListener('mousemove', (e) => {
        const r = zone.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width - .5;
        const py = (e.clientY - r.top) / r.height - .5;
        gsap.to(el, {
          rotationY: px * 7, rotationX: -py * 7, transformPerspective: 900,
          duration: .7, ease: 'power3.out', overwrite: 'auto'
        });
      });
      zone.addEventListener('mouseleave', () => {
        gsap.to(el, { rotationY: 0, rotationX: 0, duration: 1.1, ease: 'elastic.out(1,.5)' });
      });
    });
  }

  /* ----------------------------------------------------------------------
     Calendly, Zwei-Klick-Loesung: Der Kalender wird erst nach einem Klick
     geladen. Vorher geht keine Anfrage an Calendly und damit auch keine
     IP-Adresse in die USA. Die eingebettete Seite meldet sich per
     postMessage — daran erkennen wir, ob sie durchgekommen ist, und
     uebernehmen gleich ihre Hoehe. Bleibt die Meldung aus, kommt die Karte
     mit dem Direktlink zurueck.
     ---------------------------------------------------------------------- */
  const calBox = $('.wait-cal');
  const calBtn = $('#cal-load');
  if (calBox && calBtn) {
    const url = 'https://calendly.com/personalcoach-aaron/dein-kostenloses-erstgesprach'
              + '?utm_source=website&utm_content=kalender&hide_gdpr_banner=1&hide_landing_page_details=1'
              + '&background_color=ffffff&text_color=2e2e2e&primary_color=10708d'
              + '&embed_domain=' + encodeURIComponent(location.hostname)
              + '&embed_type=Inline';

    calBtn.addEventListener('click', () => {
      if (calBox.classList.contains('is-loading')) return;
      calBox.classList.add('is-loading');

      const frame = document.createElement('iframe');
      frame.className = 'wait-frame';
      frame.title = 'Termin für das kostenlose Erstgespräch aussuchen';
      frame.src = url;
      calBox.appendChild(frame);

      let alive = false;
      const onMessage = (e) => {
        if (typeof e.origin !== 'string' || e.origin.indexOf('calendly.com') === -1) return;
        const data = e.data || {};
        if (typeof data.event !== 'string' || data.event.indexOf('calendly.') !== 0) return;

        if (!alive) { alive = true; calBox.classList.add('is-ready'); }
        const h = parseInt(data.payload && data.payload.height, 10);
        if (h > 400) calBox.style.height = h + 'px';
      };
      addEventListener('message', onMessage);

      setTimeout(() => {
        if (alive) return;
        removeEventListener('message', onMessage);
        frame.remove();
        calBox.classList.remove('is-loading');
        calBox.classList.add('is-failed');
      }, 9000);
    });
  }

})();
