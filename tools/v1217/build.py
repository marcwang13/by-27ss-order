"""12.17 原廠 ORDER FORM → 1217/data.js、1217/imgs.js、big/ 新圖
用法：python3 tools/v1217/build.py <form_full.json> <cellimg.json> <media 資料夾>
"""
import json, sys, re, os, io, hashlib, base64, collections, copy
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from names import ZH
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = json.load(open(sys.argv[1])); CI = json.load(open(sys.argv[2])); MEDIA = sys.argv[3]
src = open(os.path.join(ROOT, 'data.js')).read()
i = src.index('window.BY_RUNS')
OLD = json.loads(src[src.index('['):i].rstrip().rstrip(';'))
REST = src[i:]
IMG = json.loads(open(os.path.join(ROOT, 'imgs.js')).read().split('=', 1)[1].rstrip().rstrip(';'))
old = {d['sku']: d for d in OLD}
ostyle = collections.defaultdict(list)
for d in OLD: ostyle[d['style']].append(d)
nn = lambda x: re.sub(r'#\d+$', '', re.sub(r'\s+', ' ', str(x or '').upper().strip())).replace(' ', '')
oname = {}
for d in OLD: oname.setdefault(nn(d['en']), d)
# 顏色中英對照
colzh = {}
for d in OLD:
    p = d['color'].split(' ', 1)
    if len(p) == 2: colzh.setdefault(p[1].upper(), d['color'])
SZ = {'XS': '0XS', 'S': '00S', 'M': '00M', 'L': '00L', 'XL': '0XL', 'XXL': 'XXL', '3XL': '3XL'}
def sizes(v):
    if v in (None, '', '컬러확인'): return ['999']
    out = []
    for t in re.split(r"[,.\s]+", str(v).strip()):  # 原表 2BYXXMW905 寫「S,M.L」
        if not t: continue
        out.append(SZ.get(t.upper(), t))
    return out or ['999']
CAT = {'CREW NECK T-SHIRT': '圓領T恤', 'COLLARED T-SHIRT': 'POLO衫', 'ZIP-UP T-SHIRT': '拉鍊T恤', 'SHORTS': '短褲', 'PANTS': '長褲',
       'GORE-TEX JACKET': 'GORE-TEX外套', 'JACKET': '外套', 'PADDED JACKET': '鋪棉外套', 'SET-UP JACKET': '套裝外套', 'SET-UP PANTS': '套裝長褲',
       'HAT': '帽子', 'BACKPACK': '背包', 'GLOVES': '手套', 'TREKKING POLES': '登山杖', 'ACC BAG': '配件包', 'SOCKS': '襪子',
       'SUNGLASS': '太陽眼鏡', 'LANTERN ACC': '燈具', 'OTHER ACC': '其他配件'}
GEN = {'MEN': '男', 'WOMEN': '女', 'UNI': '中性'}
def sheet_of(f):
    c1, c2 = f['CATEGORY1'], f['CATEGORY2']
    if c1 == 'FTW': return '鞋款'
    if c1 == 'ACC': return '配件'
    return '下身' if c2 in ('SHORTS', 'PANTS', 'SET-UP PANTS') else '上身'
def mon_of(f, sheet):
    l1, l2, c2, sty = f['LINE1'] or '', f['LINE2'] or '', f['CATEGORY2'], f['STYLE CODE']
    if sheet == '鞋款':
        if str(sty).startswith('ABYSHMV'): return '涼拖鞋'
        return '越野跑鞋' if 'TRAIL-X' in str(f['PRODUCT NAME']) else '健行鞋'
    if 'DNS' in l2 or 'Collection' in l1: return 'DNS 頂規線'
    if c2 == 'GORE-TEX JACKET': return 'GORE-TEX／防水'
    if l2 == 'TRAIL RUNNING': return '越野跑'
    if l2 == 'TREKKING': return '登山健行'
    return '日常機能'
def ymd(v):
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', str(v or ''))
    return f'{int(m.group(2))}/{int(m.group(3))}' if m else ''
