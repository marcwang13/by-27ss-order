"""把 1217 版 BY 格式資料（tools/v1217/build.py 產生的 1217/data.js）轉成 DSTC 架構的 data.js／rp.js／pc.js
用法：python3 tools/v1217/to_dstc.py <form_full.json>   （在 repo 根目錄執行；先跑 build.py）
"""
import json, sys, os, re, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zh_text as Z
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, 'tools/v1217/_by_format_data.js')).read()
D = json.JSONDecoder().raw_decode(src[src.index('['):])[0]
F = {str(f['CODE&COLOR']): f for f in json.load(open(sys.argv[1]))}
LBL = {'0XS': 'XS', '00S': 'S', '00M': 'M', '00L': 'L', '0XL': 'XL', 'XXL': '2XL', '3XL': '3XL', '999': 'F'}
TABS = ['日常機能', '涼感透氣', '登山健行', 'GORE-TEX／防水', '越野跑', '攀岩', 'DNS 頂規線', '配件', '鞋款']
def tab(d):
    if d['sheet'] == '配件': return '配件'
    if d['sheet'] == '鞋款': return '鞋款'
    return d['mon'] if d['mon'] in TABS else '日常機能'
def eta(f):
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', str(f.get('WAREHOUSE ETA') or ''))
    return (int(m.group(2)), f'{m.group(1)}/{int(m.group(2))}/{int(m.group(3))}') if m else (None, '')
HERO = {'HERO': '原廠主推 HERO', 'MUST ORDER': '原廠必訂 MUST ORDER'}
_U = json.load(open('/home/claude/form/uniq.json')) if os.path.exists('/home/claude/form/uniq.json') else {'desc': []}
DZH = dict(zip(_U['desc'], Z.DESC))
SSN = lambda f: {'SPRING': '春季', 'SUMMER': '夏季', 'OFF-SEASOON': '四季（鞋款）'}.get(str(f.get('SEASON')), str(f.get('SEASON') or '未標示'))
def fabzh(t):
    t = str(t or '').strip()
    for a, b in Z.FAB: t = re.sub(r'\b' + re.escape(a) + r'\b', b, t)
    return t.replace(' / ', '／').replace(': ', '：').replace(', ', '、')
out, RP, RPS = [], {}, {}
for n, d in enumerate(D, 1):
    f = F.get(d['sku'], {})
    m, ed = eta(f)
    if not m:
        mm = re.search(r'(\d+)\s*月', d.get('monTag') or ''); m = int(mm.group(1)) if mm else None
    sizes = [LBL.get(z, z) for z in d['sizes']]
    div = 'FTW' if d['sheet'] == '鞋款' else 'ACC' if d['sheet'] == '配件' else 'APP'
    info = (d.get('info') or '').strip()
    if not re.search(r'[\u4e00-\u9fff]', info): info = ''   # 新款 info 是原廠英文說明，改用下面的中文翻譯
    desc = str(f.get('PRODUCT DESCRIPTION') or '').strip()
    dzh = DZH.get(desc, desc)
    featr = str(f.get('PRODUCT FEATURE') or '').strip(); feat = Z.FEAT.get(featr, featr)
    tagr = str(f.get('MUST ORDER  / HERO / CO') or '').strip()
    tags = [HERO[x] for x in [tagr] if x in HERO]
    if d.get('icon'): tags.append(d['icon'])
    c1, c2 = Z.CAT1.get(f.get('CATEGORY1') or '', f.get('CATEGORY1') or ''), Z.CAT2.get(f.get('CATEGORY2') or '', f.get('CATEGORY2') or '')
    l1, l2 = Z.LINE1.get(f.get('LINE1') or '', f.get('LINE1') or ''), Z.LINE2.get(f.get('LINE2') or '', f.get('LINE2') or '')
    line = '｜'.join(x for x in [l1, l2] if x and x != l1) if l1 else l2
    line = (l1 + ('｜' + l2 if l2 and l2 not in l1 else '')) if l1 else l2
    org = Z.ORIGIN.get(str(f.get('ORIGIN') or '').upper(), str(f.get('ORIGIN') or ''))
    logo = str(f.get('WORKBOOK LOGO') or '').strip()
    etd = (lambda v: f'{v[:4]}/{int(v[5:7])}/{int(v[8:10])}' if re.match(r'\d{4}-\d{2}-\d{2}', v) else '')(str(f.get('FACTORY ETD') or ''))
    dt = '\n'.join(x for x in [dzh, ('原廠重點：' + feat) if feat else '', ('簡報重點：' + info) if info else '', d.get('tech') or ''] if x)
    fab = '\n'.join(x for x in [('材質：' + fabzh(f['FABRIC COMPOSITION'])) if f.get('FABRIC COMPOSITION') else (d.get('fab') or ''), ('標示：' + logo) if logo else '', ('產地：' + org) if org else ''] if x)
    oi = '\n'.join(x for x in [('原廠分類：' + c1 + ('／' + c2 if c2 else '')) if c1 else '', ('原廠產品線：' + line) if line else '', ('原廠標記：' + Z.TAG.get(tagr, tagr)) if tagr else '',
                              ('原廠尺寸：' + str(f.get('SIZE RANGE'))) if f.get('SIZE RANGE') not in (None, '') else '', ('原廠樣品號：' + str(f['SAMPLE CODE'])) if f.get('SAMPLE CODE') else '',
                              ('工廠出貨 ETD：' + etd) if etd else '', ('原廠到倉 ETA：' + ed) if ed else '', ('季節：' + SSN(f)) if f.get('SEASON') else '', ('年份：' + str(f.get('YEAR'))) if f.get('YEAR') else '', ('訂單狀態：' + str(f.get('ORDER STATUS'))) if f.get('ORDER STATUS') else '', ('原廠供應商：' + str(f.get('VENDOR'))) if f.get('VENDOR') else '', '韓國 MSRP／WSP：原廠訂單表未提供'] if x)
    it = {'id': d['id'], 'sheet': tab(d), 'no': str(n), 'mon': f'ETA {m}月' if m else '到倉待定',
          'theme': d['cat'] if div != 'APP' else '', 'series': line,
          'drop': '', 'cat': d['cat'], 'gen': d['gen'], 'style': d['style'], 'zh': d['zh'], 'en': d['en'] or str(f.get('PRODUCT NAME') or ''),
          'color': d['color'], 'cc': d['cc'], 'sku': d['sku'], 'fab': fab, 'tech': '', 'ov': ('原廠重點：' + feat) if feat else '',
          'dt': dt, 'oi': oi, 'icon': '・'.join(tags), 'tag': {'HERO': 'HERO', 'MUST ORDER': 'MUST ORDER', 'CO': 'CO'}.get(tagr, '未標示'),
          'line': line or '未標示', 'c2': c2 or d['cat'], 'ssn': SSN(f), 'org': org or '未標示',
          'seg': '', 'launch': ed, 'price': d.get('price'), 'sizes': sizes, 'doll': d.get('doll') or '',
          'part': 'bottom' if d['sheet'] == '下身' else 'top', 'run': d['style'], 'div': div,
          'note': d.get('note') or '', 'sample': str(f.get('SAMPLE CODE') or ''), 'origin': org, 'etd': etd}
    k = d.get('krp')
    if k and k.get('p') and d['style'] not in RPS:
        ps = []
        for h in k['p']:
            p = os.path.join(ROOT, 'big', h + '.jpg')
            if os.path.exists(p):
                RP[h] = list(Image.open(p).size); ps.append([h, f'舊款實拍（{k.get("lvl","相似款")}：{k.get("nm","")} {k.get("yr","")}）'])
        if ps: RPS[d['style']] = {'n': f'這是韓國舊款 {k.get("nm","")}（{k.get("yr","")}，{k.get("lvl","相似款")}）的實拍，跟 27SS {{色}} 不一定相同，僅供參考', 'p': ps, 'pri': 0}
    out.append(it)
