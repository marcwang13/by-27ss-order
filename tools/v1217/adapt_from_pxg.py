"""PXG FW27（DSTC 架構、無過往數據）index.html → BLACK YAK 27SS 12.17 版 1217/index.html
用法：python3 tools/v1217/adapt_from_pxg.py <pxg-fw27-order/index.html>
每條取代都檢查次數，對不上就停。"""
import re, sys, os, json, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
s = open(sys.argv[1]).read()
def rep(a, b, cnt=None, regex=False):
    global s
    n = len(re.findall(a, s)) if regex else s.count(a)
    if n == 0 or (cnt is not None and n != cnt):
        print('!! count', n, 'for', a[:120]); sys.exit(1)
    s = re.sub(a, b, s) if regex else s.replace(a, b)
def block(start, end_marker, new):
    global s
    i = s.index(start); j = s.index(end_marker, i); s = s[:i] + new + s[j:]

# 標題、品牌、配色（BLACK YAK：黑＋橘）
rep('<title>PXG FW27 經銷訂貨</title>', '<title>BLACK YAK 27SS 12/18 經銷訂貨</title>', 1)
rep('/* PXG：沿用 DSTC 篩選版面 */', '/* BLACK YAK：沿用 DSTC 篩選版面 */', 1)
rep('--acc:#1a1a1a; --acc-ink:#ffffff; --acc-soft:#ececec;', '--acc:#c2410c; --acc-ink:#ffffff; --acc-soft:#fdeee4;', 1)
rep('--acc:#e8e8e8; --acc-ink:#111111; --acc-soft:#2a2a2a;', '--acc:#fb923c; --acc-ink:#111111; --acc-soft:#3a2214;', 2)
rep('--brand:#000000; --brand-ink:#ffffff; --brand-2:#000000;', '--brand:#141414; --brand-ink:#ffffff; --brand-2:#333333;', 3)
rep(':root{--heat:#333333;--btn-pri:#111111;--btn-sec-bg:#f2f2f2;--btn-sec-bd:#111111;--btn-sec-fg:#111111}', ':root{--heat:#c2410c;--btn-pri:#c2410c;--btn-sec-bg:#fdeee4;--btn-sec-bd:#c2410c;--btn-sec-fg:#9a3412}', 1)
rep('--heat:#9a9a9a;--btn-pri:#3a3a3a;--btn-sec-bg:#2a2a2a;--btn-sec-bd:#9a9a9a;--btn-sec-fg:#eeeeee', '--heat:#fb923c;--btn-pri:#c2410c;--btn-sec-bg:#3a2214;--btn-sec-bd:#fb923c;--btn-sec-fg:#fed7aa', 2)
rep("const OV_COL=['#111111','#555555','#8a8a8a','#c4c4c4',", "const OV_COL=['#141414','#c2410c','#fb923c','#fed7aa',", 1)
rep('<b>PXG</b><span>FW27 經銷訂貨</span>', '<b>BLACK YAK</b><span>27SS 12/18 經銷訂貨</span>', 1)

# 字串、key、前綴（新 key，跟舊 27SS 站分開）
rep('pxg-fw27-', 'byn-27ss-')
rep("'pxg-admin','pxg-admin',", "'pxg-admin','byn-admin',", 1)
rep("'pxg-", "'byn-")
rep('PXG27-', 'BYN27-')
rep('PXG_FW27', 'BLACKYAK_27SS_1218'); rep('PXG FW27', 'BLACK YAK 27SS 12/18'); rep('PXG 業務', 'BLACK YAK 業務')
rep('window.PXG_', 'window.BY_'); rep('PXG_REF.s', 'BY_REF.s')
rep('// 實體圖（rp.js）：PXG_RPI', '// 實體圖（rp.js）：BY_RPI', 1)
rep('// 同款借圖（rp.js PXG_RPB）', '// 同款借圖（rp.js BY_RPB）', 1)
rep('// 不一定正確的自己實拍（rp.js PXG_RPN）', '// 不一定正確的自己實拍（rp.js BY_RPN）', 1)
rep("const IMG_ROOT='BLACK YAK 27SS 12/18';", "const IMG_ROOT='BLACK YAK 27SS 1218';", 1)
rep('`BLACK YAK 27SS 12/18 ${fsName(sh)} 商品圖.zip`', '`BLACK YAK 27SS 1218 ${fsName(sh)} 商品圖.zip`', 1)
rep('全部：BLACK YAK 27SS 12/18/', '全部：BLACK YAK 27SS 1218/', 1)