# 浮動圖（drawing1.xml，第 9 欄 PICTURE），儲存格內嵌圖沒有時用
FLOAT = {}
_dx = os.path.join(os.path.dirname(MEDIA.rstrip('/')), 'drawings')
if os.path.exists(os.path.join(_dx, 'drawing1.xml')):
    _d = open(os.path.join(_dx, 'drawing1.xml')).read(); _r = open(os.path.join(_dx, '_rels', 'drawing1.xml.rels')).read()
    _t = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="([^"]+)"', _r)) or {a: b for b, a in re.findall(r'Target="([^"]+)"[^>]*Id="(rId\d+)"', _r)}
    for c, r, rid in re.findall(r'<xdr:from><xdr:col>(\d+)</xdr:col>.*?<xdr:row>(\d+)</xdr:row>.*?r:embed="(rId\d+)"', _d, re.S):
        if c == '8': FLOAT.setdefault(f'I{int(r) + 1}', _t[rid])
def put_img(row):
    p = CI.get(f'I{row}') or FLOAT.get(f'I{row}')
    if not p: return None
    fn = os.path.join(MEDIA, os.path.basename(p))
    raw = open(fn, 'rb').read(); h = hashlib.md5(raw).hexdigest()[:12]
    if h not in IMG:
        im = Image.open(io.BytesIO(raw)).convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[3]); im = bg
        b = im.copy(); b.thumbnail((1200, 1200)); b.save(os.path.join(ROOT, 'big', h + '.jpg'), quality=88)
        t = im.copy(); t.thumbnail((360, 360)); buf = io.BytesIO(); t.save(buf, 'JPEG', quality=80)
        IMG[h] = 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
    return h
items, report = [], {'kept': [], 'newcolor': [], 'newstyle': [], 'skipped': [], 'dropped': [], 'imgadded': []}
seen = set()
# 2026-12-18：原廠表尺寸寫「컬러확인」或空白時，用同款其他顏色的尺寸；整款都沒有就用下面的補值（同類款的尺寸段）
SZ_FIX = {'1BYZTMW502': '90, 95, 100, 105'}   # 女款拉鍊T：原表三色都沒填，比照其他女款拉鍊T
GEN_FIX = {'9BYPDSW003': 'WOMEN'}              # 原表性別寫 MEN，但品名 #2、尺寸 160–175 是女款
_sib = {}
for _f in F:
    if _f['SIZE RANGE'] not in (None, '', '컬러확인'): _sib.setdefault(_f['STYLE CODE'], _f['SIZE RANGE'])
for _f in F:
    if _f['SIZE RANGE'] in (None, '', '컬러확인') and _f['STYLE CODE'] and str(_f.get('CATEGORY2')) != 'TREKKING POLES':
        _v = SZ_FIX.get(_f['STYLE CODE']) or _sib.get(_f['STYLE CODE'])
        if _v: _f['SIZE RANGE'] = _v
    if _f['STYLE CODE'] in GEN_FIX: _f['GENDER'] = GEN_FIX[_f['STYLE CODE']]
for f in F:
    sku, sty = str(f['CODE&COLOR']), f['STYLE CODE']
    if not sty or sty in (0, '0') or sku in seen:
        report['skipped'].append({'row': f['_row'], 'sku': sku, 'name': f['PRODUCT NAME'], 'color': f['COLOR'], 'why': '原廠表沒有款號' if not sty or sty in (0,'0') else '重複列'}); continue
    seen.add(sku)
    hero = f['MUST ORDER  / HERO / CO'] or ''
    if sku in old:
        it = copy.deepcopy(old[sku]); report['kept'].append(sku)
        if f['SIZE RANGE'] not in (None, '', '컬러확인'): it['sizes'] = sizes(f['SIZE RANGE'])  # 2026-12-18 Marc：尺寸段一律照 12/17 原廠表
        if not it.get('doll'):
            h = put_img(f['_row'])
            if h: it['doll'] = h; report['imgadded'].append(sku)
    else:
        sib = ostyle.get(sty, [None])[0] or oname.get(nn(f['PRODUCT NAME']))
        sheet = sheet_of(f)
        col = colzh.get(str(f['COLOR']).upper(), str(f['COLOR']))
        it = copy.deepcopy(sib) if sib and sib['style'] == sty else None
        if it:
            report['newcolor'].append(sku)
            it.update({'id': f'{sty}-{f["COLOR CODE"]}', 'color': col, 'cc': f['COLOR CODE'], 'sku': sku, 'doll': put_img(f['_row']) or '',
                       'photos': [], 'sizes': sizes(f['SIZE RANGE']) if f['SIZE RANGE'] else it['sizes']})
            it.pop('krp', None); it.pop('prods', None)
        else:
            report['newstyle'].append(sku)
            china = str(sty).startswith('9BY')
            zh = ZH.get(sty) or str(f['PRODUCT NAME'])
            if china: zh = '【中國專屬】' + zh
            eta = ymd(f['WAREHOUSE ETA'])
            it = {'id': f'{sty}-{f["COLOR CODE"]}', 'sheet': sheet, 'no': 900, 'mon': mon_of(f, sheet),
                  'monTag': f'原廠預計 {eta} 到倉' if eta else '', 'theme': mon_of(f, sheet), 'drop': 'FOOTWEAR' if sheet == '鞋款' else 'CORE',
                  'cat': CAT.get(f['CATEGORY2'], '涼拖鞋' if str(sty).startswith('ABYSHMV') else ('越野跑鞋' if 'TRAIL-X' in str(f['PRODUCT NAME']) else ('健行鞋' if sheet == '鞋款' else '其他'))),
                  'gen': GEN.get(f['GENDER'], '中性'), 'style': sty, 'zh': zh, 'en': re.sub(r'^\[[^\]]*\]\s*|^1JKBY-\S+\s*', '', str(f['PRODUCT NAME'])),
                  'color': col, 'cc': f['COLOR CODE'], 'sku': sku, 'icon': 'GORE-TEX' if 'GORE' in str(f['PRODUCT NAME']).upper() or '고어' in str(f['PRODUCT NAME']) else '',
                  'fab': f['FABRIC COMPOSITION'] or '', 'series': f'產地 {f["ORIGIN"]}' if f['ORIGIN'] else '', 'ov': '', 'dt': '', 'tech': '',
                  'note': '中國專屬款，原廠尚未提供售價' if china else '', 'launch': '', 'eta': eta, 'krw': None, 'sizes': sizes(f['SIZE RANGE']),
                  'doll': put_img(f['_row']) or '', 'run': sty, 'part': 'top', 'whl': False, 'whlr': '', 'price': None, 'tw': '',
                  'info': str(f['PRODUCT DESCRIPTION'] or '').strip()[:600]}
            ref = oname.get(nn(f['PRODUCT NAME']))
            if ref and ref.get('price'): it['price'] = ref['price']; it['note'] = (it['note'] + '；' if it['note'] else '') + f'售價比照同品名 {ref["style"]}'
    it['hero'] = hero
    it['ffeat'] = str(f['PRODUCT FEATURE'] or '')
    items.append(it)
fs = {it['sku'] for it in items}
report['dropped'] = [{'sku': d['sku'], 'style': d['style'], 'zh': d['zh'], 'color': d['color'], 'price': d['price']} for d in OLD if d['sku'] not in fs]
# 排序：沿用舊站分頁／系列順序，新款排在同分頁最後
order = {'上身': 0, '下身': 1, '配件': 2, '鞋款': 3}
for n, it in enumerate(items): it['_o'] = n
items.sort(key=lambda x: (order.get(x['sheet'], 9), x.get('no', 900), x['_o']))
for it in items: it.pop('_o', None)
# BY_RUNS／CFG 補新尺寸
runs = json.loads(REST[REST.index('=') + 1:REST.index(';\n')]) if ';\n' in REST else {}
used = set()
for it in items: used.update(it['sizes'])
cfg_i = REST.index('window.BY_CFG=')
cfg = json.loads(REST[cfg_i + len('window.BY_CFG='):].split(';\n')[0].rstrip(';'))
szo = cfg['szOrder']
cn = sorted([s for s in used if s not in szo and re.fullmatch(r'1[5-9]\d', s)], key=int)
szo[:0] = cn
for s in sorted(used):
    if s not in szo: szo.append(s)
if '涼拖鞋' not in cfg['months']: cfg['months'].append('涼拖鞋')
for it in items:
    r = runs.setdefault(it['run'], [])
    for s in it['sizes']:
        if s not in r: r.append(s)
    runs[it['run']] = [s for s in szo if s in r]
out = os.path.join(ROOT, 'tools/v1217'); os.makedirs(out, exist_ok=True)
rest_tail = REST[cfg_i:].split(';\n', 1)[1] if ';\n' in REST[cfg_i:] else ''
with open(os.path.join(out, '_by_format_data.js'), 'w') as fh:
    fh.write('window.SDR_ITEMS=' + json.dumps(items, ensure_ascii=False) + ';\n')
    fh.write('window.BY_RUNS=' + json.dumps(runs, ensure_ascii=False) + ';\n')
    fh.write('window.BY_CFG=' + json.dumps(cfg, ensure_ascii=False) + ';\n' + rest_tail)
need = set()
for it in items:
    for h in [it.get('doll')] + (it.get('photos') or []) + ((it.get('krp') or {}).get('p') or []) + (it.get('prods') or []):
        if h: need.add(h)
with open(os.path.join(ROOT, '1217', 'imgs.js'), 'w') as fh:
    fh.write('window.SDR_IMG=' + json.dumps({h: IMG[h] for h in need if h in IMG}) + ';')
json.dump(report, open(os.path.join(ROOT, 'tools/v1217/report.json'), 'w'), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in report.items()}, 'items', len(items), 'imgs', len(need), 'noimg', sum(1 for it in items if not it.get('doll') and not it.get('photos')), 'noprice', sum(1 for it in items if not it.get('price')))
print('REST tail starts:', rest_tail[:80])
