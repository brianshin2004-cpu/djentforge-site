(() => {
  // assets live next to main.js, so pages in sub-folders (ko/) resolve them correctly
  const BASE = new URL('.', document.currentScript ? document.currentScript.src : location.href).href;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;

  // ---- language (Korean default; English if the browser asks for it or the visitor chose it)
  const saved = localStorage.getItem('df-lang');
  // a page can fix its language (ko/ is Korean); the root page follows the browser
  const initial = saved || root.dataset.default || ((navigator.language || 'en').toLowerCase().startsWith('ko') ? 'ko' : 'en');
  const setLang = (l) => {
    root.dataset.lang = l;
    root.lang = l;
    $('#langBtn').textContent = l === 'ko' ? 'EN' : '한국어';
    localStorage.setItem('df-lang', l);
    updateTourCaption();
  };
  $('#langBtn').addEventListener('click', () => setLang(root.dataset.lang === 'ko' ? 'en' : 'ko'));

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
  const sha = $('#shaBtn');
  sha.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(sha.dataset.sha); } catch { /* clipboard unavailable */ }
    sha.classList.add('ok');
    setTimeout(() => sha.classList.remove('ok'), 1600);
  });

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

  setLang(initial);
})();
