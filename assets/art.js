(function () {
  var STORE = 'tukucorp-site-v1';
  var LAYOUTS = ['herdr-glass', 'tui', 'pokedex', 'omarchy', 'win98', 'codecraft'];
  var THEMES = ['herdr-glass', 'matrix', 'pokedex', 'tokyo-night', 'win98', 'codecraft'];
  var LAYOUT_THEME = {
    'herdr-glass': 'herdr-glass',
    tui: 'matrix',
    pokedex: 'pokedex',
    omarchy: 'tokyo-night',
    win98: 'win98',
    codecraft: 'codecraft'
  };
  /* The mode each layout's design suits best; a viewer's flip is remembered per layout */
  var LAYOUT_MODE = { 'herdr-glass': 'dark', tui: 'dark', pokedex: 'light', omarchy: 'dark', win98: 'light', codecraft: 'dark' };
  var DEFAULTS = { layout: 'herdr-glass', theme: 'herdr-glass', modes: {}, lang: 'en', primary: 'work', secondary: null, wf: 'all' };

  var I18N = {
    en: {
      btnReshape: 'Reshape', mDark: 'Dark', mLight: 'Light', lblLayout: 'Layout', lblTheme: 'Theme', btnCopy: 'Copy prompt', btnReset: 'Reset',
      sideSpaces: 'Spaces', sideAgents: 'Agents',
      tWork: '01 Work', tAgents: '02 Agents', tBuilds: '03 Builds', tSystem: '04 System',
      btnAddSplit: '+ Split pane', btnCloseSplit: '× Close split', btnSwap: '⇄ Swap',
      p1Head: '01 :: work / climate-finance', p2Head: '02 :: agents / herdr-stack', p3Head: '03 :: builds / side-projects', p4Head: '04 :: system / malleable-web',
      heroName: 'Tung Ho',
      heroBio: 'Vietnam Country Director at Allotrope Partners. Imperial College alumnus (Chevening). Clean energy finance, DPPA/BESS structuring, city GHG inventories, and malleable agentic software.',
      fAll: 'All', fFin: 'Finance', fPol: 'Policy', fData: 'Data', cFin: 'finance', cPol: 'policy',
      wVida: "Leading the VIDA fund vehicle under CPI's Lab for distributed clean energy deployment in Vietnam.",
      wCeba: 'Policy briefings, RE-Fit / DPPA calculators, PV/BESS sizing sessions, and industrial EE decks.',
      nHeat: 'Apparel Clean Heat & EE', wHeat: 'Supplier decarbonisation: facility prioritisation, technical verification, and financing pathways.',
      nCity: 'Hai Phong GHG & BAU', wCity: 'Inventory and 2026–2030 BAU benchmarks cross-checked across GACMO, CURB, PyPSA, CIRIS, and IPCC Tier 1.',
      wRisk: 'Bank transition-risk stress-testing, PCAF crosswalks, DPPA economics, and automated carbon PDD validation.',
      aDesc: 'Multi-harness setup managed in Herdr panes: Claude Code, Codex, agy, Opencode, and Hermes sharing one personal wiki (<code>~/wiki</code>) and mirrored skill library.',
      aCoop: 'Split-pane paired runs with file handoffs (zero polling) and parallel research swarms.',
      aWiki: 'Daily automated ingest across harnesses, shared <code>events.log</code>, regex recall, and 1000-line file caps.',
      bGta: 'One MCP hub letting AI agents run PACTA, TRISK, REopt, PySAM, and OpenDSS with full provenance.',
      nPdp8: 'PDP8 Backer Map', bPdp8: "Interactive spatial map of Vietnam's Power Development Plan VIII projects and backers, bilingual.",
      nEts: 'Emissions-Trading Simulator', bEts: 'Blazor InteractiveServer cap-and-trade training simulator with compliance bots and Vietnamese UI.',
      bLab: '12–14 h/wk MIT OCW EE+SE self-study, Vietnam ETF/equities notes, and a GBA decomp browser demo.',
      sThesis: 'Software and sites should stay malleable: reshaped by talking to agents, diffed in git, checked with <code>shot.py</code> and privacy greps, and forkable by any viewer.',
      l1: '<strong>tukucorp.github.io</strong> — Launched <code>tukucorp.github.io</code>.',
      l2: '<strong>viet-stonk /necro</strong> — Audited 12 domestic + 6 offshore Vietnam ETFs and 8 index rules.',
      l3: '<strong>reflect 3-tier evals</strong> — Upgraded skill auditor across 5 mirrors, synced to <code>tstack</code>.',
      l4: '<strong>gta-2050 M5 review</strong> — Verified <code>opendss-hca</code> hosting-capacity checks via Codex.',
      l5: '<strong>Verification gate</strong> — Standardised runnable checks and phone <code>shot.py</code>.',
      footLoc: 'Tung Ho · Ho Chi Minh City',
      ccHudMeta: '5 harnesses · 20 skills',
      searchPh: 'filter ~/.claude/skills/...',
      palPh: '> layout:codecraft, mode, split, vi/en, copy...'
    },
    vi: {
      btnReshape: 'Đổi khung', mDark: 'Tối', mLight: 'Sáng', lblLayout: 'Bố cục', lblTheme: 'Giao diện', btnCopy: 'Chép lệnh', btnReset: 'Đặt lại',
      sideSpaces: 'Không gian', sideAgents: 'Tác tử',
      tWork: '01 Công việc', tAgents: '02 Tác tử', tBuilds: '03 Dự án', tSystem: '04 Hệ thống',
      btnAddSplit: '+ Chia đôi', btnCloseSplit: '× Đóng chia đôi', btnSwap: '⇄ Đổi bên',
      p1Head: '01 :: công-việc / tài-chính-khí-hậu', p2Head: '02 :: tác-tử / hệ-thống-herdr', p3Head: '03 :: dự-án / mã-mở', p4Head: '04 :: hệ-thống / web-linh-hoạt',
      heroName: 'Hồ Anh Tùng',
      heroBio: 'Giám đốc Quốc gia Việt Nam tại Allotrope Partners. Cựu học viên Imperial College (học bổng Chevening). Làm về tài chính năng lượng sạch, cấu trúc DPPA/BESS, kiểm kê KNK đô thị và phần mềm đa tác tử linh hoạt.',
      fAll: 'Tất cả', fFin: 'Tài chính', fPol: 'Chính sách', fData: 'Dữ liệu', cFin: 'tài chính', cPol: 'chính sách',
      wVida: 'Dẫn dắt quỹ VIDA thuộc chương trình CPI Lab nhằm thúc đẩy năng lượng sạch phân tán tại Việt Nam.',
      wCeba: 'Báo cáo chính sách, công cụ tính RE-Fit / DPPA, định cỡ PV/BESS và tài liệu tiết kiệm năng lượng công nghiệp.',
      nHeat: 'Nhiệt sạch & TKNL dệt may', wHeat: 'Giảm phát thải nhà cung cấp tại Việt Nam và Indonesia: xếp hạng nhà máy, thẩm định kỹ thuật và phương án tài trợ.',
      nCity: 'Kiểm kê KNK & BAU Hải Phòng', wCity: 'Kiểm kê chuẩn GPC BASIC+ và đối chiếu BAU 2026–2030 qua GACMO, CURB, PyPSA, CIRIS và IPCC Bậc 1.',
      wRisk: 'Kiểm tra sức chịu đựng rủi ro chuyển đổi ngân hàng, ánh xạ ngành PCAF, bài toán kinh tế DPPA và tự động soát xét PDD carbon.',
      aDesc: 'Hệ thống đa tác tử vận hành trong khung Herdr: Claude Code, Codex, agy, Opencode và Hermes dùng chung personal wiki (<code>~/wiki</code>) và kho kỹ năng đồng bộ.',
      aCoop: 'Chạy cặp chia khung bàn giao qua tệp (không polling) và luồng nghiên cứu song song.',
      aWiki: 'Tự động tổng hợp hằng ngày, chung dòng thời gian <code>events.log</code>, tìm kiếm regex và giới hạn 1000 dòng/tệp.',
      bGta: 'Một cổng MCP giúp tác tử AI chạy PACTA, TRISK, REopt, PySAM và OpenDSS kèm truy xuất nguồn gốc đầy đủ.',
      nPdp8: 'Bản đồ chủ đầu tư QHĐ VIII', bPdp8: 'Bản đồ tương tác các dự án nguồn điện và chủ đầu tư Quy hoạch điện VIII (PDP8), song ngữ.',
      nEts: 'Mô phỏng thị trường carbon (ETS)', bEts: 'Ứng dụng .NET 9 Blazor mô phỏng giao dịch hạn ngạch phát thải với bot tuân thủ và giao diện tiếng Việt.',
      bLab: 'Tự học MIT OCW Kỹ thuật Điện & Phần mềm 12–14 giờ/tuần, ghi chú ETF/cổ phiếu Việt Nam và bản thử nghiệm GBA decomp.',
      sThesis: 'Phần mềm và website nên luôn linh hoạt: tái cấu trúc bằng hội thoại với tác tử, lưu diff trên git, kiểm tra bằng <code>shot.py</code> và ai cũng có thể fork.',
      l1: '<strong>tukucorp.github.io</strong> — Ra mắt <code>tukucorp.github.io</code>.',
      l2: '<strong>viet-stonk /necro</strong> — Rà soát 12 quỹ ETF nội địa + 6 ETF ngoại và 8 quy tắc chỉ số.',
      l3: '<strong>Nâng cấp reflect 3 tầng</strong> — Cập nhật bộ đánh giá kỹ năng trên 5 bản sao, đồng bộ lên <code>tstack</code>.',
      l4: '<strong>Soát xét gta-2050 M5</strong> — Kiểm chứng <code>opendss-hca</code> bằng Codex chỉ-đọc.',
      l5: '<strong>Cổng kiểm chứng verify</strong> — Chuẩn hóa kiểm tra chạy được và ảnh chụp di động <code>shot.py</code>.',
      footLoc: 'Hồ Anh Tùng · TP. Hồ Chí Minh',
      ccHudMeta: '5 tác tử · 20 kỹ năng',
      searchPh: 'lọc ~/.claude/skills/...',
      palPh: '> layout:codecraft, mode, split, vi/en, copy...'
    }
  };

  function loadState() {
    var s = JSON.parse(JSON.stringify(DEFAULTS));
    try {
      var r = localStorage.getItem(STORE);
      if (r) Object.assign(s, JSON.parse(r));
    } catch (e) {}
    if (LAYOUTS.indexOf(s.layout) === -1) s.layout = DEFAULTS.layout;
    if (THEMES.indexOf(s.theme) === -1) s.theme = LAYOUT_THEME[s.layout] || DEFAULTS.theme;

    var p = new URLSearchParams(window.location.search);
    var qLang = p.get('lang');
    if (qLang === 'vi' || qLang === 'en') s.lang = qLang;
    var qLayout = p.get('layout');
    if (qLayout) {
      var lp = qLayout.split(':');
      if (lp.length === 2 && (lp[1] === 'vi' || lp[1] === 'en')) {
        qLayout = lp[0];
        s.lang = lp[1];
      }
      if (LAYOUTS.indexOf(qLayout) !== -1) {
        s.layout = qLayout;
        s.theme = LAYOUT_THEME[qLayout];
      }
    }
    if (!s.modes || typeof s.modes !== 'object') s.modes = {};
    var qMode = p.get('mode');
    if (qMode === 'dark' || qMode === 'light') s.modes[s.layout] = qMode;
    var qTheme = p.get('theme');
    if (qTheme && THEMES.indexOf(qTheme) !== -1) s.theme = qTheme;
    return s;
  }

  function saveState() {
    try { localStorage.setItem(STORE, JSON.stringify(state)); } catch (e) {}
  }

  var state = loadState();
  var root = document.documentElement;
  var grid = document.getElementById('stageGrid');
  var panes = ['work', 'agents', 'builds', 'system'];

  function setLayout(l) {
    if (LAYOUTS.indexOf(l) === -1) return;
    state.layout = l;
    state.theme = LAYOUT_THEME[l] || state.theme;
    apply();
  }

  function currentMode() {
    var m = state.modes[state.layout];
    return (m === 'dark' || m === 'light') ? m : LAYOUT_MODE[state.layout];
  }

  function setMode(m) {
    state.modes[state.layout] = m;
    apply();
  }

  function toggleSplit() {
    if (state.secondary) state.secondary = null;
    else state.secondary = panes.find(function (k) { return k !== state.primary; });
    apply();
  }

  function apply() {
    root.setAttribute('data-layout', state.layout);
    root.setAttribute('data-theme', state.theme);
    root.setAttribute('data-mode', currentMode());
    root.setAttribute('lang', state.lang);
    grid.setAttribute('data-has-split', state.secondary ? 'true' : 'false');

    panes.forEach(function (k) {
      var el = document.getElementById('pane-' + k);
      if (!el) return;
      var show = (k === state.primary || k === state.secondary);
      el.hidden = !show;
      el.style.order = (k === state.primary) ? '1' : '2';
    });

    document.querySelectorAll('[data-open]').forEach(function (b) {
      var k = b.getAttribute('data-open');
      if (b.classList.contains('nav-btn') || b.classList.contains('cc-slot')) {
        b.setAttribute('aria-current', k === state.primary ? 'true' : 'false');
      }
      if (b.classList.contains('tab-btn')) {
        b.setAttribute('aria-selected', k === state.primary ? 'true' : 'false');
      }
    });
    document.querySelectorAll('[data-set-layout]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-set-layout') === state.layout ? 'true' : 'false');
    });
    document.querySelectorAll('[data-set-theme]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-set-theme') === state.theme ? 'true' : 'false');
    });
    document.querySelectorAll('[data-set-mode]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-set-mode') === currentMode() ? 'true' : 'false');
    });
    document.querySelectorAll('[data-wf]').forEach(function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-wf') === state.wf ? 'true' : 'false');
    });
    document.querySelectorAll('#pane-work .card').forEach(function (c) {
      c.hidden = state.wf !== 'all' && c.getAttribute('data-cat') !== state.wf;
    });

    var dict = I18N[state.lang] || I18N.en;
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (dict[k] !== undefined) el.innerHTML = dict[k];
    });
    document.getElementById('langBtn').textContent = state.lang === 'en' ? 'VI' : 'EN';
    document.getElementById('splitToggleBtn').textContent = state.secondary ? dict.btnCloseSplit : dict.btnAddSplit;
    document.querySelectorAll('[data-cc-act="split"]').forEach(function (b) {
      b.setAttribute('aria-pressed', state.secondary ? 'true' : 'false');
    });
    document.getElementById('swapBtn').hidden = !state.secondary;
    document.getElementById('stageStatus').textContent =
      state.layout + ' · ' + currentMode() + ' · ' + (state.secondary ? (state.primary + ' | ' + state.secondary) : state.primary);
    document.getElementById('skillSearch').placeholder = dict.searchPh;
    document.getElementById('palInput').placeholder = dict.palPh;

    var taskLbl = document.getElementById('w98TaskLbl');
    if (taskLbl) {
      var keyMap = { work: 'tWork', agents: 'tAgents', builds: 'tBuilds', system: 'tSystem' };
      taskLbl.textContent = dict[keyMap[state.primary]] || state.primary;
    }

    document.getElementById('promptOut').textContent =
      'agent: reshape tukucorp.github.io — layout=' + state.layout +
      ', theme=' + state.theme + ', mode=' + currentMode() + ', lang=' + state.lang + ', stage=' + state.primary +
      (state.secondary ? '+' + state.secondary : '') + '; verify shot.py';
    saveState();
  }

  function toggleDrawer() {
    var d = document.getElementById('drawer');
    d.hidden = !d.hidden;
    document.getElementById('reshapeBtn').setAttribute('aria-expanded', d.hidden ? 'false' : 'true');
  }

  document.getElementById('reshapeBtn').addEventListener('click', toggleDrawer);
  document.getElementById('langBtn').addEventListener('click', function () {
    state.lang = state.lang === 'en' ? 'vi' : 'en';
    apply();
  });
  document.querySelectorAll('[data-open]').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-open');
      if (state.secondary === k) state.secondary = state.primary;
      state.primary = k;
      apply();
    });
  });
  document.getElementById('splitToggleBtn').addEventListener('click', toggleSplit);
  document.getElementById('swapBtn').addEventListener('click', function () {
    if (!state.secondary) return;
    var tmp = state.primary; state.primary = state.secondary; state.secondary = tmp;
    apply();
  });
  document.querySelectorAll('[data-set-layout]').forEach(function (b) {
    b.addEventListener('click', function () { setLayout(b.getAttribute('data-set-layout')); });
  });
  document.querySelectorAll('[data-set-theme]').forEach(function (b) {
    b.addEventListener('click', function () { state.theme = b.getAttribute('data-set-theme'); apply(); });
  });
  document.querySelectorAll('[data-set-mode]').forEach(function (b) {
    b.addEventListener('click', function () { setMode(b.getAttribute('data-set-mode')); });
  });
  document.querySelectorAll('[data-wf]').forEach(function (b) {
    b.addEventListener('click', function () { state.wf = b.getAttribute('data-wf'); apply(); });
  });
  document.getElementById('resetBtn').addEventListener('click', function () {
    state = JSON.parse(JSON.stringify(DEFAULTS));
    apply();
  });
  document.getElementById('skillSearch').addEventListener('input', function () {
    var q = this.value.trim().toLowerCase();
    document.querySelectorAll('#skillGrid .pill').forEach(function (p) {
      p.hidden = q !== '' && p.textContent.toLowerCase().indexOf(q) === -1;
    });
  });

  function copyPrompt() {
    var btn = document.getElementById('copyBtn');
    var orig = btn.textContent;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(document.getElementById('promptOut').textContent).then(function () {
        btn.textContent = state.lang === 'vi' ? 'Đã chép' : 'Copied';
        setTimeout(function () { btn.textContent = orig; }, 1400);
      });
    }
  }
  document.getElementById('copyBtn').addEventListener('click', copyPrompt);

  /* Layout art interactions: Pokedex D-pad/AB, Win98 Menu & clock, Codecraft action bar */
  document.querySelectorAll('[data-dex-step]').forEach(function (b) {
    b.addEventListener('click', function () {
      var step = parseInt(b.getAttribute('data-dex-step'), 10);
      var idx = (panes.indexOf(state.primary) + step + panes.length) % panes.length;
      state.primary = panes[idx];
      apply();
    });
  });
  document.querySelectorAll('[data-dex-act]').forEach(function (b) {
    b.addEventListener('click', function () {
      var act = b.getAttribute('data-dex-act');
      if (act === 'split') toggleSplit();
      else if (act === 'reshape') toggleDrawer();
    });
  });
  var w98Start = document.getElementById('w98StartBtn');
  if (w98Start) w98Start.addEventListener('click', toggleDrawer);
  function updateClock() {
    var el = document.getElementById('w98Clock');
    if (!el) return;
    var d = new Date();
    el.textContent = String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0');
  }
  updateClock();
  setInterval(updateClock, 30000);

  /* Command Palette */
  var palBg = document.getElementById('palBg');
  var palInput = document.getElementById('palInput');
  var palList = document.getElementById('palList');
  var CMDS = [
    { l: 'stage: 01 Work', k: 'open', r: function () { state.primary = 'work'; apply(); } },
    { l: 'stage: 02 Agents', k: 'open', r: function () { state.primary = 'agents'; apply(); } },
    { l: 'stage: 03 Builds', k: 'open', r: function () { state.primary = 'builds'; apply(); } },
    { l: 'stage: 04 System', k: 'open', r: function () { state.primary = 'system'; apply(); } },
    { l: 'split: toggle 2nd pane', k: 'split', r: toggleSplit },
    { l: 'layout: herdr-glass (default)', k: 'layout', r: function () { setLayout('herdr-glass'); } },
    { l: 'layout: tui (matrix)', k: 'layout', r: function () { setLayout('tui'); } },
    { l: 'layout: pokedex', k: 'layout', r: function () { setLayout('pokedex'); } },
    { l: 'layout: omarchy (tokyo-night)', k: 'layout', r: function () { setLayout('omarchy'); } },
    { l: 'layout: win98', k: 'layout', r: function () { setLayout('win98'); } },
    { l: 'layout: codecraft', k: 'layout', r: function () { setLayout('codecraft'); } },
    { l: 'mode: toggle dark / light', k: 'mode', r: function () { setMode(currentMode() === 'dark' ? 'light' : 'dark'); } },
    { l: 'lang: toggle EN / VI', k: 'lang', r: function () { state.lang = state.lang === 'en' ? 'vi' : 'en'; apply(); } },
    { l: 'copy: reshape agent prompt', k: 'copy', r: copyPrompt }
  ];

  function openPalette() {
    palBg.hidden = false;
    palInput.value = '';
    renderPal('');
    palInput.focus();
  }

  function renderPal(q) {
    palList.innerHTML = '';
    var ql = q.trim().toLowerCase();
    CMDS.forEach(function (c) {
      if (ql && c.l.toLowerCase().indexOf(ql) === -1 && c.k.indexOf(ql) === -1) return;
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'pal-item';
      b.innerHTML = '<span>' + c.l + '</span><span style="color:var(--muted)">' + c.k + '</span>';
      b.addEventListener('click', function () { c.r(); palBg.hidden = true; });
      palList.appendChild(b);
    });
  }

  document.querySelectorAll('[data-cc-act]').forEach(function (b) {
    b.addEventListener('click', function () {
      var act = b.getAttribute('data-cc-act');
      if (act === 'split') toggleSplit();
      else if (act === 'cmd') openPalette();
    });
  });

  document.getElementById('cmdBtn').addEventListener('click', openPalette);
  palBg.addEventListener('click', function (e) { if (e.target === palBg) palBg.hidden = true; });
  palInput.addEventListener('input', function () { renderPal(this.value); });
  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      if (palBg.hidden) openPalette();
      else palBg.hidden = true;
    } else if (e.key === 'Escape') {
      palBg.hidden = true;
    }
  });

  apply();
})();