# 資料檔版本、圖檔路徑（大圖共用 repo 根目錄 big/）
V = '20261217a'
for f in ['config', 'data', 'imgs', 'pc', 'rp', 'story']:
    rep(re.escape(f + '.js?v=') + r'\w+', f + '.js?v=' + V, 1, regex=True)
rep("const big = h=>`big/${h}.jpg`;", "const big = h=>`../big/${h}.jpg`;", 1)
rep("window.open('tree/?v=20261209b','_blank')", "window.open('tree/?v=" + V + "','_blank')", 1)

# 卡片：PXG 的「上市 日期」改 BLACK YAK「原廠到倉 日期」
rep("const whenOf=it=>it.launch?`上市 ${it.launch}`:'';  // 只寫上市日期，不寫 Drop 幾（Marc 12/08）",
    "const whenOf=it=>it.launch?`原廠到倉 ${it.launch}`:'';  // 原廠 12.17 訂單表 WAREHOUSE ETA", 1)

# 資料待更新說明
block('function dataNotes(web){', 'const PCC=new Map();', r'''function dataNotes(web){
  const nNoP=ITEMS.filter(i=>!i.price).length, nNoImg=ITEMS.filter(i=>!i.doll).length, nCN=ITEMS.filter(i=>/^9BY/.test(i.style)).length, nRPS=ITEMS.filter(i=>i.rpBorrow).length;
  const L=['商品清單：原廠 BLACKYAK_27SS ORDER FORM_EMERS（2026/12/17），共 '+ITEMS.length+' 款色；舊版 27SS 系統有、這份訂單表沒有的款色已拿掉',
    '台灣建議售價沿用 27SS 舊系統；原廠新增款比照同品名舊款'+(nNoP?`，還有 ${nNoP} 款色定價待定（含中國專屬款 ${nCN} 款色，原廠尚未提供售價）`:''),
    '尺寸依原廠訂單表 SIZE RANGE；中國專屬款（款號 9BY 開頭）是中國尺寸（160–195）',
    '到貨日期＝原廠 WAREHOUSE ETA，實際以出貨通知為準',
    '款式圖：原廠訂單表附圖或舊系統款式圖'+(nNoImg?`，${nNoImg} 款色原表沒附圖`:''),
    nRPS?`韓國舊款實拍：${nRPS} 款色附相似款實拍，僅供參考，顏色與細節以款式圖為準`:'商品實體圖待更新',
    '中文品名、材質由艾盟仕依原廠英文資料整理'];
  return L;
}
''')

# 分頁（系列）、月份、大類
TABS = ['日常機能', '涼感透氣', '登山健行', 'GORE-TEX／防水', '越野跑', '攀岩', 'DNS 頂規線', '配件', '鞋款']
rep("const SHEETS = ['2027.8.2 PRE-FALL','2027.8.16 BLACK DENIM','2027.9.13 DENIM LAYERED','2027.10.11 FALL ACTIVE','2027.11.15 EARLY WINTER','2027.12.13 WINTER CORE'];",
    'const SHEETS = ' + json.dumps(TABS, ensure_ascii=False) + ';', 1)
rep("const MONTH_ORDER = ['ETA 9月','ETA 10月','ETA 11月','ETA 12月','ETA 1月'];",
    "const MONTH_ORDER = ['ETA 10月','ETA 12月','ETA 1月','ETA 2月','ETA 3月','ETA 4月','ETA 7月','到倉待定'];", 1)
