"""2026-12-18 Marc：卡片加「顏色參考」— 找 BLACK YAK 官方圖庫裡同色碼（BLACK YAK 色碼表同一個顏色）的任何一款照片，只用來看顏色，不必是相近款。
同大類優先（服裝找服裝、配件找配件、鞋找鞋），再挑最新一季。27SS 本款已有官網照的款色不用。
輸出 tools/v1217/web/cref.json：{RP, CREF: 款色 id → [圖檔鍵, 說明]}，由 to_dstc.py 併進 1217/rp.js（window.BY_CREF）。
"""
import json, os, subprocess, hashlib, collections, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, 'web'); ROOT = os.path.dirname(os.path.dirname(H))
s = open(os.path.join(ROOT, '1217/data.js')).read(); N = json.JSONDecoder().raw_decode(s[s.index('['):])[0]
CAT = json.load(open(f'{W}/cat.json')); P = json.load(open(f'{W}/probe.json')); P2 = json.load(open(f'{W}/probe2.json'))
YR = {'X': '2027', 'W': '2027', 'V': '2026', 'U': '2025', 'T': '2024', 'S': '2023'}
pool = collections.defaultdict(dict)   # cc -> {code: (yr, name)}
for v in CAT.values(): pool[str(v['cc'])][v['code']] = (v['yr'], v['name'])
for k, L in P2.items():
    for code, yr, cc in L: pool[cc].setdefault(code, (yr, ''))
def url(code, yr, cc): return f"https://picweb.blackyak.com/workbook/{yr}_BY/{code}_{cc}/{code}_{cc}_WMain_view_860_FRONT.jpg"
def ok(u): return subprocess.run(['curl', '-s', '-o', '/dev/null', '-m', '20', '-w', '%{http_code}', u], capture_output=True, text=True).stdout == '200'
# 圖庫裡找不到的色碼：拿商城所有款去試
need = ['NG']   # 2026-12-18 試過全部色碼，只有 NG 在圖庫找得到；其他用下面 APPROX 近似色
codes = {}
for v in CAT.values(): codes[v['code']] = (v['yr'], v['name'])
for k, L in P2.items():
    for code, yr, cc in L: codes.setdefault(code, (yr, ''))
tasks = [(cc, c, y, n) for cc in need for c, (y, n) in codes.items()]
with cf.ThreadPoolExecutor(48) as ex:
    for t, r in zip(tasks, ex.map(lambda t: ok(url(t[1], t[2], t[0])), tasks)):
        if r: pool[t[0]][t[1]] = (t[2], t[3])
print('補找色碼', {cc: len(pool[cc]) for cc in need})
DIV = lambda code: 'FTW' if code.startswith('ABY') else ('ACC' if code.startswith('2BY') else 'APP')
# 圖庫找不到的色碼，用 BLACK YAK 色碼表裡最接近的顏色（說明寫「近似色」）
APPROX = {'0': ['BK'], '1': ['DY', 'CH'], '1L': ['LM'], 'BX': ['GB', 'B0'], 'C6': ['LT', 'BR'], 'CV': ['PU'], 'DX': ['PU', 'L6'],
          'G6': ['MI', 'LX'], 'G8': ['GG', 'SV'], 'K4': ['LK', 'LX'], 'KN': ['KH', 'KG'], 'LP': ['PU', 'L6'], 'LQ': ['MI', 'SB'],
          'RS': ['RP', 'PI'], 'UN': ['NA', 'DA'], 'BU': ['BU', 'DR']}
BAD = {'고어트루퍼A'}   # 目視不合：米白帽款照片大半是黑色
RP, CREF, picked = {}, {}, {}
def fetch(u):
    r = subprocess.run(['curl', '-s', '-m', '40', '-f', u], capture_output=True)
    if r.returncode or len(r.stdout) < 3000: return None
    key = hashlib.md5(r.stdout).hexdigest()[:12]; fn = os.path.join(ROOT, 'big', key + '.jpg')
    if not os.path.exists(fn): open(fn, 'wb').write(r.stdout)
    RP[key] = [860, 860]; return key
for d in N:
    cc = str(d['cc'])
    if P.get(d['sku']) or cc in ('', 'None'): continue
    div = d.get('div') or 'APP'
    tries = ([cc] if cc in pool and cc not in APPROX else []) + [c for c in APPROX.get(cc, []) if c in pool]
    p = None
    for tc in tries:
        key = (tc, div)
        if key not in picked:
            cands = sorted(pool[tc].items(), key=lambda x: (DIV(x[0]) != div, -int(x[1][0])))
            picked[key] = None
            for code, (yr, nm) in cands[:6]:
                if nm in BAD: continue
                k = fetch(url(code, yr, tc))
                if k: picked[key] = (k, code, yr, nm); break
        if picked[key]: p = (tc,) + picked[key]; break
    if not p: continue
    tc, k, code, yr, nm = p
    if tc == cc: cap = f'顏色參考：{d["color"]}（BLACK YAK 色碼 {cc}）— 圖是 BLACK YAK {yr} {nm or code}，只看顏色，不是本款'
    else: cap = f'顏色參考（近似色）：{d["color"]} 的色碼 {cc} 在官方圖庫找不到，這張是最接近的色碼 {tc} — 圖是 BLACK YAK {yr} {nm or code}，只看顏色，不是本款'
    CREF[d['id']] = [k, cap]
json.dump({'RP': RP, 'CREF': CREF}, open(f'{W}/cref.json', 'w'), ensure_ascii=False)
print('款色', len(CREF), '/', len(N), '沒找到色碼', sorted({str(d['cc']) for d in N if d['id'] not in CREF and not P.get(d['sku'])}))
