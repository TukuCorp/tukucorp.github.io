/* Sidequest: public repositories on three GitHub accounts. Data in repos.js, fetched 2026-12-02. */
window.SIDEQUEST = (function () {
  var D = window.REPOS;
  var LANG = { HTML: '#e34c26', TypeScript: '#3178c6', JavaScript: '#e8d44d', Python: '#3572a5', C: '#8a8a8a' };

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function color(l) { return LANG[l] || 'var(--muted)'; }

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

  /* One row per repo: the whole row opens GitHub, a separate arrow opens its homepage */
  function row(r, t) {
    var meta = r.lang ? '<span class="sq-lang">' + esc(r.lang) + '</span>' : '';
    if (r.stars) meta += '<span class="sq-star" title="' + esc(t('GitHub stars', 'Sao GitHub')) + '">★' + r.stars + '</span>';
    if (r.pushed) meta += '<span class="sq-date">' + esc(r.pushed) + '</span>';
    var badge = r.archived ? '<span class="sq-badge">' + esc(t('archived', 'lưu trữ')) + '</span>'
      : r.fork ? '<span class="sq-badge">' + esc(t('fork', 'fork')) + '</span>' : '';
    var tip = [r.name, r.desc, r.topics.length ? r.topics.join(', ') : ''].filter(Boolean).join(' — ');
    var site = r.site ? '<a class="sq-site" href="' + esc(r.site) + '" target="_blank" rel="noopener" title="' + esc(t('Project site', 'Trang dự án')) + '" aria-label="' + esc(r.name + ' ' + t('project site', 'trang dự án')) + '">↗</a>' : '';
    return '<div class="sq-row"><a class="sq-open" href="' + esc(r.url) + '" target="_blank" rel="noopener" title="' + esc(tip) + '">' +
      '<i class="sq-dot" style="--c:' + color(r.lang) + '"></i><span class="sq-name">' + esc(r.name) + '</span>' + badge +
      '<span class="sq-meta">' + meta + '</span></a>' + site + '</div>';
  }

  function ownerPane(acc) {
    return {
      id: 'sq-' + acc.login,
      title: [acc.login, acc.login],
      tag: acc.repos.length + ' repos',
      weight: 1 + acc.repos.length / 8,
      body: function (t) {
        var langs = languages(acc.repos).map(function (l) { return l.lang + ' ' + l.n; }).join(', ');
        return '<div class="sq-src"><a href="' + esc(acc.url) + '" target="_blank" rel="noopener">github.com/' + esc(acc.login) + ' ↗</a></div>' +
          langBar(acc.repos, t(acc.login + ': repos by language', acc.login + ': kho theo ngôn ngữ') + ' — ' + langs) +
          '<div class="sq-list">' + acc.repos.map(function (r) { return row(r, t); }).join('') + '</div>';
      }
    };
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

  var ov = { id: 'sq-overview', title: ['Overview', 'Tổng quan'], tag: String(D.total), weight: 1.8, body: overview };
  var ownerPanes = D.accounts.map(ownerPane);

  /* Five tilings; tukucorp keeps a full-height column so its twelve rows stay readable */
  var tuk = 'sq-tukucorp', tum = 'sq-tukumalu', tah = 'sq-tah-allotrope', ovw = 'sq-overview';
  var tilings = [
    ['right', 0.26, ['down', 0.55, ovw, tah], ['right', 0.5, tuk, tum]],
    ['right', 0.34, tuk, ['right', 0.45, ['down', 0.55, ovw, tah], tum]],
    ['right', 0.28, ['down', 0.58, ovw, tah], ['right', 0.5, tuk, tum]],
    ['right', 0.26, ['down', 0.5, ovw, tah], ['right', 0.56, tuk, tum]],
    ['right', 0.30, tum, ['right', 0.4, ['down', 0.5, ovw, tah], tuk]]
  ];

  return {
    id: 'sidequest', name: ['Sidequest', 'Sidequest'], years: '2026',
    heroes: [ovw, tuk, tum, tah], tree: tilings[0], tilings: tilings,
    panes: [ov].concat(ownerPanes)
  };
})();
