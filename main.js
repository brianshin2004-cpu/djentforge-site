(() => {
  // assets live next to main.js, so pages in sub-folders (ko/) resolve them correctly
  const BASE = new URL('.', document.currentScript ? document.currentScript.src : location.href).href;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;

  // ---- language: each page is one language (index.html English, ko/ Korean);
  // the language button is a plain link to the other page.
  // Pages without data-default (none today) keep the old in-page toggle.
  const fixed = root.dataset.default;
  const langBtn = $('#langBtn');
  const saved = fixed ? null : localStorage.getItem('df-lang');
  const initial = fixed || saved || ((navigator.language || 'en').toLowerCase().startsWith('ko') ? 'ko' : 'en');
  const setLang = (l) => {
    root.dataset.lang = l;
    root.lang = l;
    if (!fixed) {
      langBtn.textContent = l === 'ko' ? 'EN' : '한국어';
      localStorage.setItem('df-lang', l);
    }
    updateTourCaption();
  };
  if (!fixed) langBtn.addEventListener('click', () => setLang(root.dataset.lang === 'ko' ? 'en' : 'ko'));

  // ---- nav border on scroll
  const nav = $('.nav');
  const onScroll = () => nav.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // ---- hero screenshot flattens as it comes into view
  const shot = $('.hero-shot');
  requestAnimationFrame(() => setTimeout(() => shot.classList.add('flat'), 250));

  // ---- reveal on scroll
  const reveal = $$('.sec > *, .stats, .card, .chain li, .presets li, .dl-card, .steps > div');
  reveal.forEach((el) => el.classList.add('rv'));
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  reveal.forEach((el) => io.observe(el));

  // ---- card spotlight
  $$('.card').forEach((c) => c.addEventListener('pointermove', (e) => {
    const r = c.getBoundingClientRect();
    c.style.setProperty('--mx', `${e.clientX - r.left}px`);
    c.style.setProperty('--my', `${e.clientY - r.top}px`);
  }));

  // ---- interface tour
  const tabs = $$('.tabs button');
  const tourImg = $('#tourImg');
  function updateTourCaption() {
    const cur = tabs.find((t) => t.getAttribute('aria-selected') === 'true');
    if (cur) $('#tourCap').textContent = cur.dataset[root.dataset.lang] || '';
  }
  tabs.forEach((t) => {
    const pre = new Image();
    t.addEventListener('pointerenter', () => { if (!pre.src) pre.src = `${BASE}assets/img/${t.dataset.img}.jpg`; }, { once: true });
    t.addEventListener('click', () => {
      tabs.forEach((x) => x.setAttribute('aria-selected', String(x === t)));
      tourImg.classList.add('fade');
      const src = `${BASE}assets/img/${t.dataset.img}.jpg`;
      const img = new Image();
      img.onload = () => { tourImg.src = src; tourImg.alt = `DjentForge — ${t.textContent} page`; tourImg.classList.remove('fade'); };
      img.src = src;
      updateTourCaption();
    });
  });

  // ---- preset filter
  $$('.chip').forEach((c) => c.addEventListener('click', () => {
    $$('.chip').forEach((x) => x.classList.toggle('on', x === c));
    const f = c.dataset.f;
    $$('#presetList li').forEach((li) => li.classList.toggle('hide', f !== 'all' && !li.dataset.c.split(' ').includes(f)));
  }));

  // ---- SHA-256 copy
  $$('.sha').forEach((sha) => sha.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(sha.dataset.sha); } catch { /* clipboard unavailable */ }
    sha.classList.add('ok');
    setTimeout(() => sha.classList.remove('ok'), 1600);
  }));

  // ---- sound demo player
  const audio = $('#audio');
  const player = $('#player');
  const wave = $('#wave');
  const trks = $$('.trk');
  let peaks = {};
  let bars = [];
  let cur = null;
  const fmt = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

  function drawWave(name) {
    let p = peaks[name] || Array.from({ length: 120 }, (_, i) => 0.35 + 0.3 * Math.abs(Math.sin(i * 0.37)));
    // keep every bar at least ~3 px wide (bar + gap): merge neighbours on narrow screens
    const fit = Math.max(24, Math.floor((wave.clientWidth || 600) / 4));
    if (p.length > fit) {
      const k = Math.ceil(p.length / fit);
      p = Array.from({ length: Math.ceil(p.length / k) }, (_, i) => Math.max(...p.slice(i * k, i * k + k)));
    }
    wave.innerHTML = '';
    bars = p.map((v) => {
      const b = document.createElement('i');
      b.style.height = `${Math.max(3, v * 100)}%`;
      wave.appendChild(b);
      return b;
    });
  }
  function select(t, autoplay) {
    trks.forEach((x) => x.classList.toggle('on', x === t));
    cur = t.dataset.src;
    $('#nowName').textContent = t.querySelector('b').textContent;
    audio.src = `${BASE}assets/audio/${cur}.m4a`;
    drawWave(cur);
    $('#nowTime').textContent = '0:00 / 0:20';
    if (autoplay) audio.play();
  }
  trks.forEach((t) => t.addEventListener('click', () => select(t, true)));
  $('#playBtn').addEventListener('click', () => (audio.paused ? audio.play() : audio.pause()));
  audio.addEventListener('play', () => player.classList.add('playing'));
  audio.addEventListener('pause', () => player.classList.remove('playing'));
  audio.addEventListener('ended', () => {
    const i = trks.findIndex((t) => t.dataset.src === cur);
    select(trks[(i + 1) % trks.length], true);
  });
  audio.addEventListener('timeupdate', () => {
    const d = audio.duration || 20;
    const k = Math.round((audio.currentTime / d) * bars.length);
    bars.forEach((b, i) => b.classList.toggle('p', i < k));
    $('#nowTime').textContent = `${fmt(audio.currentTime)} / ${fmt(d)}`;
  });
  wave.addEventListener('click', (e) => {
    const r = wave.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width;
    const go = () => { audio.currentTime = x * (audio.duration || 20); };
    if (audio.readyState >= 1) go(); else { audio.addEventListener('loadedmetadata', go, { once: true }); audio.play(); }
  });
  fetch(`${BASE}assets/audio/peaks.json`).then((r) => r.json()).then((j) => { peaks = j; if (cur) drawWave(cur); }).catch(() => {});
  select(trks[0], false);
  let rw;
  addEventListener('resize', () => { clearTimeout(rw); rw = setTimeout(() => cur && drawWave(cur), 150); });

  // ---- stat counters
  const counters = $$('[data-count]');
  const cio = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    cio.unobserve(e.target);
    const el = e.target, end = +el.dataset.count;
    if (end === 0 || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const t0 = performance.now();
    const step = (t) => { const k = Math.min(1, (t - t0) / 900); el.textContent = Math.round(end * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }), { threshold: .6 });
  counters.forEach((c) => cio.observe(c));

  // ---- beta countdown (free beta ends at the end of 2026-12-27, local time)
  const END = new Date(2026, 11, 28);
  const left = Math.ceil((END - new Date()) / 86400000) - 1;
  if (left < 0) root.classList.add('ended');
  else $$('[data-dday]').forEach((el) => { el.textContent = left === 0 ? 'D-DAY' : `D-${left}`; });

  // ---- hero A/B: raw DI vs plugin, same take (clips are sample-aligned).
  // Web Audio starts both buffers on the same sample; the switch only moves two gains.
  const ab = $('#ab');
  if (ab) {
    const sw = $$('.ab-sw button'), prog = $('#abProg'), main = $('#audio');
    const srcs = [$('#abA').getAttribute('src'), $('#abB').getAttribute('src')];
    let ctx, bufs, gains, nodes = null, t0 = 0, offset = 0, wantB = true, raf;
    const playing = () => nodes !== null;
    const setGains = () => { if (!gains) return; const t = ctx.currentTime; gains[0].gain.setTargetAtTime(wantB ? 0 : 1, t, 0.008); gains[1].gain.setTargetAtTime(wantB ? 1 : 0, t, 0.008); };
    const dur = () => (bufs ? bufs[1].duration : 20);
    const tick = () => {
      if (!playing()) return;
      const pos = offset + ctx.currentTime - t0;
      prog.style.width = `${Math.min(100, (pos / dur()) * 100)}%`;
      raf = requestAnimationFrame(tick);
    };
    const stop = (keep = true) => {
      if (!playing()) return;
      offset = keep ? offset + ctx.currentTime - t0 : 0;
      nodes.forEach((n) => { n.onended = null; n.stop(); });
      nodes = null; cancelAnimationFrame(raf); ab.classList.remove('playing');
    };
    const load = async () => {
      if (bufs) return;
      ctx = new (window.AudioContext || window.webkitAudioContext)();
      gains = [ctx.createGain(), ctx.createGain()];
      gains.forEach((g) => g.connect(ctx.destination));
      bufs = await Promise.all(srcs.map((u) => fetch(u).then((r) => r.arrayBuffer()).then((a) => new Promise((ok, bad) => ctx.decodeAudioData(a, ok, bad)))));
    };
    let starting = false;
    const start = async () => {
      if (starting || playing()) return;
      starting = true;
      ab.classList.add('playing');
      try { await load(); await ctx.resume(); } catch { ab.classList.remove('playing'); starting = false; return; }
      starting = false;
      if (main && !main.paused) main.pause();
      if (offset >= dur() - 0.05) offset = 0;
      gains[0].gain.value = wantB ? 0 : 1; gains[1].gain.value = wantB ? 1 : 0;
      t0 = ctx.currentTime + 0.03;
      nodes = bufs.map((b, i) => { const n = ctx.createBufferSource(); n.buffer = b; n.connect(gains[i]); n.start(t0, offset); return n; });
      nodes[1].onended = () => { stop(false); prog.style.width = '0'; };
      tick();
    };
    $('#abPlay').addEventListener('click', () => (playing() ? stop() : start()));
    sw.forEach((b) => b.addEventListener('click', () => {
      sw.forEach((x) => x.setAttribute('aria-checked', String(x === b)));
      wantB = b.dataset.ab !== 'raw-di';
      if (playing()) setGains(); else start();
    }));
    if (main) main.addEventListener('play', () => stop());
  }

  // ---- sticky download bar once the hero buttons scroll away; hidden over the download section
  const sticky = $('#sticky');
  if (sticky) {
    let heroGone = false, dlIn = false;
    const upd = () => sticky.classList.toggle('on', heroGone && !dlIn);
    new IntersectionObserver(([e]) => { heroGone = !e.isIntersecting; upd(); }).observe($('.hero .cta'));
    const dl = $('#download');
    if (dl) new IntersectionObserver(([e]) => { dlIn = e.isIntersecting; upd(); }).observe(dl);
  }

  setLang(initial);

  // ---- demo video: load the player only when clicked
  $$('.yt[data-yt]').forEach((b) => b.addEventListener('click', () => {
    const f = document.createElement('iframe');
    f.src = `https://www.youtube-nocookie.com/embed/${b.dataset.yt}?autoplay=1&rel=0`;
    f.title = b.getAttribute('aria-label') || 'Demo video';
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    b.replaceChildren(f);
    b.style.cursor = 'default';
  }, { once: true }));
})();
