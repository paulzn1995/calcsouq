// Shared helpers: formatting, remembered inputs, year.
(() => {
  document.documentElement.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const h = document.querySelector('header.top');
  const onScroll = () => h && h.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (!reduce) {
  // Desktop ambience: drifting math symbols and parallax hero art
  {
    const fx = document.createElement('div'); fx.className = 'bgfx'; fx.setAttribute('aria-hidden', 'true');
    const sy = ['%', '+', '÷', '×', '=', '∑', '$', '€', '₹', '¥', '£', '√', 'π', '%', '+', '−', '∞', '¢'];
    (innerWidth < 900 ? sy.slice(0, 9) : sy).forEach((c, i) => { const e = document.createElement('span'); e.textContent = c;
      e.style.cssText = `left:${(i * 53 + 7) % 100}vw;--s:${18 + (i * 7) % 26}px;--t:${45 + (i * 11) % 40}s;--dl:-${(i * 13) % 60}s;--x:${((i % 5) - 2) * 6}vw;--r:${((i % 7) - 3) * 30}deg`;
      fx.appendChild(e); });
    document.body.appendChild(fx);
    const art = document.querySelector('.hero-art');
    if (art) {
      const ls = [...art.querySelectorAll('.pl')];
      addEventListener('pointermove', e => { const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
        ls.forEach(l => { const d = +l.dataset.d || 10; l.style.transform = `translate(${x * d}px,${y * d}px)`; }); }, { passive: true });
      const keys = [...art.querySelectorAll('.key')]; let k = 0;
      setInterval(() => { keys.forEach(x => x.classList.remove('on')); if (keys.length) keys[(k = (k * 7 + 3) % keys.length)].classList.add('on'); }, 650);
    }
  }
  }
  if (reduce || !('IntersectionObserver' in window)) return;
  const els = [...document.querySelectorAll('main .grid > *, main .tool, main .group-title, main article > h2, main article > h3, main .faq, main .stall, main .related > h2, main .install, main .share')];
  els.forEach(el => { el.classList.add('rv'); const g = el.parentElement; if (g && g.classList.contains('grid')) el.style.setProperty('--d', (([...g.children].indexOf(el) % 3) * 0.07) + 's'); });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
  els.forEach(el => { const r = el.getBoundingClientRect(); if (r.top < innerHeight) el.classList.add('in'); else io.observe(el); });
})();
(() => {
  document.addEventListener('click', e => { document.querySelectorAll('details.lang[open]').forEach(d => { if (!d.contains(e.target)) d.removeAttribute('open'); }); });
  const L = document.documentElement.lang;
  const M = { hi: ['यह पेज हिन्दी में भी उपलब्ध है।', 'हिन्दी में खोलें'], zh: ['本页面有中文版。', '切换到中文'], ru: ['Эта страница есть на русском языке.', 'Открыть на русском'], ml: ['ഈ പേജ് മലയാളത്തിലും ലഭ്യമാണ്.', 'മലയാളത്തിൽ തുറക്കുക'] };
  let seen = '';
  try { seen = localStorage.getItem('calcsouq:langbar') || ''; } catch (e) {}
  const pref = (navigator.languages || [navigator.language || '']).map(x => String(x).slice(0, 2).toLowerCase());
  const c = pref.find(x => M[x]);
  if (!c || c === L || seen === c || (L !== 'en' && pref[0] === L)) return;
  const alt = document.querySelector(`link[rel="alternate"][hreflang="${c}"]`);
  const href = alt ? new URL(alt.href).pathname : '/' + c + '/';
  const bar = document.createElement('div'); bar.className = 'langbar'; bar.lang = c;
  bar.innerHTML = `<div class="wrap"><span>🌐 ${M[c][0]}</span><a class="go" href="${href}">${M[c][1]} →</a><button type="button" aria-label="Close">×</button></div>`;
  bar.querySelector('button').onclick = () => { bar.remove(); try { localStorage.setItem('calcsouq:langbar', c); } catch (e) {} };
  const h = document.querySelector('header.top'); if (h) h.after(bar);
})();
window.F = (n, d = 2) => (Number.isFinite(n) ? n : 0).toLocaleString('en-IN', { minimumFractionDigits: d, maximumFractionDigits: d });
window.FX = (n, d = 2) => (Number.isFinite(n) ? n : 0).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
window.$ = id => document.getElementById(id);
window.V = id => parseFloat(String($(id).value).replace(/,/g, '')) || 0;
(() => {
  const key = 'calcsouq:' + location.pathname;
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) {}
  document.querySelectorAll('.inputs input, .inputs select').forEach(el => {
    if (el.id && saved[el.id] != null) { if (el.type === 'checkbox') el.checked = saved[el.id]; else el.value = saved[el.id]; }
    el.addEventListener('input', () => {
      saved[el.id] = el.type === 'checkbox' ? el.checked : el.value;
      try { localStorage.setItem(key, JSON.stringify(saved)); } catch (e) {}
    });
  });
  window.seg = (groupId, onChange) => {
    const g = $(groupId), btns = [...g.querySelectorAll('button')];
    let v = saved[groupId] || btns.find(b => b.getAttribute('aria-pressed') === 'true').dataset.v;
    const set = val => { v = val; btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v)); saved[groupId] = v; try { localStorage.setItem(key, JSON.stringify(saved)); } catch (e) {} onChange(v); };
    btns.forEach(b => b.addEventListener('click', () => set(b.dataset.v)));
    btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v));
    return () => v;
  };
  document.querySelectorAll('.yr').forEach(e => e.textContent = new Date().getFullYear());
  // result numbers glide in when they change
  const bigObs = new MutationObserver(ms => ms.forEach(m => { const el = m.target.nodeType === 1 ? m.target.closest('.big') : m.target.parentElement && m.target.parentElement.closest('.big'); if (el) { el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop'); } }));
  document.querySelectorAll('.big').forEach(b => bigObs.observe(b, { childList: true, characterData: true, subtree: true }));
  // label table cells for the stacked phone layout
  const label = () => document.querySelectorAll('.stack').forEach(t => { const h = [...t.querySelectorAll('thead th')].map(x => x.textContent); t.querySelectorAll('tbody tr').forEach(r => [...r.cells].forEach((c, i) => c.dataset.l = h[i] || '')); });
  label(); const stackObs = new MutationObserver(label); document.querySelectorAll('.stack tbody').forEach(b => stackObs.observe(b, { childList: true }));
  // share bar: WhatsApp, native share, copy link
  const shareText = () => { const h = document.querySelector('h1'), b = document.querySelector('.big'), l = document.querySelector('.big-label');
    return (b && b.textContent.trim() && b.textContent.trim() !== '—' ? `${h ? h.textContent.trim() : 'CalcSouq'}: ${l ? l.textContent.trim() + ' ' : ''}${b.textContent.trim()}. Try yours: ` : `${document.title}: `) + location.origin + location.pathname; };
  const wa = document.querySelector('.share .wa');
  const syncWa = () => { if (wa) wa.href = 'https://wa.me/?text=' + encodeURIComponent(shareText()); };
  syncWa(); const waObs = new MutationObserver(syncWa); document.querySelectorAll('.big').forEach(b => waObs.observe(b, { childList: true, characterData: true, subtree: true }));
  const nat = document.querySelector('.share .native');
  if (nat) { if (!navigator.share) nat.hidden = true; nat.addEventListener('click', () => navigator.share({ title: document.title, text: shareText(), url: location.href }).catch(() => {})); }
  const cp = document.querySelector('.share .copy');
  if (cp) cp.addEventListener('click', () => { (navigator.clipboard ? navigator.clipboard.writeText(location.href) : Promise.reject()).then(() => { cp.lastChild.textContent = 'Link copied'; setTimeout(() => cp.lastChild.textContent = 'Copy link', 1800); }).catch(() => { cp.lastChild.textContent = location.href; }); });
  // installable app
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('/sw.js').catch(() => {});
  let deferred; const ib = document.querySelector('.install');
  const ua = navigator.userAgent;
  const isIOS = /iphone|ipad|ipod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const standalone = navigator.standalone || matchMedia('(display-mode: standalone)').matches;
  const inApp = /FBAN|FBAV|Instagram|Line\/|Twitter|LinkedInApp|Snapchat|musical_ly|TikTok|GSA\//i.test(ua);
  const otherIOS = /CriOS|FxiOS|EdgiOS/i.test(ua);
  const SHARE = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" style="vertical-align:-5px"><path d="M12 3v12M7.5 7.5 12 3l4.5 4.5M5 11v8a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function sheet() {
    let steps, title = 'Add CalcSouq to your home screen';
    if (isIOS && inApp) steps = ['Tap <b>•••</b> or <b>⋯</b> at the top right of this screen.', 'Choose <b>Open in browser</b> (or <b>Open in Safari</b>).', 'In Safari, tap ' + SHARE + ' <b>Share</b>, then <b>Add to Home Screen</b>.'];
    else if (isIOS && otherIOS) steps = ['Tap ' + SHARE + ' <b>Share</b> in the address bar.', 'Tap <b>Add to Home Screen</b>. (If you don’t see it, open this page in Safari.)', 'Tap <b>Add</b>.'];
    else if (isIOS) steps = ['Tap ' + SHARE + ' <b>Share</b> at the bottom of Safari (top right on iPad).', 'Scroll down and tap <b>Add to Home Screen</b>.', 'Tap <b>Add</b>. CalcSouq now opens like an app.'];
    else steps = ['Open your browser menu <b>⋮</b>.', 'Tap <b>Install app</b> or <b>Add to Home screen</b>.', 'Confirm. CalcSouq now opens like an app.'];
    const bg = document.createElement('div'); bg.className = 'a2hs';
    bg.innerHTML = `<div class="a2hs-in" role="dialog" aria-modal="true" aria-label="${title}"><button type="button" class="x" aria-label="Close">×</button><b class="t">${title}</b><ol>${steps.map(x => `<li>${x}</li>`).join('')}</ol>${isIOS && !inApp && !otherIOS && !/ipad/i.test(ua) && navigator.maxTouchPoints > 0 ? '<div class="arrow">↓</div>' : ''}</div>`;
    const close = () => bg.remove(); bg.addEventListener('click', e => { if (e.target === bg || e.target.classList.contains('x')) close(); });
    document.body.appendChild(bg);
  }
  window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); deferred = e; if (ib && !standalone) ib.classList.add('show'); });
  if (ib) {
    if (standalone) ib.classList.remove('show');
    else if (isIOS) { ib.classList.add('show'); const b = ib.querySelector('button'); b.hidden = false; b.textContent = 'How to add'; }
    ib.querySelector('button').addEventListener('click', () => { if (deferred) { deferred.prompt(); deferred.userChoice.finally(() => { deferred = null; ib.classList.remove('show'); }); } else sheet(); });
  }
  // site search (index built at deploy time)
  let IDX = null; const esc = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const load = () => IDX ? Promise.resolve(IDX) : fetch('/search-index.json').then(r => r.json()).then(j => (IDX = j));
  document.querySelectorAll('.search').forEach(box => {
    const inp = box.querySelector('input'), res = box.querySelector('.results'); let sel = 0;
    const run = () => load().then(ix => {
      const q = inp.value.trim().toLowerCase(); if (!q) { res.classList.remove('open'); return; }
      const ws = q.split(/\s+/);
      // rank: word-start match in the title > inside the title > word-start in keywords > anywhere; prefer pages in the current language
      const L = (document.documentElement.lang || 'en').slice(0, 2), other = /^\/(hi|zh|ru|ml)\//;
      const ws0 = ws.map(w => new RegExp('(^|[^a-z0-9])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')));
      const hits = ix.map(it => { const t = it.t.toLowerCase(), hay = (it.t + ' ' + it.k + ' ' + it.d).toLowerCase(); let sc = 0;
          for (let i = 0; i < ws.length; i++) { const w = ws[i]; if (!hay.includes(w)) return null; sc += ws0[i].test(t) ? 6 : t.includes(w) ? 2 : ws0[i].test(hay) ? 2 : 1; }
          const inLang = L === 'en' ? !other.test(it.u) : it.u.startsWith('/' + L + '/');
          return [sc + (it.c === 'Calculator' ? 1 : 0) + (inLang ? 2 : 0), it]; })
        .filter(Boolean).sort((a, b) => b[0] - a[0]).slice(0, 8).map(x => x[1]);
      sel = 0;
      res.innerHTML = hits.length ? hits.map((h, i) => `<a href="${h.u}"${i ? '' : ' class="sel"'}>${esc(h.t)}<small>${h.c} · ${esc(h.d)}</small></a>`).join('') : '<p>No matches. Try "gratuity", "gold", "EMI" or "lot size".</p>';
      res.classList.add('open');
    }).catch(() => {});
    inp.addEventListener('input', run);
    inp.addEventListener('focus', () => { load().catch(() => {}); if (inp.value) run(); });
    inp.addEventListener('keydown', e => {
      const as = [...res.querySelectorAll('a')];
      if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && as.length) { e.preventDefault(); as[sel] && as[sel].classList.remove('sel'); sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + as.length) % as.length; as[sel].classList.add('sel'); }
      if (e.key === 'Enter' && as[sel]) { e.preventDefault(); location.href = as[sel].href; }
      if (e.key === 'Escape') res.classList.remove('open');
    });
    document.addEventListener('click', e => { if (!box.contains(e.target)) res.classList.remove('open'); });
  });
  document.querySelectorAll('.print').forEach(b => b.addEventListener('click', () => { try { window.print(); } catch (e) {} }));
  document.querySelectorAll('.fb button').forEach(b => b.addEventListener('click', () => { b.parentElement.innerHTML = 'Thanks for the feedback. Spotted a mistake? Email contact@calcsouq.com.'; }));
})();
// Winter theme, December to February: snow falls, piles up at the bottom of the screen, and slides when the
// phone is tilted or shaken, or when the page is swiped. Off switch in the footer.
(() => {
  if (![11, 0, 1].includes(new Date().getMonth())) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const KEY = 'calcsouq:snow', get = (st, k) => { try { return window[st].getItem(k); } catch (e) { return null; } }, set = (st, k, v) => { try { window[st].setItem(k, v); } catch (e) {} };
  let on = get('localStorage', KEY) !== 'off', S = null;
  const DM = window.DeviceMotionEvent, ios = /iP(hone|ad|od)/.test(navigator.userAgent) || (/Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1),
    ask = ios && DM && typeof DM.requestPermission === 'function'; // iPhone: tilt needs a tap and a yes. Android does not ask
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  function Snow() {
    const mk = c => { const e = document.createElement('canvas'); e.className = c; e.setAttribute('aria-hidden', 'true'); document.body.appendChild(e); return e; };
    const back = mk('snow'), front = mk('snowpile'), g = back.getContext('2d'), f = front.getContext('2d'), BH = 200, DX = 5;
    let W = 0, H = 0, N = 0, h, u, flakes = [], bits = [], grains = [], dark = false, last = 0, raf = 0, dead = false, frame = 0;
    let tilt = 0, target = 0, push = 0, CAP = 30;
    const flake = y => { const z = Math.random(); return { x: Math.random() * W, y: y === undefined ? Math.random() * H : y, z, r: 1.2 + z * 2.8, v: 34 + z * 62, p: Math.random() * 6.3 }; };
    const mean = () => { let t = 0; for (let i = 0; i < N; i++) t += h[i]; return t / N; };
    const size = () => {
      const w = document.documentElement.clientWidth, hh = innerHeight; if (w === W && hh === H) return;
      const d = Math.min(devicePixelRatio || 1, 2), grew = w !== W, m = N ? mean() : clamp(parseFloat(get('sessionStorage', 'calcsouq:pile')) || 7, 0, 34);
      W = w; H = hh; back.width = W * d; back.height = H * d; front.width = W * d; front.height = BH * d;
      g.setTransform(d, 0, 0, d, 0, 0); f.setTransform(d, 0, 0, d, 0, 0);
      if (!grew) return;
      N = Math.ceil(W / DX); h = new Float32Array(N); u = new Float32Array(N + 1); CAP = W < 700 ? 30 : 36;
      const a = Math.random() * 6; for (let i = 0; i < N; i++) h[i] = Math.max(1, m * (1 + .28 * Math.sin(i / 9 + a) + .16 * Math.sin(i / 3.7 + 2 * a)));
      flakes = Array.from({ length: Math.round(clamp(W * H / 4200, 70, 190)) }, () => flake());
      grains = Array.from({ length: Math.round(W / 6) }, () => ({ x: Math.random() * W, q: Math.random(), s: .6 + Math.random() * 1.1 }));
    };
    const add = (x, m) => { const i = clamp(Math.floor(x / DX), 0, N - 1); h[i] += m * .5; h[Math.max(0, i - 1)] += m * .25; h[Math.min(N - 1, i + 1)] += m * .25; };
    // The pile stays put while the phone is level. Tilted, it breaks loose, slides downhill and pours off the edge of the screen.
    const slide = dt => {
      const G = 2600, F = tilt + push, hold = Math.abs(F) > .1 ? .03 : .3;
      for (let i = 1; i < N; i++) {
        const drive = F - (h[i] - h[i - 1]) / DX;
        if (Math.abs(u[i]) < 6 && Math.abs(drive) < hold) { u[i] = 0; continue; }
        u[i] = clamp((u[i] + G * (drive - (u[i] ? Math.sign(u[i]) : Math.sign(drive)) * hold * .45) * dt) * (1 - 4.2 * dt), -520, 520);
      }
      u[N] = F > .1 ? Math.min(560, Math.max(u[N - 1] * 1.3, F * 700)) : 0; u[0] = F < -.1 ? Math.max(-560, Math.min(u[1] * 1.3, F * 700)) : 0; // open edges
      h[N - 1] -= Math.min(h[N - 1] * .45, u[N] * h[N - 1] * dt / DX); h[0] -= Math.min(h[0] * .45, -u[0] * h[0] * dt / DX);
      for (let i = 1; i < N; i++) { const from = u[i] > 0 ? i - 1 : i, to = u[i] > 0 ? i : i - 1, q = Math.min(h[from] * .45, Math.abs(u[i]) * h[from] * dt / DX); h[from] -= q; h[to] += q; }
    };
    const toss = (amount, vx) => { // a jolt throws loose snow off the top
      const n = Math.min(26, Math.round(amount * 26));
      for (let k = 0; k < n && bits.length < 160; k++) { const x = Math.random() * W, i = clamp(Math.floor(x / DX), 0, N - 1); if (h[i] < 5) continue;
        const m = Math.min(h[i] * .3, 1.6); h[i] -= m; bits.push({ x, y: H - h[i], vx: vx + (Math.random() - .5) * 120, vy: -(70 + Math.random() * 210) * (.5 + amount * .6), r: 1 + Math.random() * 2, m }); }
    };
    const dot = (c, x, y, r) => { c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); };
    const step = t => {
      if (dead) return; raf = requestAnimationFrame(step);
      const dt = Math.min(.12, (t - last) / 1000 || 0); last = t; frame++; // real time, even on a slow phone
      if (frame % 60 === 1) {
        dark = +getComputedStyle(document.body).backgroundColor.match(/\d+/)[0] < 100;
        const ad = [...document.querySelectorAll('ins.adsbygoogle')].some(e => { const r = e.getBoundingClientRect(); return r.height > 20 && r.bottom > H - 90 && r.top < H; });
        front.style.opacity = ad ? 0 : 1; // never cover an advert
        set('sessionStorage', 'calcsouq:pile', mean().toFixed(1));
      }
      tilt += (target - tilt) * Math.min(1, dt * 9); push *= Math.exp(-dt * 5);
      const sub = Math.max(1, Math.ceil(dt / .008)); for (let k = 0; k < sub; k++) slide(dt / sub);
      const m = mean(); if (m > CAP) { const k = CAP / m; for (let i = 0; i < N; i++) h[i] *= k; }
      g.clearRect(0, 0, W, H); f.clearRect(0, 0, W, BH);
      const col = dark ? '232,240,255' : '136,168,214', wind = Math.sin(t / 7000) * 16 + (tilt + push) * 240, top = H - BH;
      for (const q of flakes) {
        q.y += q.v * dt; q.x += (Math.sin(t / 1300 + q.p) * 14 + wind) * (.4 + q.z * .6) * dt;
        if (q.x < -6) q.x = W + 5; else if (q.x > W + 6) q.x = -5;
        if (q.y >= H - h[clamp(Math.floor(q.x / DX), 0, N - 1)]) { add(q.x, q.r * q.r * .75); Object.assign(q, flake(-8)); continue; }
        const c = q.y > top ? f : g; c.fillStyle = `rgba(${col},${.4 + q.z * .5})`; dot(c, q.x, c === f ? q.y - top : q.y, q.r);
      }
      const y = i => BH - Math.min(BH - 4, (h[Math.max(0, i - 1)] + 2 * h[i] + h[Math.min(N - 1, i + 1)]) / 4);
      const line = () => { f.moveTo(0, y(0)); for (let i = 0; i < N - 1; i++) f.quadraticCurveTo((i + .5) * DX, y(i), (i + 1) * DX, (y(i) + y(i + 1)) / 2); f.lineTo(W, y(N - 1)); };
      const gr = f.createLinearGradient(0, BH - 80, 0, BH); gr.addColorStop(0, '#ffffff'); gr.addColorStop(1, dark ? '#b4c8e6' : '#d6e3f5');
      f.save(); f.shadowColor = dark ? 'rgba(170,200,255,.35)' : 'rgba(60,95,150,.42)'; f.shadowBlur = 7; f.shadowOffsetY = -1;
      f.beginPath(); line(); f.lineTo(W, BH + 9); f.lineTo(0, BH + 9); f.closePath(); f.fillStyle = gr; f.fill(); f.restore();
      f.fillStyle = 'rgba(120,152,200,.4)'; // grains ride with the snow, so you can see it move
      for (const a of grains) { const i = clamp(Math.floor(a.x / DX), 0, N - 1); a.x += u[i] * dt; if (a.x < 0 || a.x > W) a.x = Math.random() * W; if (h[i] > 6) dot(f, a.x, BH - h[i] * (.12 + a.q * .68), a.s); }
      bits = bits.filter(b => { b.vy += 620 * dt; b.x += b.vx * dt; b.y += b.vy * dt; if (b.x < 0 || b.x > W) return false; const i = clamp(Math.floor(b.x / DX), 0, N - 1);
        if (b.vy > 0 && b.y >= H - h[i]) { add(b.x, b.m); return false; }
        f.fillStyle = dark ? 'rgba(255,255,255,.95)' : 'rgba(150,180,222,.95)'; dot(f, b.x, b.y - top, b.r); return true; });
    };
    // Phone tilt and shake: sideways pull of gravity along the screen (iPhone reports the opposite sign)
    let prev = 0;
    const motion = e => { const a = e.accelerationIncludingGravity; if (!a || a.x === null) return;
      const s = ios ? 1 : -1, o = ((screen.orientation && screen.orientation.angle) || 0) * Math.PI / 180, x = s * (a.x * Math.cos(o) - a.y * Math.sin(o)) / 9.81;
      target = Math.abs(x) < .13 ? 0 : // a hand is never perfectly level
        clamp(x * 2, -1, 1);
      if (Math.abs(x - prev) > .55) toss(Math.min(1, Math.abs(x - prev)), x * 160); prev = x; };
    // Swiping: sideways finger movement pushes the snow, a fast scroll shakes it
    let tx = null, sy = scrollY, st = 0;
    const move = e => { const p = e.touches ? e.touches[0] : e; if (!e.touches && e.clientY < H - 110) { tx = null; return; } if (tx !== null) push = clamp(push + (p.clientX - tx) / 90, -1.1, 1.1); tx = p.clientX; };
    const up = () => { tx = null; };
    const scroll = () => { const n = performance.now(), d = scrollY - sy, v = d / Math.max(16, n - st); sy = scrollY; st = n;
      if (Math.abs(v) > .5) { toss(Math.min(1, Math.abs(v) / 5), 0); push = clamp(push + (Math.sin(n / 260) >= 0 ? 1 : -1) * Math.min(.22, Math.abs(v) / 14), -1.1, 1.1); } };
    const L = [['resize', size], ['devicemotion', motion], ['touchmove', move], ['touchend', up], ['mousemove', move], ['scroll', scroll]];
    size(); L.forEach(([n, fn]) => addEventListener(n, fn, { passive: true })); raf = requestAnimationFrame(step);
    this.stop = () => { dead = true; cancelAnimationFrame(raf); L.forEach(([n, fn]) => removeEventListener(n, fn)); back.remove(); front.remove(); };
    this.profile = () => Array.from(h);
  }

  const start = () => { if (!S) { S = new Snow(); window.__snow = S; } }, stop = () => { if (S) { S.stop(); S = null; } };
  let chip = null, tiltBtn = null;
  const allow = () => DM.requestPermission().then(r => { set('sessionStorage', 'calcsouq:tilt', r); if (r === 'granted') { if (chip) chip.remove(); if (tiltBtn) tiltBtn.remove(); } else if (chip) chip.remove(); }).catch(() => {});
  const btn = (cls, text, fn) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'snow-btn ' + cls; b.textContent = text; b.addEventListener('click', fn); return b; };
  const foot = document.querySelector('footer.site .wrap');
  if (foot) {
    const lab = () => on ? '❄ Turn snow off' : '❄ Turn snow on';
    const b = btn('snow-toggle', lab(), () => { on = !on; set('localStorage', KEY, on ? 'on' : 'off'); on ? start() : stop(); if (chip) chip.remove(); b.textContent = lab(); });
    foot.appendChild(b);
    if (ask) { tiltBtn = btn('', 'Tilt phone to slide the snow', allow); foot.appendChild(tiltBtn); }
  }
  if (!on) return;
  start();
  if (ask) {
    const t = get('sessionStorage', 'calcsouq:tilt');
    if (t === 'granted') addEventListener('touchend', allow, { once: true }); // already agreed: re-arm on this page
    else if (!t) { chip = btn('snow-chip', '❄ Tap, then tilt your phone', allow); document.body.appendChild(chip); setTimeout(() => chip.remove(), 15000); }
  }
})();
