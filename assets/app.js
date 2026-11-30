/* Page logic: spaces, panes, layout/mode/theme, language, palette and keys. */
(function () {
  var STORE = 'tukucorp-site-v1';
  var SPACES = window.SPACES;
  var LAYOUTS = ['herdr-glass', 'tui', 'pokedex', 'omarchy', 'win98', 'codecraft'];
  var THEMES = ['herdr-glass', 'matrix', 'pokedex', 'tokyo-night', 'win98', 'codecraft'];
  var LAYOUT_THEME = { 'herdr-glass': 'herdr-glass', tui: 'matrix', pokedex: 'pokedex', omarchy: 'tokyo-night', win98: 'win98', codecraft: 'codecraft' };
  /* The mode each layout's design suits best; a viewer's flip is remembered per layout */
  var LAYOUT_MODE = { 'herdr-glass': 'dark', tui: 'dark', pokedex: 'light', omarchy: 'dark', win98: 'light', codecraft: 'dark' };
  var DEFAULTS = { layout: 'herdr-glass', theme: 'herdr-glass', modes: {}, lang: 'en', space: SPACES[0].id, spaces: {} };

  var I18N = {
    en: {
      btnReshape: 'Reshape', mDark: 'Dark', mLight: 'Light', lblTheme: 'Theme', btnCopy: 'Copy prompt', btnReset: 'Reset', sideSpaces: 'Spaces',
      tRight: 'Split right (Ctrl Shift O)', tDown: 'Split down (Ctrl Shift E)', tZoom: 'Zoom (Ctrl Shift Z)', tUnzoom: 'Unzoom (Ctrl Shift Z)',
      tClose: 'Close pane (Ctrl Shift X)', tResize: 'Resize panes', footLoc: 'Tung Ho · Ho Chi Minh City', ccHudMeta: '4 spaces · 2017 → now',
      panes: 'panes', copied: 'Copied', palPh: '> space, layout:codecraft, mode, split right/down, vi/en, copy...'
    },
    vi: {
      btnReshape: 'Đổi khung', mDark: 'Tối', mLight: 'Sáng', lblTheme: 'Giao diện', btnCopy: 'Chép lệnh', btnReset: 'Đặt lại', sideSpaces: 'Không gian',
      tRight: 'Chia sang phải (Ctrl Shift O)', tDown: 'Chia xuống dưới (Ctrl Shift E)', tZoom: 'Phóng to (Ctrl Shift Z)', tUnzoom: 'Thu lại (Ctrl Shift Z)',
      tClose: 'Đóng khung (Ctrl Shift X)', tResize: 'Chỉnh cỡ khung', footLoc: 'Hồ Anh Tùng · TP. Hồ Chí Minh', ccHudMeta: '4 không gian · 2017 → nay',
      panes: 'khung', copied: 'Đã chép', palPh: '> space, layout:codecraft, mode, split right/down, vi/en, copy...'
    }
  };

  function $(id) { return document.getElementById(id); }
  function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }
  function spaceById(id) { return SPACES.filter(function (s) { return s.id === id; })[0]; }
  function ids(space) { return space.panes.map(function (p) { return p.id; }); }
  function fresh() { return JSON.parse(JSON.stringify(DEFAULTS)); }

  function loadState() {
    var s = fresh();
    try {
      var saved = JSON.parse(localStorage.getItem(STORE));
      if (saved) Object.keys(s).forEach(function (k) { if (saved[k] !== undefined) s[k] = saved[k]; });
    } catch (e) {}
    if (LAYOUTS.indexOf(s.layout) === -1) s.layout = DEFAULTS.layout;
    if (THEMES.indexOf(s.theme) === -1) s.theme = LAYOUT_THEME[s.layout];
    if (!s.modes || typeof s.modes !== 'object') s.modes = {};
    if (!s.spaces || typeof s.spaces !== 'object') s.spaces = {};
    if (!spaceById(s.space)) s.space = DEFAULTS.space;

    var q = new URLSearchParams(window.location.search);
    var lang = q.get('lang'), layout = (q.get('layout') || '').split(':');
    if (layout[1] === 'vi' || layout[1] === 'en') lang = layout[1];
    if (lang === 'vi' || lang === 'en') s.lang = lang;
    if (LAYOUTS.indexOf(layout[0]) !== -1) { s.layout = layout[0]; s.theme = LAYOUT_THEME[layout[0]]; }
    if (q.get('mode') === 'dark' || q.get('mode') === 'light') s.modes[s.layout] = q.get('mode');
    if (THEMES.indexOf(q.get('theme')) !== -1) s.theme = q.get('theme');
    if (spaceById(q.get('space'))) s.space = q.get('space');
    return s;
  }

  var state = loadState();
  var root = document.documentElement, stage = $('stageGrid'), tiles = $('tiles');
  var narrow = window.matchMedia('(max-width: 919px)');
  var stacked = false;

  function save() { try { localStorage.setItem(STORE, JSON.stringify(state)); } catch (e) {} }
  function words() { return I18N[state.lang] || I18N.en; }
  function t(en, vi) { return state.lang === 'vi' ? vi : en; }
  function name(pair) { return t(pair[0], pair[1]); }
  function space() { return spaceById(state.space); }

  /* The current space's saved tiling, or its opening one when nothing usable is saved */
  function view() {
    var sp = space(), v = state.spaces[sp.id];
    if (!v || !Panes.valid(v.tree, ids(sp))) {
      v = state.spaces[sp.id] = { tree: Panes.fromSpec(sp.tree), focus: null, zoom: false };
    }
    var open = Panes.leaves(v.tree);
    if (open.indexOf(v.focus) === -1) v.focus = open[0];
    return v;
  }
  function currentMode() {
    var m = state.modes[state.layout];
    return (m === 'dark' || m === 'light') ? m : LAYOUT_MODE[state.layout];
  }
  function zoomedPane() { var v = view(); return v.zoom && Panes.leaves(v.tree).length > 1 ? v.focus : null; }

  /* ---------------- content ---------------- */
  function buildPanes() {
    SPACES.forEach(function (sp) {
      sp.panes.forEach(function (p) {
        var el = document.createElement('section');
        el.className = 'pane';
        el.id = 'pane-' + p.id;
        el.hidden = true;
        el.innerHTML = '<div class="pane-head"><span class="pane-title"></span><div class="pane-head-r"><span class="pane-tag"></span></div></div><div class="pane-body"></div>';
        el.addEventListener('pointerdown', function () { focusPane(p.id); });
        el.addEventListener('focusin', function (e) { if (!e.target.closest('.pane-tool')) focusPane(p.id); });
        tiles.appendChild(el);
      });
    });
    Panes.mountTools(tiles, paneAct);
  }

  /* Written once per language: titles, visuals and captions, then the sidebar and space picker */
  function writeContent() {
    SPACES.forEach(function (sp) {
      sp.panes.forEach(function (p) {
        var el = $('pane-' + p.id);
        el.querySelector('.pane-title').textContent = name(p.title);
        el.querySelector('.pane-tag').textContent = p.tag;
        el.querySelector('.pane-body').innerHTML = p.body(t);
      });
    });
    window.Charts.mount(tiles);
    $('spaceSelect').innerHTML = SPACES.map(function (sp, i) {
      return '<option value="' + sp.id + '">0' + (i + 1) + ' ' + name(sp.name) + '</option>';
    }).join('');
  }

  function renderNav() {
    $('spaceList').innerHTML = SPACES.map(function (sp, i) {
      var on = sp.id === state.space;
      var out = '<button class="nav-btn" type="button" data-space="' + sp.id + '" aria-current="' + on + '"><span>0' + (i + 1) + ' ' + name(sp.name) +
        '</span><span>' + sp.years + '</span></button>';
      if (on) out += '<div class="sub-list">' + sp.panes.map(function (p) {
        return '<button class="sub-btn" type="button" data-open-pane="' + p.id + '" aria-current="false">' + name(p.title) + '</button>';
      }).join('') + '</div>';
      return out;
    }).join('');
  }

  /* ---------------- panes ---------------- */
  function renderPanes() {
    var v = view(), zoom = zoomedPane(), open = Panes.leaves(v.tree);
    var weight = function (id) { return space().panes.filter(function (p) { return p.id === id; })[0].weight || 1; };
    stacked = narrow.matches || stage.clientWidth / Panes.span(v.tree, 'right') < 220;
    var units = open.reduce(function (n, id) { return n + weight(id); }, 0);
    var min = zoom ? 360 : Math.max(360, stacked ? units * 270 : Panes.span(v.tree, 'down') * 200);
    stage.style.setProperty('--stage-min', Math.round(min) + 'px');
    Panes.render(tiles, v.tree, { zoom: zoom, stacked: stacked, weight: weight, label: words().tResize, onResize: save });
  }

  /* Everything that follows the tiling or the focus without rewriting pane content */
  function updateStatus() {
    var d = words(), sp = space(), v = view(), open = Panes.leaves(v.tree), zoom = zoomedPane();
    tiles.setAttribute('data-multi', open.length > 1 && !zoom ? 'true' : 'false');
    each('.pane', function (el) { el.classList.toggle('focused', el.id === 'pane-' + v.focus); });
    each('[data-open-pane]', function (b) {
      var id = b.getAttribute('data-open-pane');
      b.setAttribute('aria-current', id === v.focus ? 'true' : 'false');
      b.classList.toggle('closed', open.indexOf(id) === -1);
    });
    each('.cc-slot[data-space]', function (b) { b.setAttribute('aria-current', b.getAttribute('data-space') === sp.id ? 'true' : 'false'); });
    Panes.updateTools(tiles, open.length, sp.panes.length, !!zoom, { right: d.tRight, down: d.tDown, zoom: d.tZoom, unzoom: d.tUnzoom, close: d.tClose });
    each('[data-cc-act="split"], [data-dex-act="split"]', function (b) { b.disabled = open.length >= sp.panes.length; });
    $('stageStatus').textContent = name(sp.name) + ' · ' + state.layout + ' · ' + currentMode() + ' · ' + open.length + ' ' + d.panes;
    $('w98TaskLbl').textContent = name(sp.name);
    $('spaceSelect').value = sp.id;
    $('promptOut').textContent = 'agent: reshape tukucorp.github.io — space=' + sp.id + ', panes=' + open.join('+') + ', layout=' + state.layout +
      ', theme=' + state.theme + ', mode=' + currentMode() + ', lang=' + state.lang + '; verify shot.py';
    save();
  }

  function redraw() { renderPanes(); updateStatus(); }

  function focusPane(id) {
    var v = view();
    if (v.focus === id || Panes.leaves(v.tree).indexOf(id) === -1) return;
    v.focus = id;
    if (v.zoom) renderPanes();
    updateStatus();
  }

  function openSpace(id) {
    state.space = id;
    renderNav();
    redraw();
  }

  /* From the sidebar: focus an open pane, or split the focused one to bring a closed pane back */
  function openPane(id) {
    var v = view();
    if (Panes.leaves(v.tree).indexOf(id) === -1) { v.tree = Panes.insert(v.tree, v.focus, 'right', id); v.zoom = false; }
    v.focus = id;
    redraw();
  }

  function paneAct(id, act) {
    var v = view(), res;
    v.focus = id;
    if (act === 'zoom') {
      if (Panes.leaves(v.tree).length > 1) v.zoom = !v.zoom;
    } else if (act === 'close') {
      res = Panes.close(v.tree, id);
      if (res) { v.tree = res.tree; v.focus = res.focus; v.zoom = false; }
    } else {
      res = Panes.split(v.tree, id, act, ids(space()));
      if (res) { v.tree = res.tree; v.focus = res.added; v.zoom = false; }
    }
    redraw();
  }

  /* pane.go and pane.swap, as in Herdr */
  function paneGo(dir, swap) {
    var v = view(), to = Panes.neighbor(v.tree, v.focus, dir, stacked);
    if (!to) return;
    if (swap) v.tree = Panes.swap(v.tree, v.focus, to);
    else v.focus = to;
    redraw();
  }

  /* ---------------- chrome ---------------- */
  function apply() {
    root.setAttribute('data-layout', state.layout);
    root.setAttribute('data-theme', state.theme);
    root.setAttribute('data-mode', currentMode());
    root.setAttribute('lang', state.lang);
    each('[data-set-layout]', function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-layout') === state.layout ? 'true' : 'false'); });
    each('[data-set-theme]', function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-theme') === state.theme ? 'true' : 'false'); });
    each('[data-set-mode]', function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-mode') === currentMode() ? 'true' : 'false'); });
    var d = words();
    each('[data-i18n]', function (el) { var k = el.getAttribute('data-i18n'); if (d[k] !== undefined) el.textContent = d[k]; });
    $('layoutSelect').value = state.layout;
    $('langBtn').textContent = state.lang === 'en' ? 'VI' : 'EN';
    $('palInput').placeholder = d.palPh;
    redraw();
  }

  function setLayout(l) {
    if (LAYOUTS.indexOf(l) === -1) return;
    state.layout = l;
    state.theme = LAYOUT_THEME[l];
    apply();
  }
  function setMode(m) { state.modes[state.layout] = m; apply(); }
  function toggleLang() { state.lang = state.lang === 'en' ? 'vi' : 'en'; writeContent(); renderNav(); apply(); }
  function toggleDrawer() {
    var d = $('drawer');
    d.hidden = !d.hidden;
    $('reshapeBtn').setAttribute('aria-expanded', d.hidden ? 'false' : 'true');
    renderPanes();
  }
  function stepSpace(step) {
    var i = SPACES.indexOf(space());
    openSpace(SPACES[(i + step + SPACES.length) % SPACES.length].id);
  }
  function copyPrompt() {
    var btn = $('copyBtn');
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText($('promptOut').textContent).then(function () {
        btn.textContent = words().copied;
        setTimeout(function () { btn.textContent = words().btnCopy; }, 1400);
      });
    }
  }

  /* ---------------- command palette ---------------- */
  var palBg = $('palBg'), palInput = $('palInput'), palList = $('palList');
  function commands() {
    return SPACES.map(function (sp, i) { return { l: 'space: 0' + (i + 1) + ' ' + name(sp.name), k: 'space', r: function () { openSpace(sp.id); } }; })
      .concat([['split right', 'right'], ['split down', 'down'], ['zoom / unzoom', 'zoom'], ['close', 'close']].map(function (a) {
        return { l: 'pane: ' + a[0], k: 'pane', r: function () { paneAct(view().focus, a[1]); } };
      }))
      .concat(LAYOUTS.map(function (l) { return { l: 'layout: ' + l, k: 'layout', r: function () { setLayout(l); } }; }))
      .concat([
        { l: 'mode: toggle dark / light', k: 'mode', r: function () { setMode(currentMode() === 'dark' ? 'light' : 'dark'); } },
        { l: 'lang: toggle EN / VI', k: 'lang', r: toggleLang },
        { l: 'copy: reshape agent prompt', k: 'copy', r: copyPrompt }
      ]);
  }
  function renderPal(q) {
    palList.innerHTML = '';
    var ql = q.trim().toLowerCase();
    commands().forEach(function (c) {
      if (ql && c.l.toLowerCase().indexOf(ql) === -1 && c.k.indexOf(ql) === -1) return;
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'pal-item';
      b.innerHTML = '<span>' + c.l + '</span><span style="color:var(--muted)">' + c.k + '</span>';
      b.addEventListener('click', function () { palBg.hidden = true; c.r(); });
      palList.appendChild(b);
    });
  }
  function openPalette() { palBg.hidden = false; palInput.value = ''; renderPal(''); palInput.focus(); }

  /* ---------------- wiring ---------------- */
  function on(sel, fn) { each(sel, function (b) { b.addEventListener('click', function () { fn(b); }); }); }
  $('spaceList').addEventListener('click', function (e) {
    var b = e.target.closest('button');
    if (!b) return;
    if (b.hasAttribute('data-space')) openSpace(b.getAttribute('data-space'));
    else openPane(b.getAttribute('data-open-pane'));
  });
  $('spaceSelect').addEventListener('change', function () { openSpace(this.value); });
  $('layoutSelect').addEventListener('change', function () { setLayout(this.value); });
  on('[data-set-layout]', function (b) { setLayout(b.getAttribute('data-set-layout')); });
  on('[data-set-theme]', function (b) { state.theme = b.getAttribute('data-set-theme'); apply(); });
  on('[data-set-mode]', function (b) { setMode(b.getAttribute('data-set-mode')); });
  on('button[data-space]', function (b) { openSpace(b.getAttribute('data-space')); });
  on('#reshapeBtn, #w98StartBtn, [data-dex-act="reshape"]', toggleDrawer);
  on('#langBtn', toggleLang);
  on('#resetBtn', function () { state = fresh(); writeContent(); renderNav(); apply(); });
  on('#copyBtn', copyPrompt);
  on('[data-dex-step]', function (b) { stepSpace(parseInt(b.getAttribute('data-dex-step'), 10)); });
  on('[data-dex-act="split"], [data-cc-act="split"]', function () { paneAct(view().focus, 'right'); });
  on('#cmdBtn, [data-cc-act="cmd"]', openPalette);
  palBg.addEventListener('click', function (e) { if (e.target === palBg) palBg.hidden = true; });
  palInput.addEventListener('input', function () { renderPal(this.value); });

  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && !e.shiftKey && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (palBg.hidden) openPalette();
      else palBg.hidden = true;
    } else if (e.key === 'Escape') {
      palBg.hidden = true;
    } else if (palBg.hidden && !/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) {
      /* Herdr's own pane and space keys */
      var act = e.ctrlKey && e.shiftKey && { KeyO: 'right', KeyE: 'down', KeyX: 'close', KeyZ: 'zoom' }[e.code];
      var plainAlt = e.altKey && !e.ctrlKey && !e.metaKey;
      var dir = plainAlt && { KeyH: 'left', KeyJ: 'down', KeyK: 'up', KeyL: 'right' }[e.code];
      var nth = plainAlt && /^Digit[1-9]$/.test(e.code) && SPACES[Number(e.code.slice(5)) - 1];
      if (act) { e.preventDefault(); paneAct(view().focus, act); }
      else if (dir) { e.preventDefault(); paneGo(dir, e.shiftKey); }
      else if (nth) { e.preventDefault(); openSpace(nth.id); }
    }
  });

  var pending = false;
  window.addEventListener('resize', function () {
    if (pending) return;
    pending = true;
    requestAnimationFrame(function () { pending = false; renderPanes(); });
  });

  function clock() {
    var d = new Date();
    $('w98Clock').textContent = String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0');
  }
  clock();
  setInterval(clock, 30000);

  buildPanes();
  writeContent();
  renderNav();
  apply();
})();
