/* The four career spaces and their panes. Each pane: short title, tag, one visual and one caption.
   `tree` is the opening tiling: [direction, first child's share, first, second]. */
window.SPACES = (function () {
  var V = window.Visuals, D = window.SITE_DATA;

  function fig(t, html, en, vi, extra) {
    return '<div class="viz' + (extra ? ' ' + extra : '') + '">' + html + '</div><p class="viz-cap">' + t(en, vi) + '</p>';
  }
  function photo(t, name, en, vi) {
    return '<figure><img src="media/' + name + '.webp" alt="' + t(en, vi) + '"><figcaption>' + t(en, vi) + '</figcaption></figure>';
  }
  function legend(items) {
    return '<p class="viz-legend">' + items.map(function (i) { return '<span><i class="' + i[0] + '"></i>' + i[1] + '</span>'; }).join('') + '</p>';
  }
  function canvas(t, kind, en, vi) { return '<canvas data-chart="' + kind + '" role="img" aria-label="' + t(en, vi) + '"></canvas>'; }
  /* A pane whose body is one diagram from visuals.js */
  function chart(id, title, tag, draw, caption) {
    return { id: id, title: title, tag: tag, body: function (t) { return fig(t, draw(t), caption[0], caption[1]); } };
  }

  var allotrope = {
    id: 'allotrope', name: ['Allotrope', 'Allotrope'], years: '2021–',
    tree: ['down', 0.18, 'intro', ['down', 0.5, ['right', 0.334, 'proc', ['right', 0.5, 'bess', 'banks']],
      ['right', 0.334, 'heat', ['right', 0.5, 'haiphong', 'ceba']]]],
    panes: [
      { id: 'intro', title: ['About', 'Giới thiệu'], tag: 'HCMC', weight: 0.65, body: function (t) {
        return '<div class="intro"><h1 class="hero-h">' + t('Tung Ho', 'Hồ Anh Tùng') + '</h1><p class="muted">' +
          t('Vietnam Country Director, Allotrope Partners (2021–now) · CEIA Vietnam co-lead · leads VIDA at CPI Lab · MSc Imperial College London, Chevening',
            'Giám đốc Quốc gia Việt Nam, Allotrope Partners (2021–nay) · đồng trưởng nhóm CEIA Việt Nam · phụ trách quỹ VIDA tại CPI Lab · Thạc sĩ Imperial College London, học bổng Chevening') + '</p></div>';
      } },
      chart('proc', ['Procurement + DPPA', 'Mua sắm điện + DPPA'], 'CEIA', V.aggregate,
        ['First aggregated clean-energy procurement: ten facilities, three apparel brands. Private-sector input on the DPPA pilot.',
          'Đợt mua sắm năng lượng sạch gộp đầu tiên: mười nhà máy, ba thương hiệu dệt may. Góp ý từ khu vực tư nhân cho thí điểm DPPA.']),
      chart('bess', ['Battery pilot', 'Thí điểm pin lưu trữ'], 'BESS', V.battery,
        ['First behind-the-meter battery pilot for commercial and industrial solar in Vietnam, from development to market sharing.',
          'Thí điểm pin lưu trữ sau công tơ đầu tiên cho điện mặt trời thương mại và công nghiệp tại Việt Nam, từ phát triển đến chia sẻ ra thị trường.']),
      chart('banks', ['Greening the Banks', 'Greening the Banks'], 'VN · PH · ID', V.banks,
        ['Capacity building for lenders, with transition-risk stress testing and PCAF sector mapping.',
          'Nâng cao năng lực cho ngân hàng, gồm kiểm tra sức chịu đựng rủi ro chuyển đổi và ánh xạ ngành PCAF.']),
      chart('heat', ['Clean heat + EE', 'Nhiệt sạch + TKNL'], 'VN · ID', V.funnel,
        ['Apparel supplier decarbonisation: pick facilities, verify technically, find financing.',
          'Giảm phát thải nhà cung cấp dệt may: chọn nhà máy, thẩm định kỹ thuật, tìm nguồn vốn.']),
      chart('haiphong', ['Hai Phong GHG + BAU', 'KNK + BAU Hải Phòng'], 'city', V.converge,
        ['City greenhouse-gas inventory and 2026–2030 business-as-usual benchmarks.',
          'Kiểm kê khí nhà kính thành phố và kịch bản phát triển thông thường 2026–2030.']),
      chart('ceba', ['CEBA Vietnam', 'CEBA Việt Nam'], 'policy', V.tiles,
        ['Policy briefings and hands-on sessions for corporate energy buyers.', 'Bản tin chính sách và buổi thực hành cho doanh nghiệp mua điện.'])
    ]
  };

  var soTree = ['right', 0.5, ['down', 0.5, 'so-portfolio', 'so-projects'], ['down', 0.5, 'so-delivery', 'so-clients']];
  var shireoak = {
    id: 'shireoak', name: ['Shire Oak', 'Shire Oak'], years: '2020–21', tree: soTree,
    panes: [
      chart('so-portfolio', ['Portfolio', 'Danh mục'], '30 MW', V.portfolio,
        ['Senior Project Manager, Shire Oak International Vietnam: rooftop projects from opportunity to operation.',
          'Quản lý Dự án cấp cao, Shire Oak International Việt Nam: dự án mái nhà xưởng từ cơ hội đến vận hành.']),
      chart('so-delivery', ['Delivery', 'Triển khai'], 'EPC', V.stages,
        ['Technical approval, equipment procurement and construction monitoring.', 'Phê duyệt kỹ thuật, mua sắm thiết bị và giám sát thi công.']),
      chart('so-projects', ['Client projects', 'Dự án khách hàng'], '12 + 10 MW', V.clientProjects,
        ['Project management and financing: model review, commercial terms, permits, contract compliance.',
          'Quản lý dự án và tài trợ: rà soát mô hình, điều khoản thương mại, giấy phép, tuân thủ hợp đồng.']),
      chart('so-clients', ['Client interface', 'Làm việc với khách hàng'], 'post-sales', V.clients,
        ['Delivery schedule, design updates and EPC qualifications, reported to each client.',
          'Tiến độ bàn giao, cập nhật thiết kế và năng lực tổng thầu, báo cáo cho từng khách hàng.'])
    ]
  };
  if (D.soPhotos.length) {
    shireoak.tree = ['right', 0.66, soTree, 'so-photos'];
    shireoak.panes.push({ id: 'so-photos', title: ['Rooftop sites', 'Công trình mái nhà'], tag: 'photo', weight: 1.6, body: function (t) {
      var credit = D.soPhotos.some(function (p) { return p.web; }) ? '<p class="viz-cap">' +
        t('Shire Oak International rooftop projects in Vietnam, commissioned 2020. Photos and figures: ', 'Dự án mái nhà của Shire Oak International tại Việt Nam, vận hành năm 2020. Ảnh và số liệu: ') +
        '<a href="https://shireoakinternational.asia/leap-portfolio-category/our-projects/" target="_blank" rel="noopener">' + t('company website', 'trang web công ty') + '</a></p>' : '';
      return '<div class="viz"><div class="gallery">' + D.soPhotos.map(function (p) { return photo(t, p.n, p.en, p.vi); }).join('') + '</div></div>' + credit;
    } });
  }

  var erm = {
    id: 'erm', name: ['ERM', 'ERM'], years: '2017–20',
    tree: ['right', 0.5, ['down', 0.5, 'erm-video', 'erm-field'], ['down', 0.5, 'erm-dd', ['right', 0.5, 'erm-maps', 'erm-scope']]],
    panes: [
      { id: 'erm-video', title: ['At sea', 'Trên biển'], tag: 'video', body: function (t) {
        return fig(t, '<video src="media/erm-boat.mp4" poster="media/erm-boat.jpg" muted loop playsinline autoplay preload="metadata" aria-label="' + t('Boat heading out in rough seas', 'Thuyền ra khơi khi biển động') + '"></video>',
          'Marine survey in rough seas. Environmental, Social and Sustainability Consultant, ERM Vietnam.',
          'Khảo sát biển khi sóng lớn. Chuyên viên tư vấn Môi trường, Xã hội và Bền vững, ERM Việt Nam.');
      } },
      { id: 'erm-field', title: ['In the field', 'Đi hiện trường'], tag: 'photo', body: function (t) {
        return '<div class="viz"><div class="gallery">' + photo(t, 'erm-sea', 'Wind farm sea survey', 'Khảo sát biển cho điện gió') +
          photo(t, 'erm-wind', 'Nearshore wind, 2018', 'Điện gió gần bờ, 2018') + photo(t, 'erm-solar', 'Solar farm survey', 'Khảo sát nhà máy điện mặt trời') +
          photo(t, 'erm-field', 'Rural site visit', 'Thăm địa điểm nông thôn') + '</div></div>';
      } },
      chart('erm-dd', ['Due diligence', 'Thẩm định'], 'MW', V.dueDiligence,
        ['Selected projects under lender standards. Bar length uses a square-root scale.', 'Một số dự án theo tiêu chuẩn bên cho vay. Độ dài cột theo thang căn bậc hai.']),
      chart('erm-maps', ['Maps', 'Bản đồ'], 'GIS', V.maps,
        ['Desk screening: habitats, protected areas, receptors.', 'Sàng lọc tại bàn: sinh cảnh, khu bảo tồn, đối tượng nhạy cảm.']),
      chart('erm-scope', ['Scope', 'Phạm vi'], '2017–20', V.scope,
        ['Scoping, baselines, impact prediction, alternatives, monitoring.', 'Xác định phạm vi, hiện trạng nền, dự báo tác động, phương án thay thế, giám sát.'])
    ]
  };

  var thesis = {
    id: 'thesis', name: ['Thesis', 'Luận văn'], years: '2020',
    tree: ['down', 0.5, ['right', 0.25, 'th-question', ['right', 0.334, 'th-screen', ['right', 0.5, 'th-topics', 'th-figures']]],
      ['right', 0.25, 'th-corpus', ['right', 0.334, 'th-themes', ['right', 0.5, 'th-codes', 'th-replication']]]],
    panes: [
      chart('th-question', ['The question', 'Câu hỏi'], 'MSc', V.pipeline,
        ['Do development banks’ safeguard rules leave gaps that hold back sustainable infrastructure in Asia?',
          'Chính sách an toàn của các ngân hàng phát triển có khoảng trống cản trở hạ tầng bền vững ở châu Á không?']),
      { id: 'th-screen', title: ['Screening in 3D', 'Sàng lọc 3D'], tag: '1,180', body: function (t) {
        var s = D.screenSizes;
        return '<div class="viz">' + canvas(t, 'screen', '1,180 abstracts in three dimensions', '1.180 bản tóm tắt trong không gian ba chiều') + '</div>' +
          legend([['k-accent', 'EIA ' + s[0]], ['k-done', 'MDB ' + s[1]], ['k-amber', t('Sustainable infra ', 'Hạ tầng bền vững ') + s[4]], ['k-muted', t('Screened out ', 'Loại ') + (s[2] + s[3])]]) +
          '<p class="viz-cap">' + t('Drag to turn. 2026 rebuild of the literature screen.', 'Kéo để xoay. Dựng lại năm 2026 bước sàng lọc tài liệu.') + '</p>';
      } },
      { id: 'th-topics', title: ['Nine topics', 'Chín chủ đề'], tag: '3D', body: function (t) {
        return fig(t, canvas(t, 'topics', 'Top word weights for nine topics', 'Trọng số từ hàng đầu của chín chủ đề'),
          'Topic model on the impact reports: six top-word weights for each of nine topics (2026 rerun). Drag to turn.',
          'Mô hình chủ đề trên báo cáo tác động: trọng số sáu từ hàng đầu của mỗi chủ đề (chạy lại 2026). Kéo để xoay.');
      } },
      { id: 'th-figures', title: ['2020 figures', 'Hình năm 2020'], tag: 'R', weight: 1.3, body: function (t) {
        return '<div class="viz"><div class="gallery stack">' + photo(t, 'thesis-topics', 'Nine topics, thesis appendix', 'Chín chủ đề, phụ lục luận văn') +
          photo(t, 'thesis-revtools', 'Literature screen in revtools', 'Sàng lọc tài liệu bằng revtools') + '</div></div>';
      } },
      { id: 'th-corpus', title: ['Corpus map', 'Bản đồ ngữ liệu'], tag: String(D.corpus.length), body: function (t) {
        return '<div class="viz">' + canvas(t, 'corpus', 'Map of the impact reports by similarity', 'Bản đồ báo cáo tác động theo độ tương đồng') + '</div>' +
          legend([['k-muted', t('Monitoring', 'Giám sát')], ['k-accent', t('Construction', 'Thi công')], ['k-amber', t('Land + people', 'Đất + người dân')], ['k-done', t('Nature', 'Thiên nhiên')]]) +
          '<p class="viz-cap">' + t('Each dot is one report. No cluster formed around climate.', 'Mỗi chấm là một báo cáo. Không có cụm nào về khí hậu.') + '</p>';
      } },
      { id: 'th-themes', title: ['Four themes', 'Bốn chủ đề'], tag: '2026', body: function (t) {
        return fig(t, V.coverage(t, D.coverage), 'Share of report passages mentioning each theme, with the verdict on the 2020 finding.',
          'Tỷ lệ đoạn văn nhắc đến từng chủ đề, kèm đánh giá lại kết luận năm 2020.');
      } },
      { id: 'th-codes', title: ['Interviews', 'Phỏng vấn'], tag: 'n=' + D.interviews, weight: 1.45, body: function (t) {
        return fig(t, V.codes(t, D.codes), 'Mean score per code across surviving transcripts, scored out of five by a model in 2026.',
          'Điểm trung bình mỗi mã trên các bản ghi còn lại, mô hình chấm trên thang năm (2026).');
      } },
      chart('th-replication', ['Replicated', 'Tái lập'], '2026', V.replication,
        ['A coding agent redid the analysis from a one-page brief.', 'Một tác tử lập trình làm lại phân tích từ bản mô tả một trang.'])
    ]
  };

  return [allotrope, shireoak, erm, thesis];
})();
