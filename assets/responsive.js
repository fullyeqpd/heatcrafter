/* Shared behavior for the tablet/phone navigation. */
(() => {
  const toggle = document.querySelector('.hc-menu-toggle');
  const menu = document.getElementById('hc-mobile-nav');
  if (!toggle || !menu) return;
  const setOpen = open => {
    toggle.setAttribute('aria-expanded', String(open));
    menu.hidden = !open;
    toggle.firstChild.textContent = open ? 'Close ' : 'Menu ';
  };
  toggle.addEventListener('click', () => setOpen(menu.hidden));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !menu.hidden) {
      setOpen(false);
      toggle.focus();
    }
  });
  matchMedia('(min-width: 1400px)').addEventListener('change', e => {
    if (e.matches) setOpen(false);
  });
  // Existing exported navigation uses click targets. Add keyboard access.
  document.querySelectorAll('[data-hc-link]').forEach(el => {
    if (el.closest('a,button') || el.querySelector('a,button,[data-hc-link]')) return;
    el.setAttribute('role', 'link');
    el.tabIndex = 0;
    el.addEventListener('keydown', event => {
      if (event.key === 'Enter') { event.preventDefault(); el.click(); }
    });
  });
})();

/* Illuminate the original rays in both marks; the bear and lettering stay still. */
(() => {
  const marks = document.querySelectorAll('[data-pencil-name="Header"] [data-pencil-name="LogoMark"], [data-pencil-name="FooterLogoImg"]');
  const inkSource = new URL('../images/hc-mark-ink.png', document.currentScript.src).href;
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)');
  marks.forEach((mark, index) => {
    if (mark.querySelector('.hc-logo-fire')) return;
    const footer = mark.dataset.pencilName === 'FooterLogoImg';
    const id = `hc-fire-${index}`;
    // The footer artwork uses the same mark, offset 200px within its wordmark.
    mark.insertAdjacentHTML('beforeend', `
      <svg class="hc-logo-fire" viewBox="${footer ? '0 0 834 674' : '0 0 413 466'}" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <filter id="${id}-ray-contrast" color-interpolation-filters="sRGB">
            <feComponentTransfer>
              <feFuncR type="linear" slope="10" intercept="-1.2"/>
              <feFuncG type="linear" slope="10" intercept="-1.2"/>
              <feFuncB type="linear" slope="10" intercept="-1.2"/>
              <feFuncA type="linear" slope="5" intercept="0"/>
            </feComponentTransfer>
            <feComponentTransfer>
              <feFuncR type="gamma" amplitude="1" exponent=".3" offset="0"/>
              <feFuncG type="gamma" amplitude="1" exponent=".3" offset="0"/>
              <feFuncB type="gamma" amplitude="1" exponent=".3" offset="0"/>
            </feComponentTransfer>
          </filter>
          <mask id="${id}-ray-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="413" height="466" style="mask-type:luminance">
            <image href="${inkSource}" width="413" height="466" filter="url(#${id}-ray-contrast)"/>
          </mask>
          <radialGradient id="${id}-ray-color" cx="29.8%" cy="40%" r="82%">
            <stop offset="0" stop-color="#FFF5BE"/>
            <stop offset=".35" stop-color="#FFD25D"/>
            <stop offset="1" stop-color="#E79B30"/>
          </radialGradient>
          <radialGradient id="${id}-halo">
            <stop offset="0" stop-color="#FFF1A6" stop-opacity="1"/>
            <stop offset=".42" stop-color="#FFC34D" stop-opacity=".65"/>
            <stop offset="1" stop-color="#FFC34D" stop-opacity="0"/>
          </radialGradient>
          <linearGradient id="${id}-color" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#FFF4BF"/>
            <stop offset=".5" stop-color="#FFD05D"/>
            <stop offset="1" stop-color="#EF922C"/>
          </linearGradient>
        </defs>
        <g transform="${footer ? 'translate(200 0)' : 'translate(0 0)'}">
          <rect class="hc-logo-rays" width="413" height="466" fill="url(#${id}-ray-color)" mask="url(#${id}-ray-mask)"/>
          <ellipse class="hc-logo-halo" cx="121" cy="184" rx="90" ry="96" fill="url(#${id}-halo)"/>
          <path class="hc-logo-flame" fill="url(#${id}-color)" d="M122 213 C108 213 102 203 104 189 C101 178 110 165 116 158 C113 153 115 148 117 145 C124 151 127 158 126 165 C131 162 132 158 131 154 C134 167 144 178 144 191 C146 204 136 213 122 213 Z"/>
          <path class="hc-logo-core" fill="#FFF9DC" d="M121 208 C112 204 113 196 117 190 C121 184 122 180 121 176 C131 184 128 190 132 195 C136 202 129 209 121 208 Z"/>
        </g>
      </svg>`);
    mark.classList.add('hc-logo-lit');
    let timer;
    const ignite = () => {
      if (reduceMotion.matches || mark.classList.contains('hc-logo-igniting')) return;
      mark.classList.add('hc-logo-igniting');
      timer = setTimeout(() => mark.classList.remove('hc-logo-igniting'), 3600);
    };
    const stop = () => {
      clearTimeout(timer);
      mark.classList.remove('hc-logo-igniting');
    };
    reduceMotion.addEventListener('change', () => { if (reduceMotion.matches) stop(); });
    const hoverTarget = footer ? mark : mark.closest('[data-pencil-name="Logo"]');
    const focusTarget = mark.closest(footer ? '[data-pencil-name="FooterBrand"]' : '[data-pencil-name="Logo"]');
    hoverTarget?.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') ignite(); });
    focusTarget?.addEventListener('focusin', ignite);
    if ('IntersectionObserver' in window) {
      const observer = new IntersectionObserver(entries => {
        if (entries.some(entry => entry.isIntersecting)) {
          ignite();
          observer.disconnect();
        }
      }, {threshold: .35});
      observer.observe(mark);
    } else {
      ignite();
    }
  });
})();

