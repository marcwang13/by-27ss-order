/* BLACK YAK 27SS 原廠季節商品資訊（來源：BLACKYAK_27SS_Visual_Strategy_ZH.pdf，2026/11/13 中文版）
   只放商品本身的資訊：材質、規格、機能、穿搭與搭配。
   不放任何價格（含韓國售價）、銷售目標、售出率、款數／SKU、折扣、內部時程與銷售做法。
   season = 季節商品面板（圖文版：卡片 pick 依條件自動帶該系列商品圖，sx 放系列圖路徑）；series = 各系列「商品資訊」（鍵可寫「分頁|系列」，找不到再找「系列」）。 */
window.BY_STORY = {
  season: {
    title: '27SS 季節商品資訊',
    lead: '27SS 的主軸是「輕量＋耐用」，以活動與氣候來分系列：春天講洋蔥式穿搭與防護，夏天講輕量、涼感、親水。',
    sections: [
      {
        h: '季節主題',
        note: '春季以山岳救援為概念，夏季以海上救援為概念。各款上市月以卡片上的「台灣預計 N 月上市」為準。',
        table: {
          head: ['主題', '服裝', '配件', '鞋款', '重點'],
          rows: [
            ['春季 1', '活動保暖', 'DNS、Colline、GTX 帽款', 'YAK LOAD、Magnum', '洋蔥式穿搭＋保暖'],
            ['春季 2', 'Tough Shield', 'Pro Giant 背心包', 'TRAIL-X 02、ULTRA TR', '防護＋耐用'],
            ['夏季 1', 'Diafuse', 'Diafuse 帽款、越野背包', 'TRAIL-X 02、ULTRA TR', '輕量＋好收納'],
            ['夏季 2', 'Ice Hiker', 'Modelo Air 涼感帽', 'ULTRA TR', '涼感＋乾爽'],
            ['盛夏', '聯名', '輕量包、遮陽帽', 'Water Moon、Adventure', '親水旅行＋恢復放鬆']
          ]
        }
      },
      {
        h: '服裝系列',
        cards: [
          { t: '活動保暖（軟殼保暖）', pick: [{ q: "中層軟殼", n: 2 }, { q: "primaloft", n: 1 }], b: ['表布 10D CORDURA，原廠企劃重量約 290g。', 'CORDURA 負責耐用，Octa 負責保暖與排汗，透氣不悶，應付春天多變的天氣。', '定位是春季中層：好活動、保暖、透氣。'] },
          { t: '洋蔥式穿搭', pick: [{ q: "layer", n: 3 }], b: ['外層 Thulagi Light、保暖層 Octa 外套、中層機能上衣，三層疊穿。', '整套可再搭 YAK LOAD 登山鞋與 DNS UL 30 背包。'] },
          { t: 'Tough Shield', pick: [{ q: "tough shield", n: 3 }], b: ['外套加長褲成套的防護系列。', '原廠企劃防水／透氣 20K／20K，外套企劃重量約 350g。', '耐磨布料、立體剪裁、防風雨，依用途與防護程度分級。'] },
          { t: 'Diafuse 風衣', pick: [{ q: "diafuse|diamond fuse", n: 2 }], b: ['20D Pertex Diamond Fuse，菱形紗線結構，輕量又耐用。', '超輕量外層，好收納。'] },
          { t: 'Ice Hiker', pick: [{ q: "ice", sheet: "上身", n: 3 }], b: ['涼感、通風、快乾的夏季系列。', '原廠企劃 Qmax 涼感值 0.23，輕量梭織布料約 77g/m²。', '梭織與針織款都有，可搭涼感帽款。'] },
          { t: 'DNS 技術下放', pick: [{ theme: "DNS 頂規線", n: 3 }], b: ['把高山驗證過的技術帶到健行款，耐用度做到 Spectra／Dyneema 等級。', '外殼、保暖層、機能褲成套，是完整的洋蔥式系統。'] },
          { t: '越野跑外套', pick: [{ sheet: "上身", theme: "越野跑", q: "防風外套|防水外套", n: 3 }], b: ['超輕量防風雨外套，原廠企劃重量約 190g，防水／透氣 20K／20K。', '可搭越野鞋與越野背心包成套。'] },
          { t: 'Stone Master Aero Light', pick: [{ q: "stone master", n: 2 }], b: ['15D 尼龍 66 輕量風衣，四個配色。', '可收進自身口袋的粉袋式收納設計。', '源自攀岩機能，也適合日常穿。'] }
        ]
      },
      {
        h: '背包與帽款',
        cards: [
          { t: '背包系列', pick: [{ q: "dns ul", n: 1 }, { q: "colline 26l", n: 1 }, { q: "dash 5", n: 1 }], b: ['DNS UL 30：登山用，輕量結構，保留高山必要機能。', 'Pro Giant：健行登山 35L／45L，重支撐與平衡。', 'Colline：郊山一日健行，20L／26L。', 'DASH：越野跑背心包，依跑步距離選款。'] },
          { t: '背包特色', pick: [{ q: "colline lt", n: 2 }, { q: "dash 2", n: 1 }], b: ['Colline：一日健行的基本款，容量好用、好背。', 'Lodge：模組化設計，可依需要外掛擴充容量。', 'DASH：重合身與取物方便，跑步中拿水、補給不用卸包。'] },
          { t: '帽款', pick: [{ sheet: "配件", q: "帽", n: 3 }], b: ['帽款跟著服裝系列走。', '春季 1：GORE-TEX，防水、防護與耐用結構。', '春季 2：Diafuse 與可折疊越野帽，好收納、輕、好搭。', '夏季：Ice Hiker 遮陽帽與網眼帽，涼感、防曬、通風。'] }
        ]
      },
      {
        h: '鞋款',
        cards: [
          { t: '登山健行鞋', pick: [{ sheet: "鞋款", q: "yakload|exum|hyper pulse", n: 3 }], b: ['YAK LOAD Re-master：高階登山鞋，更新楦型，採用 LOOP GRIP Y7+ 大底。', '快速健行款：健行鞋的防護力，加上越野鞋的緩震與靈活。', 'MAGNUM V2：穩定、緩震，延續經典款的穿感。'] },
          { t: '越野跑鞋', pick: [{ theme: "越野跑鞋", n: 3 }], b: ['SKY ARROW D 2 TR：MATRYX 鞋面、獨家 Vibram 大底，頂級款。', 'FLIGHT ELITE TR：輕量緩震，高性能越野。', 'TRAIL-X 02：Vibram 大底加 T.C.S. 穩定系統，越野與健行都好穿。'] },
          { t: '基本款與夏季款', pick: [{ sheet: "鞋款", q: "yorkshire|zero hands|water moon|adventure", n: 3 }], b: ['Yorkshire（The First 3／Classic）：經典外型與舒適度。', 'Zero Hands：免手穿脫，日常好穿。', 'Water Moon：皮革／BOA 設計的高階戶外涼鞋。', 'Adventure：輕盈多用途的夏季鞋款。'] }
        ]
      },
      {
        h: '原廠建議搭配',
        table: {
          head: ['情境', '服裝', '背包／配件', '鞋款'],
          rows: [
            ['春季登山', 'Tough Shield＋活動保暖', 'DNS UL 30', 'YAK LOAD'],
            ['輕快越野', 'Diafuse／越野防風雨外套', '越野背心包', 'SKY ARROW D 2 TR'],
            ['盛夏出遊', 'Ice Hiker', 'Colline、涼感帽', 'ADVENTURE'],
            ['涼又多雨', 'Tough Shield＋DNS', '—', 'YAK LOAD'],
            ['濕熱天', 'Ice Hiker', '輕量包', '涼鞋'],
            ['日常穿搭', 'Stone Master', '帽款', 'Yorkshire']
          ]
        }
      }
    ],
    foot: '以上整理自原廠 27SS 商品簡報。可下單款式、顏色、尺寸與台灣建議售價，以本頁商品卡片為準。'
  },
  series: {
    '日常機能': {
      gist: '輕量＋耐用，春季以洋蔥式穿搭為主。',
      lines: [
        '洋蔥式穿搭：排汗層、中層、外層可分開買、疊著穿，應付春天多變的天氣。',
        '帽款、手套、頭巾等配件跟著服裝系列搭配。'
      ]
    },
    '涼感透氣': {
      gist: '夏季主題：涼感、通風、快乾。',
      lines: [
        '原廠夏季系列 Ice Hiker 主打涼感、通風、快乾。',
        '材質：原廠企劃 Qmax 涼感值 0.23，輕量梭織布料約 77g/m²，另有針織款。',
        '可搭涼感帽、輕量包與戶外涼鞋。'
      ]
    },
    '登山健行': {
      gist: '春季登山：防護耐用的服裝，搭 YAK LOAD 與 DNS UL 30。',
      lines: [
        '原廠春季登山搭配：Tough Shield＋活動保暖服裝，加 YAK LOAD 登山鞋與 DNS UL 30 背包。',
        '重點機能：耐磨、立體剪裁、防風雨。',
        'Dyneema 等級的耐用度從 DNS 頂規線帶到健行款。'
      ]
    },
    '配件|登山健行': {
      gist: '背包一個系列一個用途：DNS 登山、Pro Giant 健行登山、Colline 郊山。',
      lines: [
        'DNS：登山用，輕量結構、保留高山必要機能。',
        'Pro Giant：健行登山 35L／45L，重支撐與平衡。',
        'Colline：郊山一日健行 20L／26L。',
        'GORE-TEX 帽款：防水、防護，搭春季服裝。'
      ]
    },
    '越野跑': {
      gist: '跑、背、護一整組：越野鞋＋背心包＋防風雨外套。',
      lines: [
        '越野鞋搭越野背心包，依跑步距離選背負容量。',
        '超輕量防風雨外套：原廠企劃重量約 190g，防水／透氣 20K／20K。'
      ]
    },
    '配件|越野跑': {
      gist: 'DASH 背心包：重合身與取物方便。',
      lines: [
        'DASH 依跑步距離分款，容量依活動選。',
        '跑步中拿水、補給不用卸包。',
        '可搭越野鞋、越野防風雨外套成套。'
      ]
    },
    '攀岩': {
      gist: '源自攀岩機能，也適合日常穿。',
      lines: [
        'Stone Master 系列重活動性與耐用，設計從攀岩出發。',
        '日常可搭 Yorkshire 鞋款與帽款。'
      ]
    },
    'GORE-TEX／防水': {
      gist: '春天涼又多雨的防水外層。',
      lines: [
        '防水外套可疊在保暖層外，組成洋蔥式穿搭。',
        '原廠搭配：Tough Shield＋DNS 服裝，加 YAK LOAD 登山鞋。'
      ]
    },
    'DNS 頂規線': {
      gist: '高山驗證過的技術，用在健行款。',
      lines: [
        '耐用度做到 Spectra／Dyneema 等級。',
        '外殼、保暖層、機能褲成套，是完整的洋蔥式系統。'
      ]
    },
    '健行鞋': {
      gist: '快速健行：健行鞋的防護力加越野鞋的緩震。',
      lines: [
        '快速健行款兼顧防護、緩震與靈活。',
        '同季另有高階登山鞋 YAK LOAD Re-master、經典款 MAGNUM V2。'
      ]
    },
    '越野跑鞋': {
      gist: 'Vibram 大底，依性能分級。',
      lines: [
        'SKY ARROW D 2 TR：MATRYX 鞋面、獨家 Vibram 大底，頂級款。',
        'FLIGHT ELITE TR：輕量緩震，高性能越野。',
        'TRAIL-X 02：Vibram 大底加 T.C.S. 穩定系統，越野與健行都好穿。'
      ]
    },
    '登山鞋': {
      gist: 'YAK LOAD Re-master：高階登山鞋。',
      lines: [
        '更新楦型，採用 LOOP GRIP Y7+ 大底。',
        '原廠春季登山搭配的鞋款。'
      ]
    }
  }
};
