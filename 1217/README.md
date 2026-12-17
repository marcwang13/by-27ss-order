# BLACK YAK 27SS 經銷訂貨（原廠 12.17 新版）
- 網址：https://marcwang13.github.io/by-27ss-order/1217/
- 資料：原廠 `BLACKYAK_27SS ORDER FORM_EMERS (12.17.2026).xlsx`（604 色）。重產：`python3 tools/v1217/build.py <form_full.json> <cellimg.json> <media>`
  - 476 色沿用舊站資料（中文品名、價格、圖、尺寸）；34 色是舊款新顏色（照同款）；94 色是新款（中文品名在 tools/v1217/names.py，價格比照同品名舊款，沒有就「售價待確認」）
  - 舊站有、12.17 表沒有的 271 色已拿掉，清單在 tools/v1217/report.json（dropped）
- 後台：新的 Google 試算表＋Apps Script（`1217/apps-script/Code.gs`，多了 `admin_import` 轉單動作，不寄信）
- 舊站（根目錄）與舊後台保留不動
- 架構：DSTC（照 PXG FW27 的 index.html 改，`tools/v1217/adapt_from_pxg.py`），不放過往銷售數據
- 重產順序：build.py → to_dstc.py（data.js／rp.js／pc.js）→ story_conv.py → adapt_from_pxg.py（index.html）
- 樹狀圖：`tools/tree/cfg/by27ss_1217.py`（REPO 指向一個有 data.js、big/、story.js 的資料夾）
