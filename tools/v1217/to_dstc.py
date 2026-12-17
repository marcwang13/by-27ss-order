"""把 1217 版 BY 格式資料（tools/v1217/build.py 產生的 1217/data.js）轉成 DSTC 架構的 data.js／rp.js／pc.js
用法：python3 tools/v1217/to_dstc.py <form_full.json>   （在 repo 根目錄執行；先跑 build.py）
"""
import json, sys, os, re, collections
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
out, RP, RPS = [], {}, {}
for n, d in enumerate(D, 1):
    f = F.get(d['sku'], {})
    m, ed = eta(f)
    if not m:
        mm = re.search(r'(\d+)\s*月', d.get('monTag') or ''); m = int(mm.group(1)) if mm else None
    sizes = [LBL.get(z, z) for z in d['sizes']]
    div = 'FTW' if d['sheet'] == '鞋款' else 'ACC' if d['sheet'] == '配件' else 'APP'
    info = (d.get('info') or '').strip()
    desc = str(f.get('PRODUCT DESCRIPTION') or '').strip()
    feat = str(f.get('PRODUCT FEATURE') or '').strip()
    tags = [HERO[x] for x in [str(f.get('MUST ORDER  / HERO / CO') or '').strip()] if x in HERO]
    if d.get('icon'): tags.append(d['icon'])
    it = {'id': d['id'], 'sheet': tab(d), 'no': str(n), 'mon': f'ETA {m}月' if m else '到倉待定',
          'theme': d['cat'] if div != 'APP' else '', 'series': ' ｜ '.join(x for x in [f.get('LINE1') or '', f.get('LINE2') or ''] if x),
          'drop': '', 'cat': d['cat'], 'gen': d['gen'], 'style': d['style'], 'zh': d['zh'], 'en': d['en'] or str(f.get('PRODUCT NAME') or ''),
          'color': d['color'], 'cc': d['cc'], 'sku': d['sku'],
          'fab': '\n'.join(x for x in [('材質：' + str(f['FABRIC COMPOSITION'])) if f.get('FABRIC COMPOSITION') else (d.get('fab') or ''), ('主布料：' + str(f['MAIN FABRIC'])) if f.get('MAIN FABRIC') else ''] if x),
          'tech': d.get('tech') or '', 'ov': (feat and '原廠重點：' + feat) or d.get('ov') or '',
          'dt': info or (('原廠說明（英文）：' + desc) if desc else ''), 'icon': '・'.join(tags),
          'seg': '', 'launch': ed, 'price': d.get('price'), 'sizes': sizes, 'doll': d.get('doll') or '',
          'part': 'bottom' if d['sheet'] == '下身' else 'top', 'run': d['style'], 'div': div,
          'note': d.get('note') or '', 'sample': str(f.get('SAMPLE CODE') or ''), 'origin': str(f.get('ORIGIN') or ''),
          'etd': (lambda v: f'{v[:4]}/{int(v[5:7])}/{int(v[8:10])}' if re.match(r'\d{4}-\d{2}-\d{2}', v) else '')(str(f.get('FACTORY ETD') or ''))}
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
O = os.path.join(ROOT, '1217')
open(os.path.join(O, 'data.js'), 'w').write('/* BLACK YAK 27SS 經銷訂貨（原廠 12.17 ORDER FORM）商品資料：tools/v1217/build.py＋to_dstc.py 產生。一筆＝一個款色。price＝台灣建議售價（沿用 27SS 舊站，新款比照同品名；沒有就是定價待定）。 */\nwindow.SDR_ITEMS=' + json.dumps(out, ensure_ascii=False) + ';\nwindow.BY_RUNS=' + json.dumps(RUNS, ensure_ascii=False) + ';\n')
open(os.path.join(O, 'rp.js'), 'w').write('// BLACK YAK 27SS 舊款實拍（韓國相似款），沿用 27SS 舊站 krp。BY_RP: 圖檔鍵 → [寬,高]（../big/<鍵>.jpg）；BY_RPS: 款號 → 同款參考照\nwindow.BY_RP=' + json.dumps(RP) + ';\nwindow.BY_RPI={};window.BY_RPB={};window.BY_RPN={};\nwindow.BY_RPS=' + json.dumps(RPS, ensure_ascii=False) + ';\n')
open(os.path.join(O, 'pc.js'), 'w').write('window.BY_PC={};\n')
allsz = []
for it in out:
    for z in it['sizes']:
        if z not in allsz: allsz.append(z)
print('items', len(out), collections.Counter(i['sheet'] for i in out), 'rps', len(RPS), 'sizes', allsz)
print(collections.Counter(i['mon'] for i in out))
