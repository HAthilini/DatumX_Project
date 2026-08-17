/* ===========================================================
   DatumX Geomatics — shared site behaviour
   Dubai skyline point-cloud hero (echoes the DXG logo art) ·
   reticle cursor · ranging-pole gauge · reveals · tabs ·
   mobile nav · contact form
   =========================================================== */

/* -----------------------------------------------------------
   Scene: the skyline drawn inside the logo — Burj Al Arab,
   Burj Khalifa, Museum of the Future, tower cluster, terrain
   contours, survey drone with a LiDAR fan, satellite.
   All coordinates normalised 0..1, y increasing downward.
   ----------------------------------------------------------- */
function buildScene() {
  const S = [];                                     // {x1,y1,x2,y2,w,c}
  const seg = (x1, y1, x2, y2, w, c) => S.push({ x1, y1, x2, y2, w: w || 1, c: c || 'pale' });
  const quad = (ax, ay, bx, by, cx, cy, n, w, c) => {   // quadratic bezier as segments
    let px = ax, py = ay;
    for (let i = 1; i <= n; i++) {
      const t = i / n, u = 1 - t;
      const x = u * u * ax + 2 * u * t * bx + t * t * cx;
      const y = u * u * ay + 2 * u * t * by + t * t * cy;
      seg(px, py, x, y, w, c); px = x; py = y;
    }
  };
  const ell = (cx, cy, rx, ry, rot, n, w, c) => {
    const co = Math.cos(rot), si = Math.sin(rot);
    let px, py;
    for (let i = 0; i <= n; i++) {
      const a = i / n * Math.PI * 2;
      const ux = Math.cos(a) * rx, uy = Math.sin(a) * ry;
      const x = cx + ux * co - uy * si, y = cy + ux * si + uy * co;
      if (i) seg(px, py, x, y, w, c);
      px = x; py = y;
    }
  };

  const G = 0.80;                                   // ground line
  seg(0, G, 1, G, 1.5);

  /* --- Burj Al Arab: the sail --- */
  seg(0.215, G, 0.215, 0.255, 1.1);
  quad(0.215, 0.255, 0.092, 0.545, 0.118, G, 26, 1.1);
  quad(0.215, 0.34, 0.150, 0.55, 0.157, G, 18, 0.5);
  quad(0.215, 0.44, 0.176, 0.60, 0.180, G, 14, 0.45);
  seg(0.118, G, 0.215, G, 0.9);
  seg(0.215, 0.29, 0.258, 0.325, 0.8);              // helipad spar
  seg(0.258, 0.325, 0.248, 0.345, 0.6);
  for (let y = 0.36; y < G; y += 0.055) seg(0.20, y, 0.216, y, 0.4);

  /* --- Burj Khalifa: stepped taper --- */
  const kx = 0.352;
  const steps = [[0.036, G], [0.036, 0.615], [0.029, 0.615], [0.029, 0.475],
                 [0.023, 0.475], [0.023, 0.355], [0.017, 0.355], [0.017, 0.245],
                 [0.011, 0.245], [0.011, 0.155], [0.005, 0.155], [0.005, 0.075]];
  for (let i = 0; i < steps.length - 1; i++) {
    const [w1, y1] = steps[i], [w2, y2] = steps[i + 1];
    seg(kx - w1, y1, kx - w2, y2, 1.0, 'teal');
    seg(kx + w1, y1, kx + w2, y2, 1.0, 'teal');
    if (w1 !== w2) { seg(kx - w1, y1, kx - w2, y1, 0.8, 'teal'); seg(kx + w1, y1, kx + w2, y1, 0.8, 'teal'); }
  }
  seg(kx, 0.075, kx, 0.018, 0.8, 'teal');           // spire
  for (let y = 0.10; y < G; y += 0.032) {
    const t = Math.max(0, Math.min(1, (y - 0.075) / (G - 0.075)));
    const hw = 0.005 + t * 0.031;
    seg(kx - hw, y, kx + hw, y, 0.35, 'teal');
  }

  /* --- Museum of the Future: the torus --- */
  ell(0.532, 0.545, 0.070, 0.104, -0.22, 76, 1.0, 'teal');
  ell(0.532, 0.545, 0.025, 0.037, -0.22, 40, 0.7, 'teal');
  quad(0.452, G, 0.532, 0.712, 0.612, G, 22, 0.7);  // the mound
  seg(0.478, 0.618, 0.486, 0.752, 0.5); seg(0.586, 0.618, 0.578, 0.752, 0.5);

  /* --- tower cluster --- */
  const tower = (x1, x2, top, apex, gap) => {
    seg(x1, G, x1, top); seg(x2, G, x2, top);
    if (apex) { seg(x1, top, (x1 + x2) / 2, apex, 0.9); seg(x2, top, (x1 + x2) / 2, apex, 0.9); }
    else seg(x1, top, x2, top);
    for (let y = top + gap; y < G; y += gap) seg(x1, y, x2, y, 0.4);
    for (let x = x1 + (x2 - x1) / 4; x < x2; x += (x2 - x1) / 4) seg(x, top, x, G, 0.28);
  };
  tower(0.648, 0.700, 0.415, 0.330, 0.034);
  tower(0.718, 0.764, 0.520, 0.452, 0.034);
  tower(0.808, 0.878, 0.600, null, 0.038);
  tower(0.895, 0.965, 0.678, null, 0.040);

  /* --- terrain contours below the ground line --- */
  for (let i = 0; i < 4; i++) {
    const base = 0.845 + i * 0.037, amp = 0.011 + i * 0.004, ph = i * 1.3;
    let px = -0.02, py = base + Math.sin(ph) * amp;
    for (let x = 0; x <= 1.02; x += 0.02) {
      const y = base + Math.sin(x * 7.5 + ph) * amp + Math.sin(x * 17 + ph) * amp * 0.3;
      seg(px, py, x, y, 0.5); px = x; py = y;
    }
  }

  /* --- survey drone --- */
  const dx = 0.636, dy = 0.152;
  seg(dx - 0.024, dy - 0.014, dx + 0.024, dy - 0.014, 1.0);
  seg(dx - 0.024, dy + 0.014, dx + 0.024, dy + 0.014, 1.0);
  seg(dx - 0.024, dy - 0.014, dx - 0.024, dy + 0.014, 1.0);
  seg(dx + 0.024, dy - 0.014, dx + 0.024, dy + 0.014, 1.0);
  [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => {
    seg(dx + sx * 0.020, dy + sy * 0.010, dx + sx * 0.058, dy + sy * 0.030, 0.7);
    ell(dx + sx * 0.058, dy + sy * 0.030, 0.026, 0.0075, 0, 30, 0.4);
  });
  ell(dx, dy + 0.022, 0.009, 0.009, 0, 20, 0.7, 'teal');   // gimbal

  /* --- GNSS orbit trace and the logo's map pin --- */
  quad(0.46, 0.020, 0.80, 0.115, 1.00, 0.245, 40, 0.4, 'teal');
  const mx0 = 0.885, my0 = 0.215;
  quad(mx0 - 0.016, my0 - 0.004, mx0, my0 - 0.032, mx0 + 0.016, my0 - 0.004, 20, 0.7, 'teal');
  seg(mx0 - 0.016, my0 - 0.004, mx0, my0 + 0.026, 0.7, 'teal');
  seg(mx0 + 0.016, my0 - 0.004, mx0, my0 + 0.026, 0.7, 'teal');
  ell(mx0, my0 - 0.007, 0.0055, 0.0055, 0, 16, 0.5, 'teal');

  return {
    segments: S,
    ground: G,
    beam: { x: dx, y: dy + 0.024, left: 0.520, right: 0.780 },
    targets: [{ x: 0.215, y: 0.255 }, { x: 0.352, y: 0.018 },
              { x: 0.532, y: 0.545 }, { x: 0.700, y: 0.415 }, { x: 0.470, y: G }]
  };
}

