// 收單設定：把 Google Apps Script 部署後的網址貼在 SUBMIT_URL。
// 留空時，網站會進入「傳單模式」：經銷商下載 Excel 訂單本後用 LINE / Email 傳給業務。
window.SDR_CONFIG = {
  // 下單指南（2026-12-21）：tools/guide/gen.py tools/guide/cfg/by27ss.py；頁首入口＋每次進站先跳出
  GUIDE: 'guide/?v=20261224q',
  GUIDE_TITLE: 'BLACK YAK 27SS 下單指南',
  SUBMIT_URL: 'https://script.google.com/macros/s/AKfycbwg4UXUXLAe5S8_AC1M7VhCZovgN5We_Jm4JDxFc6Z8wIJshg7NfOiUcTIalDAY1wWk/exec'
};