rep("const CG_ORDER=['上身','下身','配件'];", "const CG_ORDER=['上身','下身','配件','鞋類'];", 1)
rep("let S = {sheet:'2027.8.2 PRE-FALL',", "let S = {sheet:'日常機能',", 1)

# 系列介紹（原廠 27SS 商品簡報中文整理，沿用舊站 story.js 的 series）
ST = json.loads(subprocess.run(['node', '-e', f"global.window={{}};require('{ROOT}/story.js');console.log(JSON.stringify(window.BY_STORY.series))"], capture_output=True, text=True).stdout)
intro = {}
for t in TABS:
    k = t if t in ST else ('健行鞋' if t == '鞋款' else '配件|登山健行' if t == '配件' else None)
    if k and k in ST: intro[t] = {'t': ST[k]['gist'] + ''.join(ST[k].get('lines', [])), 'k': ''}
intro['鞋款'] = {'t': '健行鞋（EXUM、HYPER PULSE）、越野跑鞋（TRAIL-X）、YAK LOAD 高階登山鞋，加上 12.17 原廠新增的夏季涼拖鞋（ADVENTURE、SKY SHIFT）。', 'k': ''}
block('const SHEET_INTRO={', 'const SERIES_IMG={};',
      'const SHEET_INTRO=' + json.dumps(intro, ensure_ascii=False) + ';\nconst THEME_KEY={};\nconst THEME_BODY={};\nconst SERIES_HERO={};\n')
rep('<span>系列介紹（整理自原廠展示間說明）</span>', '<span>系列介紹（整理自原廠 27SS 商品簡報）</span>', 1)

# 尺寸：BLACK YAK 韓國尺寸（上衣胸圍號、下身腰圍、字母、配件 F／頭圍／襪、鞋 mm）；中國專屬款 160–195
block('// PXG 尺寸（原廠訂單表 Size index）', 'function SZL(z,it)', r'''// BLACK YAK 尺寸（原廠 12.17 訂單表 SIZE RANGE）：上衣 85–130（胸圍號）、中國專屬款 160–195、下身腰圍 66–106、字母 XS–3XL、帽 56–60、襪 24–26、配件 F、鞋 230–300
const SHOE=['230','235','240','245','250','255','260','265','270','275','280','285','290','300'];
const SZ_ORDER=['XS','S','M','L','XL','2XL','3XL','85','90','95','100','105','110','115','120','125','130','160','165','170','175','180','185','190','195','66','69','71','74','76','79','81','84','86','91','96','101','106','24','26','56','58','60','F',...SHOE];
const RUNS=window.BY_RUNS||{};  // 款號 → 同款各色開的尺寸聯集（data.js）
const SZ_NUM={};
''')
rep("// PXG：大類跟網頁一樣（上身／下身／配件）", "// BLACK YAK：大類跟網頁一樣（上身／下身／配件／鞋類）", 1)
rep("const AN_GROUPS=[['上身',[]],['下身',[]],['配件',[]]];", "const AN_GROUPS=[['上身',[]],['下身',[]],['配件',[]],['鞋類',[]]];", 1)
rep("系列寫成「上市日期｜主題」，例如 2027/10/11 上市｜Cymatics Precision（Fall Active）。", "系列寫成原廠產品線，例如 BP ｜ TREKKING。")
# 送到後台的明細欄放到倉日期
rep("'主題','上市日期','品類'", "'主題','到倉日期','品類'", 1)
rep("'主題':16,'上市日期':11,", "'主題':16,'到倉日期':11,", 1)
rep("|主題|Drop|上市日期|品類|", "|主題|Drop|上市日期|到倉日期|品類|", 1)
# 交單折數
rep("const HO_DISC=0.5;   // PXG 交單折數未確認，暫沿用 5 折；可在交單檔「總表」B4 改", "const HO_DISC=0.5;   // 折數統一 5 折，可在交單檔「總表」B4 改", 1)
rep("if(!confirm(`全部 ${n} 款色的高清圖約 630MB", "if(!confirm(`全部 ${n} 款色的高清圖約 300MB", 1)

