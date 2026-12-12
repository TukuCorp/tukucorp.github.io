/* Sidequest: three GitHub accounts, one tah-allotrope contribution calendar, and three visual repo panes.
   Repo data in repos.js; scripts/update_contributions.py refreshes the calendar in the same file. */
window.SIDEQUEST = (function () {
  var D = window.REPOS, T = window.TAH;
  var LANG = { HTML: '#e34c26', TypeScript: '#3178c6', JavaScript: '#e8d44d', Python: '#3572a5', C: '#8a8a8a' };
  var MONTH = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function color(l) { return LANG[l] || 'var(--muted)'; }
  function num(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }

  /* How many repos of each language, largest first */
  function languages(repos) {
    var n = {};
    repos.forEach(function (r) { var k = r.lang || 'other'; n[k] = (n[k] || 0) + 1; });
    return Object.keys(n).sort(function (a, b) { return n[b] - n[a] || a.localeCompare(b); })
      .map(function (k) { return { lang: k, n: n[k] }; });
  }

  /* One thin bar per owner, split by language */
  function langBar(repos, label) {
    var x = 0, total = repos.length, out = '';
    languages(repos).forEach(function (l) {
      var w = l.n / total * 100;
      out += '<rect x="' + x.toFixed(2) + '" y="0" width="' + w.toFixed(2) + '" height="4" fill="' + color(l.lang) + '"/>';
      x += w;
    });
    return '<svg class="sq-lbar" viewBox="0 0 100 4" preserveAspectRatio="none" role="img" aria-label="' + esc(label) + '">' + out + '</svg>';
  }

  /* Opening summary: totals, one square per repo grouped by account, languages, profiles */
  function overview(t) {
    var all = [];
    D.accounts.forEach(function (a) { a.repos.forEach(function (r) { all.push(r); }); });
    var counts = languages(all), nLang = counts.filter(function (l) { return l.lang !== 'other'; }).length;
    var rows = D.accounts.map(function (a, i) {
      var fill = ['v-accent-fill', 'v-done-fill', 'v-amber-fill'][i], squares = '';
      a.repos.forEach(function (r, j) { squares += '<rect x="' + (j * 8.35).toFixed(2) + '" y="0" width="6.3" height="10" rx="2" class="' + fill + '"/>'; });
      return '<div class="sq-ow"><span class="sq-ologin">' + esc(a.login) + '</span>' +
        '<svg class="sq-units" viewBox="0 0 100 10" preserveAspectRatio="xMinYMid meet" role="img" aria-label="' + esc(a.login + ': ' + a.repos.length + ' ' + t('repos', 'kho')) + '">' + squares + '</svg>' +
        '<span class="sq-on">' + a.repos.length + '</span></div>';
    }).join('');
    var langRows = counts.map(function (l) {
      return '<span class="sq-lg"><i class="sq-dot" style="--c:' + color(l.lang) + '"></i>' +
        (l.lang === 'other' ? t('other', 'khác') : esc(l.lang)) + ' <b>' + l.n + '</b></span>';
    }).join('');
    return '<div class="sq-kpis">' +
      '<div class="sq-kpi"><b>' + D.total + '</b><span>' + esc(t('repos', 'kho')) + '</span></div>' +
      '<div class="sq-kpi"><b>' + D.accounts.length + '</b><span>' + esc(t('accounts', 'tài khoản')) + '</span></div>' +
      '<div class="sq-kpi"><b>' + nLang + '</b><span>' + esc(t('languages', 'ngôn ngữ')) + '</span></div></div>' +
      '<div class="sq-chart">' + rows + '</div>' +
      '<div class="sq-langs">' + langRows + '</div>' +
      '<p class="viz-cap sq-cap">' + t('Public repositories only, fetched from the GitHub API on 2 Dec 2026. Forks and archived repos are marked.',
        'Chỉ kho công khai, lấy từ API GitHub ngày 2 tháng 12 năm 2026. Kho fork và lưu trữ được đánh dấu.') + '</p>' +
      '<div class="sq-profiles">' + D.accounts.map(function (a) {
        return '<a href="' + esc(a.url) + '" target="_blank" rel="noopener">' + esc(a.login) + ' ↗</a>';
      }).join('') + '</div>';
  }

  /* ---------------- tah-allotrope: GitHub-style contribution calendar ---------------- */
  function dayISO(weekStart, row) {
    var d = new Date(weekStart + 'T00:00:00Z');
    d.setUTCDate(d.getUTCDate() + row);
    return d.toISOString().slice(0, 10);
  }
  function level(n) { return n === 0 ? 0 : n === 1 ? 1 : n === 2 ? 2 : n <= 5 ? 3 : 4; }

  function calendar(t) {
    /* A full year is up to 53 columns; shrink the step so they all fit the 302-wide box */
    var X = 22, PAD = Math.min(5.58, (302 - X) / T.weeks.length), CELL = PAD * 0.86, TOP = 13;
    var cells = '', months = '', prevMonth = '', prevX = null;
    T.weeks.forEach(function (w, i) {
      var first = dayISO(w[0], 0), inside = false, monthKey = null;
      w[1].forEach(function (c, r) {
        var iso = dayISO(w[0], r), out = iso < T.start || iso > T.end;
        if (!out) inside = true;
        if (!out && iso.slice(8) === '01') monthKey = iso.slice(0, 7);
        if (out) return;
        var lv = level(c), x = X + i * PAD, y = TOP + r * PAD;
        cells += '<rect class="sq-cell sq-lv' + lv + '" x="' + x.toFixed(2) + '" y="' + y.toFixed(2) +
          '" width="' + CELL.toFixed(2) + '" height="' + CELL.toFixed(2) + '" rx="1"' +
          (c ? '><title>' + esc(iso + ': ' + c + ' ' + t('contribution', 'đóng góp') + (c === 1 ? '' : 's')) + '</title></rect>' : '/>');
      });
      if (!inside) return;
      if (i === 0) monthKey = first.slice(0, 7);
      if (monthKey && monthKey !== prevMonth) {
        var label = MONTH[Number(monthKey.slice(5, 7)) - 1];
        var xm = X + i * PAD, anchor = 'start';
        if (xm > 288) { anchor = 'end'; } /* a label is about 13 wide */
        if (prevX === null || xm - (anchor === 'end' ? 13 : 0) - prevX >= PAD * 3.6) {
          months += '<text class="sq-month" x="' + xm.toFixed(2) + '" y="8" text-anchor="' + anchor + '">' + label + '</text>';
          prevMonth = monthKey;
          prevX = xm;
        }
      }
    });
    var weekdays = '';
    [[1, 'Mon'], [3, 'Wed'], [5, 'Fri']].forEach(function (w) {
      weekdays += '<text class="sq-wd" x="0.8" y="' + (TOP + w[0] * PAD + 4.1).toFixed(2) + '">' + w[1] + '</text>';
    });
    var legend = '<text class="sq-wd" x="248" y="66" text-anchor="end">' + t('Less', 'Ít') + '</text>';
    for (var i = 0; i < 5; i++) {
      legend += '<rect class="sq-leg sq-cell sq-lv' + i + '" x="' + (252 + i * 5.9).toFixed(2) + '" y="61.6" width="4.8" height="4.8" rx="1"/>';
    }
    legend += '<text class="sq-wd" x="283" y="66">' + t('More', 'Nhiều') + '</text>';

    var aria = t('tah-allotrope contributions: ' + num(T.total) + ' over ' + T.spanDays + ' days, busiest day ' + T.maxDay,
      'Đóng góp của tah-allotrope: ' + num(T.total) + ' trong ' + T.spanDays + ' ngày, ngày cao nhất ' + T.maxDay);
    return '<svg class="sq-heat" viewBox="0 0 302 74" preserveAspectRatio="xMidYMid meet" role="img" aria-label="' + esc(aria) + '">' +
      months + weekdays + cells + legend + '</svg>';
  }

  /* '2026-12-02' as '2 Dec 2026' or '2/12/2026' */
  function dayName(t, iso) {
    var p = iso.split('-').map(Number);
    return t(p[2] + ' ' + MONTH[p[1] - 1] + ' ' + p[0], p[2] + '/' + p[1] + '/' + p[0]);
  }

  /* Monthly totals, computed from the embedded daily counts */
  function monthly() {
    var m = {}, order = [];
    T.weeks.forEach(function (w) {
      w[1].forEach(function (c, r) {
        var iso = dayISO(w[0], r);
        if (iso < T.start || iso > T.end) return;
        var k = iso.slice(0, 7);
        if (!(k in m)) { m[k] = 0; order.push(k); }
        m[k] += c;
      });
    });
    return order.map(function (k) { return { key: k, n: m[k] }; });
  }

  function monthBars(t) {
    var rows = monthly(), max = Math.max.apply(null, rows.map(function (r) { return r.n; }).concat([1]));
    var W = 302, slot = W / rows.length, base = 40, top = 12, scale = base - top, out = '';
    rows.forEach(function (r, i) {
      var h = Math.max(r.n / max * scale, r.n ? 1.2 : 0), bw = slot * 0.52;
      var x = i * slot + (slot - bw) / 2, y = base - h;
      var hot = r.n === max && r.n > 0;
      out += '<rect class="sq-bar' + (hot ? ' sq-bar-hot' : '') + '" x="' + x.toFixed(2) + '" y="' + y.toFixed(2) +
        '" width="' + bw.toFixed(2) + '" height="' + h.toFixed(2) + '" rx="1"/>';
      if (r.n) out += '<text class="sq-val' + (hot ? ' sq-val-hot' : '') + '" x="' + (x + bw / 2).toFixed(2) + '" y="' + (y - 2.2).toFixed(2) + '" text-anchor="middle">' + r.n + '</text>';
      var mon = MONTH[Number(r.key.slice(5, 7)) - 1];
      var lab = i === 0 || i === rows.length - 1 ? mon + ' ' + r.key.slice(2, 4) : mon;
      out += '<text class="sq-mname" x="' + (x + bw / 2).toFixed(2) + '" y="52" text-anchor="middle">' + lab + '</text>';
    });
    out += '<line class="sq-axis" x1="0" y1="' + base + '" x2="' + W + '" y2="' + base + '"/>';
    return '<svg class="sq-months" viewBox="0 0 302 56" preserveAspectRatio="xMidYMid meet" role="img" aria-label="' +
      esc(t('Contributions per month, ', 'Đóng góp theo tháng, ') + dayName(t, T.start) + ' → ' + dayName(t, T.end)) + '">' + out + '</svg>';
  }

  function tahPane(t) {
    var range = dayName(t, T.start) + ' → ' + dayName(t, T.end);
    return '<div class="sq-heat-top">' +
      '<div class="sq-heat-kpi"><b>' + num(T.total) + '</b><span>' + esc(t('contributions', 'đóng góp')) + '</span></div>' +
      '<div class="sq-heat-kpi"><b>' + T.activeDays + '</b><span>' + esc(t('active days', 'ngày có đóng góp')) + '</span></div>' +
      '<div class="sq-heat-kpi"><b>' + T.streak + '</b><span>' + esc(t('day streak', 'ngày liên tiếp')) + '</span></div></div>' +
      '<div class="sq-heat-wrap">' + calendar(t) + '</div>' +
      '<div class="sq-month-wrap">' + monthBars(t) + '</div>' +
      '<p class="sq-heat-foot">' + esc(range) + ' · ' + T.publicCommits + ' ' + esc(t('public commits', 'commit công khai')) +
      ' · <a href="' + esc(T.url) + '" target="_blank" rel="noopener">github.com/' + esc(T.user) + ' ↗</a></p>' +
      '<p class="viz-cap sq-cap">' + t('Each square is a day, darker for more contributions; the calendar was fetched on ',
        'Mỗi ô là một ngày, càng đậm càng nhiều đóng góp; lịch lấy ngày ') + dayName(t, T.fetched) + '.' + '</p>';
  }

  /* ---------------- shared bits for the three repo panes ---------------- */
  function src(url, label) {
    return '<div class="sq-src"><a href="' + esc(url) + '" target="_blank" rel="noopener">' + esc(label) + ' ↗</a></div>';
  }
  function stats(rows) {
    return '<div class="sq-stats">' + rows.map(function (r) {
      return '<span class="sq-stat"><b>' + esc(r[0]) + '</b><span>' + esc(r[1]) + '</span></span>';
    }).join('') + '</div>';
  }
  function caption(t, en, vi) { return '<p class="viz-cap sq-cap">' + t(en, vi) + '</p>'; }

  /* tstack: the mirror pipeline above, custom skill bars below */
  function tstack(t) {
    var bars = [['claude', 18], ['codex', 21], ['opencode', 21], ['hermes', 16], ['agy', 21]];
    var rows = '', y = 134;
    bars.forEach(function (b) {
      var w = b[1] / 24 * 190, fill = b[0] === 'hermes' ? 'v-amber-fill' : 'v-accent-fill';
      rows += '<text class="sq-lbl" x="8" y="' + (y + 8) + '">' + b[0] + '</text>' +
        '<rect class="v-track" x="58" y="' + y + '" width="190" height="10" rx="2"/>' +
        '<rect class="' + fill + '" x="58" y="' + y + '" width="' + w.toFixed(1) + '" height="10" rx="2"/>' +
        '<text class="sq-num" x="330" y="' + (y + 8) + '" text-anchor="end">' + b[1] + '</text>';
      y += 14;
    });
    return src('https://github.com/TukuCorp/tstack', 'github.com/TukuCorp/tstack') +
      '<div class="viz sq-viz"><svg viewBox="0 0 360 208" preserveAspectRatio="xMidYMid meet" role="img" aria-label="' +
      esc(t('tstack mirror pipeline and custom skill counts across five harnesses', 'Quy trình sao lưu tstack và số kỹ năng tự viết của năm công cụ')) + '">' +
      '<defs><marker id="sq-t-ar" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path class="v-accent-fill" d="M0 0L6 3L0 6z"/></marker></defs>' +
      '<rect class="v-box" x="6" y="14" width="98" height="80" rx="7"/>' +
      '<text class="sq-eyebrow" x="14" y="27">LIVE MACHINE</text>' +
      ['.claude', '.codex', 'opencode/', '.hermes', '.gemini (agy)'].map(function (s, i) {
        return '<text class="sq-txt" x="14" y="' + (41 + i * 12) + '">' + esc(s) + '</text>';
      }).join('') +
      '<path class="sq-rule" d="M104 54H117" marker-end="url(#sq-t-ar)"/>' +
      '<rect class="v-box-accent" x="120" y="18" width="94" height="23" rx="5"/>' +
      '<text class="sq-txt" x="167" y="29" text-anchor="middle">sync.py</text>' +
      '<text class="sq-sub" x="167" y="36.5" text-anchor="middle">copy + redact</text>' +
      '<path class="sq-rule" d="M167 41V47" marker-end="url(#sq-t-ar)"/>' +
      '<rect class="v-box" x="120" y="47" width="94" height="17" rx="4"/>' +
      '<text class="sq-txt" x="167" y="58" text-anchor="middle">sanitize configs</text>' +
      '<path class="sq-rule" d="M167 64V70" marker-end="url(#sq-t-ar)"/>' +
      '<rect class="v-box" x="120" y="70" width="94" height="17" rx="4"/>' +
      '<text class="sq-txt" x="167" y="81" text-anchor="middle">secret scan</text>' +
      '<path class="sq-rule" d="M214 54H227" marker-end="url(#sq-t-ar)"/>' +
      '<rect class="v-box" x="230" y="14" width="124" height="80" rx="7"/>' +
      '<text class="sq-eyebrow" x="238" y="27">PUBLIC REPO</text>' +
      '<text class="sq-big" x="238" y="46">1,365</text>' +
      '<text class="sq-sub" x="287" y="46">' + esc(t('entries', 'mục')) + '</text>' +
      '<text class="sq-sub" x="238" y="59">535 .md · 228 .py</text>' +
      '<text class="sq-sub" x="238" y="71">9 test files</text>' +
      '<text class="sq-hot" x="238" y="83">' + esc(t('push only if clean', 'sạch mới đẩy lên')) + '</text>' +
      '<path class="v-flow-dash" d="M292 100H56" marker-end="url(#sq-t-ar)"/>' +
      '<text class="sq-sub" x="174" y="108" text-anchor="middle">restore.py · bootstrap.ps1</text>' +
      '<text class="sq-eyebrow" x="8" y="124">24 CUSTOM SKILLS · MIRRORED TO 5 HARNESSES</text>' + rows +
      '</svg></div>' +
      stats([['5', t('harnesses', 'công cụ')], ['24', t('custom skills', 'kỹ năng tự viết')], ['1,365', t('entries', 'mục')], ['112', t('commits', 'commit')]]) +
      caption(t, 'One sanitized mirror of five coding agents: 24 custom skills, secret-scanned before every push.',
        'Một bản sao đã khử thông tin mật của năm agent lập trình: 24 kỹ năng tự viết, quét khoá bí mật trước mỗi lần đẩy mã.');
  }

  /* freecad-blender: proportional seven-storey stack beside a real Blender render */
  function freecad(t) {
    var levels = [['Roof', 3.2], ['F5', 3.4], ['F4', 3.4], ['F3', 3.4], ['F2', 3.4], ['Mezz', 3.2], ['Ground', 3.8]];
    var PPM = 6.0, bottom = 148, y = bottom, rows = '';
    levels.slice().reverse().forEach(function (l, i) {
      var h = l[1] * PPM;
      y -= h;
      var ground = l[0] === 'Ground';
      rows += '<rect class="' + (ground ? 'v-box-accent' : 'v-box') + '" x="6" y="' + y.toFixed(2) + '" width="60" height="' + (h - 0.6).toFixed(2) + '" rx="1.5"/>' +
        '<text class="sq-stk" x="10" y="' + (y + h / 2 + 2.2).toFixed(2) + '">' + l[0] + ' ' + l[1].toFixed(1) + '</text>';
    });
    return src('https://github.com/TukuCorp/freecad-blender', 'github.com/TukuCorp/freecad-blender') +
      '<div class="viz sq-viz"><svg viewBox="0 0 360 208" preserveAspectRatio="xMidYMid meet" role="img" aria-label="' +
      esc(t('Seven-storey tube house: storey stack, exterior render and the spec-to-deliverable pipeline',
        'Nhà ống bảy tầng: chồng tầng, phối cảnh ngoại thất và quy trình từ đặc tả đến hồ sơ')) + '">' +
      '<defs><clipPath id="sq-f-clip"><rect x="146" y="16" width="206" height="122" rx="8"/></clipPath>' +
      '<marker id="sq-f-ar" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path class="v-accent-fill" d="M0 0L6 3L0 6z"/></marker></defs>' +
      '<text class="sq-eyebrow" x="6" y="11">7 STOREYS</text>' + rows +
      '<text class="sq-sub" x="6" y="160">4.0 × 25 m ' + esc(t('plot', 'lô đất')) + '</text>' +
      '<text class="sq-sub" x="6" y="170">+20.60 m · 12 ' + esc(t('rendered views', 'phối cảnh')) + '</text>' +
      '<image href="media/sq-freecad-aerial.jpg" x="146" y="16" width="206" height="122" preserveAspectRatio="xMidYMid slice" clip-path="url(#sq-f-clip)"/>' +
      '<rect x="146" y="16" width="206" height="122" rx="8" fill="none" stroke="var(--line)"/>' +
      '<rect x="146" y="118" width="206" height="20" fill="#08131f" opacity="0.74"/>' +
      '<text class="sq-chip" x="154" y="131.5">exterior_aerial · Blender 4.1</text>' +
      '<text class="sq-eyebrow" x="146" y="152">' + esc(t('JSON SPEC → BUILD → RENDER', 'ĐẶC TẢ JSON → DỰNG → KẾT XUẤT')) + '</text>' +
      '<rect class="v-box" x="6" y="178" width="32" height="13" rx="2"/><text class="sq-pipe" x="22" y="187" text-anchor="middle">JSON</text>' +
      '<path class="sq-rule" d="M39 184.5H45" marker-end="url(#sq-f-ar)"/>' +
      '<rect class="v-box" x="46" y="178" width="46" height="13" rx="2"/><text class="sq-pipe" x="69" y="187" text-anchor="middle">compiler</text>' +
      '<path class="sq-rule" d="M93 184.5H99" marker-end="url(#sq-f-ar)"/>' +
      '<rect class="v-box" x="100" y="178" width="38" height="13" rx="2"/><text class="sq-pipe" x="119" y="187" text-anchor="middle">plans</text>' +
      '<path class="sq-rule" d="M139 184.5H145" marker-end="url(#sq-f-ar)"/>' +
      '<rect class="v-box" x="146" y="178" width="46" height="13" rx="2"/><text class="sq-pipe" x="169" y="187" text-anchor="middle">Blender 4.1</text>' +
      '<path class="sq-rule" d="M193 184.5H199" marker-end="url(#sq-f-ar)"/>' +
      '<rect class="v-box-accent" x="200" y="178" width="64" height="13" rx="2"/><text class="sq-pipe" x="232" y="187" text-anchor="middle">PDF + GLB</text>' +
      '</svg></div>' +
      stats([['7', t('storeys', 'tầng')], ['4.0×25 m', t('plot', 'lô đất')], ['204', t('tests', 'kiểm thử')], ['12', t('renders', 'phối cảnh')]]) +
      caption(t, 'One JSON spec, seven floors: plans, elevations, renders and a contractor PDF from a single build.',
        'Một tệp JSON, bảy tầng: mặt bằng, mặt đứng, phối cảnh và hồ sơ PDF cho nhà thầu từ một lần build.');
  }

  /* reopt-pysam: DealConfig & Vietnam layer on the left, real strike-sweep chart on the right */
  function reopt(t) {
    return src('https://github.com/TukuCorp/reopt-pysam', 'github.com/TukuCorp/reopt-pysam') +
      '<div class="viz sq-viz"><svg viewBox="0 0 360 208" preserveAspectRatio="xMidYMid meet" role="img" aria-label="' +
      esc(t('reopt-pysam: DealConfig feeding onsite and offsite DPPA analysis, with a real strike-sweep chart',
        'reopt-pysam: DealConfig dẫn tới phân tích tại chỗ và DPPA ngoài cơ sở, kèm biểu đồ quét giá thực hiện')) + '">' +
      '<defs><clipPath id="sq-r-clip"><rect x="132" y="16" width="222" height="132" rx="8"/></clipPath>' +
      '<marker id="sq-r-ar" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path class="v-accent-fill" d="M0 0L6 3L0 6z"/></marker></defs>' +
      '<text class="sq-eyebrow" x="6" y="11">DEALCONFIG · 2 MODES</text>' +
      '<rect class="v-box-accent" x="6" y="18" width="116" height="28" rx="5"/>' +
      '<text class="sq-txt" x="64" y="30" text-anchor="middle">DealConfig</text>' +
      '<text class="sq-sub" x="64" y="40" text-anchor="middle">' + esc(t('one descriptor', 'một cấu hình')) + '</text>' +
      '<path class="sq-rule" d="M64 46V53" marker-end="url(#sq-r-ar)"/>' +
      '<rect class="v-box" x="6" y="55" width="116" height="30" rx="5"/>' +
      '<text class="sq-hot" x="14" y="67">ONSITE · BTM</text>' +
      '<text class="sq-sub" x="14" y="78">REopt PV+BESS vs TOU</text>' +
      '<rect class="v-box" x="6" y="91" width="116" height="30" rx="5"/>' +
      '<text class="sq-hot" x="14" y="103">OFFSITE · DPPA</text>' +
      '<text class="sq-sub" x="14" y="114">PySAM + CfD strike</text>' +
      '<text class="sq-eyebrow" x="6" y="135">VIETNAM LAYER</text>' +
      '<text class="sq-sub" x="6" y="147">8,760-h EVN TOU · 20% cap</text>' +
      '<text class="sq-sub" x="6" y="158">0.681 tCO2e/MWh · CIT 20%</text>' +
      '<image href="media/sq-reopt-strike.webp" x="132" y="16" width="222" height="132" preserveAspectRatio="xMidYMid meet" clip-path="url(#sq-r-clip)"/>' +
      '<rect x="132" y="16" width="222" height="132" rx="8" fill="none" stroke="var(--line)"/>' +
      '<rect x="132" y="128" width="222" height="20" fill="#08131f" opacity="0.78" clip-path="url(#sq-r-clip)"/>' +
      '<text class="sq-chip" x="140" y="141.5">strike_sweep · PySAM + CfD</text>' +
      '<text class="sq-eyebrow" x="132" y="162">' + esc(t('STRIKE SWEEP · BUYER VS DEVELOPER', 'QUÉT GIÁ THỰC HIỆN · MUA VS PHÁT TRIỂN')) + '</text>' +
      '<rect class="v-box" x="6" y="176" width="54" height="14" rx="2"/><text class="sq-pipe" x="33" y="185.5" text-anchor="middle">DealConfig</text>' +
      '<path class="sq-rule" d="M61 183H69" marker-end="url(#sq-r-ar)"/>' +
      '<rect class="v-box" x="71" y="176" width="66" height="14" rx="2"/><text class="sq-pipe" x="104" y="185.5" text-anchor="middle">REopt / PySAM</text>' +
      '<path class="sq-rule" d="M138 183H146" marker-end="url(#sq-r-ar)"/>' +
      '<rect class="v-box" x="148" y="176" width="60" height="14" rx="2"/><text class="sq-pipe" x="178" y="185.5" text-anchor="middle">EVN + CfD</text>' +
      '<path class="sq-rule" d="M209 183H217" marker-end="url(#sq-r-ar)"/>' +
      '<rect class="v-box-accent" x="219" y="176" width="84" height="14" rx="2"/><text class="sq-pipe" x="261" y="185.5" text-anchor="middle">Dispatch + NPV</text>' +
      '</svg></div>' +
      stats([['2', t('modes', 'chế độ')], ['4', t('templates', 'mẫu')], ['4-layer', t('tests', 'kiểm thử')], ['244', t('commits', 'commit')]]) +
      caption(t, 'Two deal modes from one descriptor: onsite PV+BESS sizing, or offsite DPPA finance and strike search.',
        'Hai chế độ phân tích từ một cấu hình: định cỡ PV+BESS tại chỗ, hoặc tài chính DPPA và tìm giá thực hiện cho dự án ngoài cơ sở.');
  }

  var ov = { id: 'sq-overview', title: ['Overview', 'Tổng quan'], tag: String(D.total), weight: 1.8, body: overview };
  var tah = { id: 'sq-tah-allotrope', title: ['tah-allotrope', 'tah-allotrope'], tag: num(T.total), weight: 1.35, body: tahPane };
  var ts = { id: 'sq-tstack', title: ['tstack', 'tstack'], tag: '24 ' + 'skills', weight: 1.35, body: tstack };
  var fc = { id: 'sq-freecad-blender', title: ['freecad-blender', 'freecad-blender'], tag: '7 ' + 'floors', weight: 1.5, body: freecad };
  var re = { id: 'sq-reopt-pysam', title: ['reopt-pysam', 'reopt-pysam'], tag: '2 ' + 'modes', weight: 1.4, body: reopt };

  /* Five tilings; the heatmap and the three repo panes keep a wide slot wherever they sit */
  var O = 'sq-overview', A = 'sq-tah-allotrope', S = 'sq-tstack', F = 'sq-freecad-blender', R = 'sq-reopt-pysam';
  var tilings = [
    ['down', 0.45, ['right', 0.34, O, ['right', 0.5, F, R]], ['right', 0.5, A, S]],
    ['down', 0.5, ['right', 0.5, O, A], ['right', 0.34, S, ['right', 0.5, F, R]]],
    ['right', 0.46, ['down', 0.55, A, S], ['down', 0.5, O, ['down', 0.5, F, R]]],
    ['right', 0.5, ['down', 0.5, O, F], ['down', 0.55, A, ['down', 0.5, S, R]]],
    ['down', 0.55, ['right', 0.34, S, ['right', 0.5, A, O]], ['right', 0.5, F, R]]
  ];

  return {
    id: 'sidequest', name: ['Sidequest', 'Sidequest'], years: '2026',
    heroes: [O, A, S, F], tree: tilings[0], tilings: tilings,
    panes: [ov, tah, ts, fc, re]
  };
})();
