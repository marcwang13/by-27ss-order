"""2026-12-18 Marc：系統要實體圖 → 從 BLACK YAK 韓國官方圖庫（picweb.blackyak.com，BYN 官方商城用的圖）找照片。
1. 本款：27SS 款號＋色碼在官方圖庫已經有照片（probe.json）→ 直接用，屬於本款實拍。
2. 相似款：同類別同編號的前一季款（26 年 V、25 年 U，probe2/pick.json），逐張跟款式圖目視比對後留下的；
   對不上的改用品名找的前代款（manual.json）。顏色盡量同色碼，沒有同色就用最接近的那張。
輸出 tools/v1217/web/web_rp.json（RP、RPI、RPN），由 to_dstc.py 併進 1217/rp.js；圖檔存 big/<md5前12碼>.jpg。
"""
import json, os, subprocess, hashlib, collections
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, 'web'); ROOT = os.path.dirname(os.path.dirname(H))
s = open(os.path.join(ROOT, '1217/data.js')).read(); N = json.JSONDecoder().raw_decode(s[s.index('['):])[0]
P = json.load(open(f'{W}/probe.json')); P2 = json.load(open(f'{W}/probe2.json')); PK = json.load(open(f'{W}/pick.json'))
MAN = json.load(open(f'{W}/manual.json')); CAT = json.load(open(f'{W}/cat.json'))
KRN = {}; KRC = collections.defaultdict(set)
for v in CAT.values(): KRN.setdefault(v['code'], v['name']); KRC[v['code']].add(str(v['cc']))
# 目視比對結果：pick.json 第幾組（1 起算）→ 'x' 不用、2 用第二個候選
OVR = {8: 2, 55: 2, 98: 2}
REJ = {81,106,108,109,110,113,114,115,116,123,124,126,127,128,129,130,134,139,140,141,143,144,155,157,161,163,165,166,167,175,176,177,178} | set(range(186, 205))
MAN_DROP = {'2BYHTMW905', '2BYXXMW908'}   # 品名找的也對不上：SAHARA 遮陽帽（找到冬季護耳帽）、BERMUDA 圍巾（找到頭帶）
YR = {'W': '2027', 'V': '2026', 'U': '2025'}
def url(code, cc, side='FRONT'):
    yr = YR[code[-4]] if code[0] in '12' or code.startswith('ABY') else '2027'
    return f"https://picweb.blackyak.com/workbook/{yr}_BY/{code}_{cc}/{code}_{cc}_WMain_view_860_{side}.jpg"
st = collections.OrderedDict()
for d in N: st.setdefault(d['style'], []).append(d)
choice = {}   # style -> (code, kind)
keys = list(PK)
for i, k in enumerate(keys, 1):
    if i in REJ: continue
    c = PK[k][OVR.get(i, 1) - 1] if len(PK[k]) >= OVR.get(i, 1) else PK[k][0]
    choice[k] = (c[0], 'sim')
for k, L in MAN.items():
    if k not in MAN_DROP: choice[k] = (L[0][0], 'sim')
avail = collections.defaultdict(set)   # code -> 有圖的色碼
for k, L in P2.items():
    for code, yr, cc in L: avail[code].add(cc)
for k, L in MAN.items():
    for code, cc in L: avail[code].add(cc)
    avail[L[0][0]] |= KRC.get(L[0][0], set())
RP, RPI, RPN = {}, {}, {}
os.makedirs(os.path.join(ROOT, 'big'), exist_ok=True)
def fetch(u):
    r = subprocess.run(['curl', '-s', '-m', '40', '-f', u], capture_output=True)
    if r.returncode or len(r.stdout) < 3000: return None
    key = hashlib.md5(r.stdout).hexdigest()[:12]; fn = os.path.join(ROOT, 'big', key + '.jpg')
    if not os.path.exists(fn): open(fn, 'wb').write(r.stdout)
    RP[key] = [860, 860]; return key
stats = collections.Counter()
for k, L in st.items():
    for d in L:
        cc = str(d['cc'])
        if P.get(d['sku']):   # 本款
            fr = fetch(url(k, cc)); bk = fetch(url(k, cc, 'BACK'))
            if fr:
                RPI[d['id']] = [[fr, f'實體圖（韓國官網 27SS 本款 {cc}）']] + ([[bk, f'實體圖背面（韓國官網 27SS 本款 {cc}）']] if bk else [])
                stats['own'] += 1
            continue
        if k not in choice: continue
        code = choice[k][0]
        cands = sorted(avail[code], key=lambda c: (c != cc, c != 'BK'))
        got = None
        for c in cands:
            fr = fetch(url(code, c))
            if fr: got = (c, fr); break
        if not got: continue
        c, fr = got
        nm = KRN.get(code, ''); yr = YR[code[-4]]
        same = c == cc
        RPI[d['id']] = [[fr, f'相似款實拍：韓國 {yr} {code}{("「"+nm+"」") if nm else ""} {c}{"（同色）" if same else "（顏色不同）"}']]
        RPN[d['id']] = f'這是韓國 {yr} 年相似款 {code}{("「"+nm+"」") if nm else ""} 的官網照片，不是 27SS 本款；款式細節{"" if same else "與顏色"}可能不同，僅供參考'
        stats['sim_same' if same else 'sim_diff'] += 1
json.dump({'RP': RP, 'RPI': RPI, 'RPN': RPN}, open(f'{W}/web_rp.json', 'w'), ensure_ascii=False)
print(dict(stats), '款數', len({d['style'] for d in N if d['id'] in RPI}), '/', len(st))