document.addEventListener('DOMContentLoaded', () => {

  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const coarsePointer = window.matchMedia('(hover: none), (pointer: coarse)').matches;

  document.querySelectorAll('[data-year]').forEach(el => {
    el.textContent = new Date().getFullYear();
  });

  /* =========================================================
     1. HERO POINT CLOUD
     A sweep line crosses the scene; points behind it resolve
     from raw scattered positions into registered coordinates.
     ========================================================= */
  const canvas = document.getElementById('pointcloud');
  if (canvas) {
    const ctx = canvas.getContext('2d', { alpha: true });
    const scene = buildScene();

    const TONE = {
      pale: [[214, 228, 234], [166, 195, 208]],
      teal: [[18, 187, 180], [86, 209, 202]]
    };

    let points = [], beamPts = [];
    function buildPoints(density) {
      points = [];
      const step = 1 / density;
      scene.segments.forEach(s => {
        const dx = s.x2 - s.x1, dy = s.y2 - s.y1;
        const n = Math.max(1, Math.round(Math.hypot(dx, dy) / step));
        for (let i = 0; i <= n; i++) {
          const t = i / n;
          points.push({
            x: s.x1 + dx * t + (Math.random() - .5) * .005,
            y: s.y1 + dy * t + (Math.random() - .5) * .005,
            rx: (Math.random() - .5) * .26,
            ry: (Math.random() - .5) * .20,
            w: s.w * (.62 + Math.random() * .62),
            c: s.c, k: Math.random(), ph: Math.random() * 6.283
          });
        }
      });
      // LiDAR fan: sparse points inside the drone's cone
      beamPts = [];
      const b = scene.beam, span = scene.ground - b.y;
      for (let i = 0; i < Math.round(density * 0.6); i++) {
        const t = Math.random();
        const x = b.left + (b.right - b.left) * Math.random();
        beamPts.push({ x: b.x + (x - b.x) * t, y: b.y + span * t, t, ph: Math.random() * 6.283 });
      }
    }

    let W = 0, H = 0, dpr = 1;
    function resize() {
      const r = canvas.getBoundingClientRect();
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = r.width; H = r.height;
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      buildPoints(W < 620 ? 170 : (W < 1100 ? 240 : 300));
      const out = document.querySelector('[data-cloud-points]');
      if (out) out.textContent = points.length.toLocaleString();
    }

    const SWEEP_MS = 6000, HOLD_MS = 8000;
    const t0 = performance.now();
    let mx = 0, my = 0, px = 0, py = 0;
    if (!coarsePointer) {
      window.addEventListener('mousemove', e => {
        mx = (e.clientX / window.innerWidth - .5) * 16;
        my = (e.clientY / window.innerHeight - .5) * 10;
      }, { passive: true });
    }
    const easeOut = t => 1 - Math.pow(1 - t, 3);

    // the scene is drawn into a letterboxed box so it never distorts
    function box() {
      const aspect = 1.55;                       // scene w:h
      let bw = W * 0.98, bh = bw / aspect;
      if (bh > H * 0.92) { bh = H * 0.92; bw = bh * aspect; }
      return { x: (W - bw) / 2, y: (H - bh) / 2, w: bw, h: bh };
    }

    function drawTarget(cx, cy, alpha) {
      ctx.save(); ctx.globalAlpha = alpha;
      ctx.strokeStyle = '#C63A33'; ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.moveTo(cx - 8, cy); ctx.lineTo(cx - 3, cy);
      ctx.moveTo(cx + 3, cy); ctx.lineTo(cx + 8, cy);
      ctx.moveTo(cx, cy - 8); ctx.lineTo(cx, cy - 3);
      ctx.moveTo(cx, cy + 3); ctx.lineTo(cx, cy + 8);
      ctx.stroke();
      ctx.fillStyle = '#C63A33';
      ctx.beginPath(); ctx.arc(cx, cy, 1.7, 0, 6.283); ctx.fill();
      ctx.restore();
    }

    function frame(now) {
      const cyc = (now - t0) % (SWEEP_MS + HOLD_MS);
      const sweeping = cyc < SWEEP_MS;
      const sweep = reduceMotion ? 1.5 : (sweeping ? cyc / SWEEP_MS * 1.3 : 1.5);
      px += (mx - px) * .05; py += (my - py) * .05;

      const b = box();
      ctx.clearRect(0, 0, W, H);

      for (let i = 0; i < points.length; i++) {
        const p = points[i];
        const k = reduceMotion ? 1 : Math.max(0, Math.min(1, (sweep - p.x) / 0.18));
        if (k <= 0) continue;
        const e = easeOut(k);
        const drift = reduceMotion ? 0 : Math.sin(now / 1600 + p.ph) * .0011;
        const x = b.x + (p.x + p.rx * (1 - e) + drift) * b.w + px * (.35 + p.k * .65);
        const y = b.y + (p.y + p.ry * (1 - e) + drift) * b.h + py * (.35 + p.k * .65);
        const pal = TONE[p.c] || TONE.pale;
        const c = p.k > .55 ? pal[0] : pal[1];
        const a = (.16 + e * .60) * (.5 + p.k * .5);
        ctx.fillStyle = `rgba(${c[0]},${c[1]},${c[2]},${a.toFixed(3)})`;
        const s = p.w * (1 + (1 - e) * .8);
        ctx.fillRect(x, y, s, s);
      }

      // LiDAR fan, once the sweep has cleared the drone
      const bk = reduceMotion ? 1 : Math.max(0, Math.min(1, (sweep - scene.beam.x) / .14));
      if (bk > 0) {
        for (let i = 0; i < beamPts.length; i++) {
          const q = beamPts[i];
          const pulse = reduceMotion ? .5 : (Math.sin(now / 700 - q.t * 5 + q.ph) * .5 + .5);
          const x = b.x + q.x * b.w + px * .5, y = b.y + q.y * b.h + py * .5;
          ctx.fillStyle = `rgba(18,187,180,${(.05 + pulse * .28 * (1 - q.t * .5)) * bk})`;
          ctx.fillRect(x, y, 1.6, 1.6);
        }
      }

      scene.targets.forEach(t => {
        const k = reduceMotion ? 1 : Math.max(0, Math.min(1, (sweep - t.x) / .12));
        if (k > 0) drawTarget(b.x + t.x * b.w + px, b.y + t.y * b.h + py, k * .85);
      });

      if (sweeping && !reduceMotion && sweep <= 1.08) {
        const lx = b.x + sweep * b.w;
        const g = ctx.createLinearGradient(lx - 46, 0, lx + 6, 0);
        g.addColorStop(0, 'rgba(18,187,180,0)');
        g.addColorStop(1, 'rgba(18,187,180,0.26)');
        ctx.fillStyle = g; ctx.fillRect(lx - 46, 0, 52, H);
        ctx.fillStyle = 'rgba(198,58,51,0.9)'; ctx.fillRect(lx, 0, 1.3, H);
      }

      requestAnimationFrame(frame);
    }

    resize();
    window.addEventListener('resize', resize, { passive: true });
    requestAnimationFrame(frame);
  }

  /* =========================================================
     2. RETICLE CURSOR
     ========================================================= */
  const reticle = document.getElementById('reticle');
  const coordEl = reticle ? reticle.querySelector('.coord') : null;
  if (reticle && coordEl && !coarsePointer && !reduceMotion) {
    window.addEventListener('mousemove', (e) => {
      reticle.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`;
      coordEl.textContent =
        `E ${String(e.clientX).padStart(4, '0')}  N ${String(e.clientY).padStart(4, '0')}`;
      const el = document.elementFromPoint(e.clientX, e.clientY);
      const dark = el && el.closest('.scan-hero, .masthead, .statement, .section--navy, .site-header, .site-footer, .instrument-visual, .contact-info');
      reticle.classList.toggle('dark', !!dark);
    }, { passive: true });

    const lockOn = 'a, button, .card, .industry-cell, .tab-btn, input, textarea, select, .btn, .sector-row, [role="button"]';
    document.addEventListener('mouseover', e => {
      if (e.target.closest && e.target.closest(lockOn)) reticle.classList.add('lock');
    });
    document.addEventListener('mouseout', e => {
      if (e.target.closest && e.target.closest(lockOn)) reticle.classList.remove('lock');
    });
    document.addEventListener('mouseleave', () => {
      reticle.style.transform = 'translate(-200px,-200px)';
    });
  } else if (reticle) {
    reticle.style.display = 'none';
    document.body.style.cursor = 'auto';
  }

  /* =========================================================
     3. RANGING-POLE SCROLL GAUGE
     ========================================================= */
  const poleMarker = document.querySelector('#pole .marker');
  const poleRL = document.querySelector('#pole .rl');
  const RL_TOP = 1042.60, RL_SPAN = 38.15;
  function updatePole() {
    if (!poleMarker) return;
    const doc = document.documentElement;
    const st = window.scrollY || doc.scrollTop;
    const sh = (doc.scrollHeight - doc.clientHeight) || 1;
    const pct = Math.min(1, Math.max(0, st / sh));
    poleMarker.style.top = `${pct * 100}%`;
    if (poleRL) {
      poleRL.textContent = `RL ${(RL_TOP - pct * RL_SPAN).toFixed(2)}`;
      poleRL.style.top = `${pct * 100}%`;
    }
  }
  window.addEventListener('scroll', updatePole, { passive: true });
  window.addEventListener('resize', updatePole);
  updatePole();

  /* =========================================================
     4. SCROLL REVEALS
     ========================================================= */
  const revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && revealEls.length && !reduceMotion) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('in'));
  }

  /* =========================================================
     5. METHOD TABS
     ========================================================= */
  const tabBtns = Array.from(document.querySelectorAll('.tab-btn'));
  if (tabBtns.length) {
    const activate = (btn) => {
      const target = btn.getAttribute('data-tab');
      tabBtns.forEach(b => {
        const on = b === btn;
        b.classList.toggle('active', on);
        b.setAttribute('aria-selected', on ? 'true' : 'false');
        b.tabIndex = on ? 0 : -1;
      });
      document.querySelectorAll('.tab-panel').forEach(p => {
        const on = p.getAttribute('data-panel') === target;
        p.classList.toggle('active', on); p.hidden = !on;
      });
    };
    tabBtns.forEach((btn, i) => {
      btn.addEventListener('click', () => activate(btn));
      btn.addEventListener('keydown', e => {
        let next = null;
        if (e.key === 'ArrowRight') next = tabBtns[(i + 1) % tabBtns.length];
        if (e.key === 'ArrowLeft') next = tabBtns[(i - 1 + tabBtns.length) % tabBtns.length];
        if (e.key === 'Home') next = tabBtns[0];
        if (e.key === 'End') next = tabBtns[tabBtns.length - 1];
        if (next) { e.preventDefault(); activate(next); next.focus(); }
      });
    });
  }

  /* =========================================================
     6. MOBILE NAV
     ========================================================= */
  const navToggle = document.querySelector('.navtoggle');
  const mobileNav = document.getElementById('mobilenav');
  if (navToggle && mobileNav) {
    navToggle.addEventListener('click', () => {
      const open = mobileNav.classList.toggle('open');
      navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    mobileNav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      mobileNav.classList.remove('open');
      navToggle.setAttribute('aria-expanded', 'false');
    }));
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && mobileNav.classList.contains('open')) {
        mobileNav.classList.remove('open');
        navToggle.setAttribute('aria-expanded', 'false');
        navToggle.focus();
      }
    });
  }

  /* =========================================================
     7. CONTACT FORM — front end only, wire up your handler
     ========================================================= */
  const form = document.getElementById('contact-form');
  if (form) {
    const status = form.querySelector('.form-status');
    form.addEventListener('submit', e => {
      e.preventDefault();
      const btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.textContent = 'Request sent'; btn.disabled = true; }
      if (status) status.textContent = 'Thanks — we’ll reply within one business day.';
    });
  }

});