SZO = ['XS','S','M','L','XL','2XL','3XL','85','90','95','100','105','110','115','120','125','130','160','165','170','175','180','185','190','195','66','69','71','74','76','79','81','84','86','91','96','101','106','24','26','56','58','60','F','230','235','240','245','250','255','260','265','270','275','280','285','290','300']
RUNS = {}
for it in out:
    u = RUNS.setdefault(it['run'], set()); u.update(it['sizes'])
RUNS = {k: [z for z in SZO if z in v] + sorted(z for z in v if z not in SZO) for k, v in RUNS.items()}
# 沒圖的款色借同款其他色的圖（原廠表常是一張圖放多色，Marc 12/17：每張卡都要放）
_sty = {}
for it in out:
    if it['doll']: _sty.setdefault(it['style'], it['doll'])
for it in out:
    if not it['doll'] and it['style'] in _sty:
        it['doll'] = _sty[it['style']]; it['imgShared'] = 1
O = os.path.join(ROOT, '1217')
open(os.path.join(O, 'data.js'), 'w').write('/* BLACK YAK 27SS 經銷訂貨（原廠 12.17 ORDER FORM）商品資料：tools/v1217/build.py＋to_dstc.py 產生。一筆＝一個款色。price＝台灣建議售價（沿用 27SS 舊站，新款比照同品名；沒有就是定價待定）。 */\nwindow.SDR_ITEMS=' + json.dumps(out, ensure_ascii=False) + ';\nwindow.BY_RUNS=' + json.dumps(RUNS, ensure_ascii=False) + ';\n')
# 2026-12-18：韓國官方圖庫的實體圖（tools/v1217/web_photos.py 產生）
_wf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web', 'web_rp.json')
WEB = json.load(open(_wf)) if os.path.exists(_wf) else {'RP': {}, 'RPI': {}, 'RPN': {}}
RP.update(WEB['RP'])
_cf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web', 'cref.json')
CREF = json.load(open(_cf)) if os.path.exists(_cf) else {'RP': {}, 'CREF': {}}
RP.update(CREF['RP'])
open(os.path.join(O, 'rp.js'), 'w').write('// BLACK YAK 27SS 舊款實拍（韓國相似款），沿用 27SS 舊站 krp。BY_RP: 圖檔鍵 → [寬,高]（../big/<鍵>.jpg）；BY_RPS: 款號 → 同款參考照\nwindow.BY_RP=' + json.dumps(RP) + ';\nwindow.BY_RPI=' + json.dumps(WEB['RPI'], ensure_ascii=False) + ';window.BY_RPB={};window.BY_CREF=' + json.dumps(CREF['CREF'], ensure_ascii=False) + ';window.BY_RPN=' + json.dumps(WEB['RPN'], ensure_ascii=False) + ';\nwindow.BY_RPS=' + json.dumps(RPS, ensure_ascii=False) + ';\n')
open(os.path.join(O, 'pc.js'), 'w').write('window.BY_PC={};\n')
allsz = []
for it in out:
    for z in it['sizes']:
        if z not in allsz: allsz.append(z)
print('items', len(out), collections.Counter(i['sheet'] for i in out), 'rps', len(RPS), 'sizes', allsz)
print(collections.Counter(i['mon'] for i in out))