# ── 原廠訂單表篩選（Marc 12/17：MUST ORDER 等原廠分類放進篩選）＋「原廠訂單表資訊」區塊 ──
rep('      <div class="lv lv-sr"><span class="lv-l">系列</span><div class="tabs" id="tabs" role="toolbar" aria-label="系列"></div></div>\n',
    '      <div class="lv lv-sr"><span class="lv-l">系列</span><div class="tabs" id="tabs" role="toolbar" aria-label="系列"></div></div>\n'
    '      <div class="lv lv-fx"><span class="lv-l">原廠標記</span><div class="tabs fxs" id="fx-tag" role="toolbar" aria-label="原廠標記"></div></div>\n'
    '      <div class="lv lv-fx"><span class="lv-l">原廠產品線</span><div class="tabs fxs" id="fx-line" role="toolbar" aria-label="原廠產品線"></div></div>\n'
    '      <div class="lv lv-fx"><span class="lv-l">原廠品類</span><div class="tabs fxs" id="fx-c2" role="toolbar" aria-label="原廠品類"></div></div>\n'
    '      <div class="lv lv-fx"><span class="lv-l">季節</span><div class="tabs fxs" id="fx-ssn" role="toolbar" aria-label="季節"></div></div>\n'
    '      <div class="lv lv-fx"><span class="lv-l">產地</span><div class="tabs fxs" id="fx-org" role="toolbar" aria-label="產地"></div></div>\n', 1)
rep('#tabs.tabs{flex-wrap:wrap;overflow:visible;gap:8px;min-width:0}',
    '#tabs.tabs{flex-wrap:wrap;overflow:visible;gap:8px;min-width:0}\n.fxs.tabs{flex-wrap:wrap;overflow:visible;gap:6px;min-width:0}.fxs .tab{padding:4px 10px;font-size:12.5px}.fxs .tab[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:var(--acc-ink)}\n.detail .oi p{white-space:pre-line;color:var(--muted)}', 1)
rep("  const t=totals(); const inG=i=>!S.gens.size||S.gens.has(i.gen), inCg=i=>!S.cgs.size||S.cgs.has(cgOf(i));",
    "  const t=totals(); const inG=i=>(!S.gens.size||S.gens.has(i.gen))&&inFx(i), inCg=i=>!S.cgs.size||S.cgs.has(cgOf(i));", 1)
rep("  $('#tabs').innerHTML = TAB_ORDER.map(s=>btn(s,'tab')).join('');\n}",
    "  $('#tabs').innerHTML = TAB_ORDER.map(s=>btn(s,'tab')).join('');\n  renderFx();\n}\n"
    "// 原廠訂單表篩選：原廠標記（HERO／MUST ORDER／CO）、原廠產品線（LINE1｜LINE2）、原廠品類（CATEGORY2），單選\n"
    "const FX_KEYS=[['tag','#fx-tag',['HERO','MUST ORDER','CO','未標示']],['line','#fx-line',null],['c2','#fx-c2',null],['ssn','#fx-ssn',['春季','夏季','四季（鞋款）']],['org','#fx-org',null]];\n"
    "const FX_LBL={HERO:'HERO 原廠主推','MUST ORDER':'MUST ORDER 必訂',CO:'CO 延續款','未標示':'未標示'};\n"
    "S.fx={tag:'',line:'',c2:'',ssn:'',org:''};\n"
    "function inFx(i,skip){ return FX_KEYS.every(([k])=>k===skip||!S.fx[k]||i[k]===S.fx[k]); }\n"
    "function renderFx(){ const inG=i=>!S.gens.size||S.gens.has(i.gen), inCg=i=>!S.cgs.size||S.cgs.has(cgOf(i));\n"
    "  for(const [k,sel,ord] of FX_KEYS){ const base=ITEMS.filter(i=>inG(i)&&inCg(i)&&inFx(i,k)); const cnt={}; base.forEach(i=>{ cnt[i[k]]=(cnt[i[k]]||0)+1; });\n"
    "    const vals=ord?ord.filter(v=>cnt[v]):Object.keys(cnt).sort((a,b)=>cnt[b]-cnt[a]);\n"
    "    const b=(v,l,n)=>`<button class=\"tab\" data-fx=\"${k}\" data-v=\"${esc(v)}\" aria-pressed=\"${S.fx[k]===v}\">${esc(l)}<small>${n}</small></button>`;\n"
    "    $(sel).innerHTML=b('','全部',base.length)+vals.map(v=>b(v,FX_LBL[v]||v,cnt[v])).join(''); } }\n"
    "document.addEventListener('click',e=>{ const b=e.target.closest('[data-fx]'); if(!b) return; S.fx[b.dataset.fx]=b.dataset.v; fixSel(); renderTabs(); renderList(); toListTop(); });", 1)