/* Site search: header button opens a dialog that searches assets/search-index.json
   (built by tools/build-search-index.py). Shortcuts: "/" or Ctrl/Cmd+K. ?q= opens it prefilled. */
(() => {
  const header = document.querySelector('[data-pencil-name="Header"]');
  const script = document.currentScript;
  if (!header || !script) return;
  const root = new URL('../', script.src);
  const indexUrl = new URL('search-index.json?v=' + (new URL(script.src).searchParams.get('v') || ''), script.src);
  const esc = s => s.replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'})[c]);
  const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const icon = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>';

  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'hc-search-toggle';
  button.setAttribute('aria-label', 'Search the site');
  button.setAttribute('aria-haspopup', 'dialog');
  button.innerHTML = icon;
  const right = header.querySelector('[data-pencil-name="HeaderRight"]');
  const phone = matchMedia('(max-width:599px)');
  const place = () => {
    if (!phone.matches && right) right.prepend(button);
    else header.insertBefore(button, header.querySelector('.hc-menu-toggle'));
  };
  place();
  phone.addEventListener('change', place);

  const dialog = document.createElement('div');
  dialog.className = 'hc-search';
  dialog.hidden = true;
  dialog.innerHTML = `
    <div class="hc-search-backdrop" data-close></div>
    <div class="hc-search-panel" role="dialog" aria-modal="true" aria-label="Search HeatCrafter">
      <form class="hc-search-bar" role="search">
        ${icon}
        <input type="search" placeholder="Search fireplaces, brands, rooms, towns…" aria-label="Search" autocomplete="off" spellcheck="false" role="combobox" aria-expanded="true" aria-controls="hc-search-results" aria-autocomplete="list">
        <button type="button" class="hc-search-close" data-close>Esc</button>
      </form>
      <div class="hc-search-status" aria-live="polite"></div>
      <ul id="hc-search-results" class="hc-search-results" role="listbox"></ul>
    </div>`;
  document.documentElement.appendChild(dialog); // outside <body> so the desktop zoom doesn't scale it
  const input = dialog.querySelector('input');
  const list = dialog.querySelector('.hc-search-results');
  const status = dialog.querySelector('.hc-search-status');
  const SUGGEST = [['Gas fireplace inserts', 'fireplace-insert/gas-fireplace-insert/'], ['Gas log sets', 'gas-log-set/'],
    ['Electric fireplaces', 'electric-fireplace/'], ['Fireplaces by room', 'fireplace-by-room/'],
    ['Brands we carry', 'brands/'], ['Book a showroom visit', 'schedule-a-visit/']];
  let pages, loading, active = -1, results = [], lastFocus;

  const load = () => loading || (loading = fetch(indexUrl).then(r => r.json()).then(data => {
    pages = data.map(p => ({...p, nt: norm(p.t), ns: norm(p.s), nh: norm(p.h), nd: norm(p.d), nx: norm(p.x)}));
    pages.forEach(p => { p.ntc = p.nt.replace(/ /g, ''); p.nxc = p.nx.replace(/ /g, ''); });
  }).catch(() => { loading = null; status.textContent = 'Search is unavailable right now. Please try again.'; }));

  const variants = t => {
    const v = [t];
    if (t.length > 3 && t.endsWith('es')) v.push(t.slice(0, -2));
    if (t.length > 3 && t.endsWith('s')) v.push(t.slice(0, -1));
    return v;
  };
  const has = (field, vs) => vs.some(v => field.includes(v));
  const wordStart = (field, vs) => vs.some(v => (' ' + field).includes(' ' + v));
  const search = q => {
    const tokens = (' ' + norm(q) + ' ').replace(/ vent ?free /g, ' ventless ').replace(/ unvented /g, ' ventless ').trim().split(' ').filter(Boolean);
    if (!tokens.length || !pages) return [];
    return pages.map(p => {
      let score = 0;
      for (const t of tokens) {
        const vs = variants(t), digits = /\d/.test(t);
        let s = 0;
        if (wordStart(p.nt, vs)) s += 12; else if (has(p.nt, vs) || (digits && has(p.ntc, vs))) s += 7;
        if (wordStart(p.ns, vs)) s += 4;
        if (has(p.nh, vs)) s += 4;
        if (has(p.nd, vs)) s += 2;
        if (has(p.nx, vs) || (digits && has(p.nxc, vs))) s += 1 + Math.min(3, p.nx.split(vs[vs.length - 1]).length - 2);
        if (!s) return null;
        score += s;
      }
      if (norm(p.t) === norm(q)) score += 20;
      if (p.s === 'Product' || p.s === 'Brand') score += 1;
      return {p, score};
    }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 12).map(r => r.p);
  };
  const mark = (text, tokens) => {
    let out = esc(text);
    tokens.filter(t => t.length > 1).forEach(t => {
      out = out.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi'), '<mark>$1</mark>');
    });
    return out;
  };
  const excerpt = (p, tokens) => {
    const lower = p.x.toLowerCase();
    if (!p.d || !tokens.some(t => p.d.toLowerCase().includes(t))) {
      const at = tokens.map(t => lower.indexOf(t)).filter(i => i >= 0).sort((a, b) => a - b)[0];
      if (at !== undefined) {
        const start = Math.max(0, p.x.lastIndexOf(' ', Math.max(0, at - 60)));
        return (start ? '…' : '') + p.x.slice(start, start + 170).trim() + '…';
      }
    }
    return p.d;
  };
  const label = p => p.u === '' ? 'Home' : p.t.replace(/ Vs /g, ' vs ');
  const render = () => {
    const q = input.value.trim();
    active = -1;
    input.removeAttribute('aria-activedescendant');
    if (!q) {
      results = SUGGEST.map(([t, u]) => ({t, u, s: 'Popular'}));
      status.textContent = 'Popular';
      list.innerHTML = results.map((r, i) => `<li role="option" id="hc-sr-${i}"><a href="${root + r.u}"><span class="hc-sr-title">${esc(r.t)}</span></a></li>`).join('');
      return;
    }
    if (!pages) { status.textContent = 'Loading…'; load().then(render); return; }
    const tokens = norm(q).split(' ').filter(Boolean);
    const raw = q.toLowerCase().split(/\s+/).filter(Boolean);
    results = search(q);
    status.textContent = results.length ? `${results.length === 12 ? 'Top 12' : results.length} result${results.length === 1 ? '' : 's'}` : '';
    list.innerHTML = results.length ? results.map((p, i) => `<li role="option" id="hc-sr-${i}"><a href="${root + p.u}">
        <span class="hc-sr-kind">${esc(p.s)}</span>
        <span class="hc-sr-title">${mark(label(p), raw.concat(tokens))}</span>
        <span class="hc-sr-text">${mark(excerpt(p, raw), raw.concat(tokens))}</span></a></li>`).join('')
      : `<li class="hc-sr-empty">No pages match “${esc(q)}”. Try a brand, a fuel (gas, wood, electric) or a room — or <a href="${root}talk-to-ember/">ask Ember</a> / <a href="${root}contact/">contact us</a>.</li>`;
  };
  const setActive = i => {
    const items = list.querySelectorAll('[role="option"]');
    if (!items.length) return;
    active = (i + items.length) % items.length;
    items.forEach((el, n) => el.setAttribute('aria-selected', String(n === active)));
    input.setAttribute('aria-activedescendant', items[active].id);
    items[active].scrollIntoView({block: 'nearest'});
  };
  const open = (q = '') => {
    if (!dialog.hidden) { input.focus(); return; }
    lastFocus = document.activeElement;
    dialog.hidden = false;
    document.documentElement.classList.add('hc-search-open');
    button.setAttribute('aria-expanded', 'true');
    input.value = q;
    load();
    render();
    input.focus();
    input.select();
  };
  const close = () => {
    dialog.hidden = true;
    document.documentElement.classList.remove('hc-search-open');
    button.setAttribute('aria-expanded', 'false');
    (lastFocus && lastFocus.focus ? lastFocus : button).focus();
  };
  button.addEventListener('click', () => open());
  dialog.addEventListener('click', e => { if (e.target.closest('[data-close]')) close(); });
  input.addEventListener('input', render);
  dialog.querySelector('form').addEventListener('submit', e => {
    e.preventDefault();
    const target = list.querySelectorAll('[role="option"] a')[Math.max(active, 0)];
    if (target) location.href = target.href;
  });
  dialog.addEventListener('keydown', e => {
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowDown') { e.preventDefault(); setActive(active + 1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(active - 1); }
    else if (e.key === 'Tab') { // keep focus inside the dialog
      const f = [...dialog.querySelectorAll('input,button,a')].filter(el => el.offsetParent !== null);
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
  });
  document.addEventListener('keydown', e => {
    if (!dialog.hidden) return;
    const typing = /^(input|textarea|select)$/i.test(e.target.tagName) || e.target.isContentEditable;
    if ((e.key === '/' && !typing) || ((e.key || '').toLowerCase() === 'k' && (e.metaKey || e.ctrlKey))) { e.preventDefault(); open(); }
  });
  const q = new URLSearchParams(location.search).get('q');
  if (q) open(q);
})();