rep("function fixSel(){ const inG=i=>!S.gens.size||S.gens.has(i.gen);", "function fixSel(){ const inG=i=>(!S.gens.size||S.gens.has(i.gen))&&inFx(i);", 1)
rep("    if(S.gens.size && !S.gens.has(i.gen)) return false;\n    if(S.q){", "    if(S.gens.size && !S.gens.has(i.gen)) return false;\n    if(!inFx(i)) return false;\n    if(S.q){", 1)
rep("const hay=[i.zh,i.en,i.style,i.sku,i.color,i.cc,i.cat,i.drop,i.series,i.no?'#'+i.no:'']", "const hay=[i.zh,i.en,i.style,i.sku,i.color,i.cc,i.cat,i.drop,i.series,i.tag,i.line,i.c2,i.ssn,i.org,i.sample,i.no?'#'+i.no:'']", 1)
rep("${it.fab?`<div><h4>材質與版型</h4><p>${esc(it.fab)}</p></div>`:''}</div>`:''}",
    "${it.fab?`<div><h4>材質與版型</h4><p>${esc(it.fab)}</p></div>`:''}${it.oi?`<div class=\"oi\"><h4>原廠訂單表資訊</h4><p>${esc(it.oi)}</p></div>`:''}</div>`:''}", 2)
rep("    ['#gens','#cgs'].forEach(function(id){ var b=pressed(id);", "    ['#gens','#cgs','#fx-tag','#fx-line','#fx-c2','#fx-ssn','#fx-org'].forEach(function(id){ var b=pressed(id);", 1)
rep("  ['list','tabs','subtabs','gens','cgs'].forEach(function(id){", "  ['list','tabs','subtabs','gens','cgs','fx-tag','fx-line','fx-c2','fx-ssn','fx-org'].forEach(function(id){", 1)
rep("  if(crumbX) crumbX.addEventListener('click',function(){ ['[data-gn=\"\"]','[data-cg=\"\"]']", "  if(crumbX) crumbX.addEventListener('click',function(){ ['[data-fx=\"tag\"][data-v=\"\"]','[data-fx=\"line\"][data-v=\"\"]','[data-fx=\"c2\"][data-v=\"\"]','[data-fx=\"ssn\"][data-v=\"\"]','[data-fx=\"org\"][data-v=\"\"]','[data-gn=\"\"]','[data-cg=\"\"]']", 1)

rep('PXG 的下單方式完全一樣', 'BLACK YAK 的下單方式完全一樣', 1)
left = [m.start() for m in re.finditer('PXG', s)]
open(os.path.join(ROOT, '1217/index.html'), 'w').write(s)
print('ok; PXG 剩', len(left), '處：', [s[max(0, i - 40):i + 30].replace('\n', ' ') for i in left[:12]])

# 款數顯示（2026-12-18）
import subprocess; subprocess.run([sys.executable if 'sys' in dir() else 'python3', os.path.join(ROOT, 'tools/v1217/patch_style_count.py')], check=True)
subprocess.run([sys.executable if 'sys' in dir() else 'python3', os.path.join(ROOT, 'tools/v1217/patch_admin_amount.py')], check=True)
subprocess.run([sys.executable if 'sys' in dir() else 'python3', os.path.join(ROOT, 'tools/v1217/patch_color_ref.py')], check=True)
