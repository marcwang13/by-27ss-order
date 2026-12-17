"""舊站 story.js（BY_STORY，pick 是查詢條件）→ 1217/story.js（DSTC 版，pick 是 '#款號' 清單），只留 12.17 資料裡還有的款"""
import json, subprocess, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = json.loads(subprocess.run(['node', '-e', f"global.window={{}};require('{ROOT}/story.js');console.log(JSON.stringify(window.BY_STORY))"], capture_output=True, text=True).stdout)
src = open(os.path.join(ROOT, 'tools/v1217/_by_format_data.js')).read()
D = json.JSONDecoder().raw_decode(src[src.index('['):])[0]
def pick(spec):
    out = []
    for p in spec:
        if isinstance(p, str): p = {'theme': p.split('|')[0], 'n': 2}
        q = re.compile(p['q'], re.I) if p.get('q') else None
        seen = []
        for d in D:
            if p.get('sheet') and d['sheet'] != p['sheet']: continue
            if p.get('theme') and d['mon'] != p['theme'] and d['theme'] != p['theme']: continue
            if q and not q.search(' '.join([d['zh'], d['en'], d['cat'], d.get('info', '') or ''])): continue
            if not d.get('doll') or d['style'] in seen or ('#' + d['style']) in out: continue
            seen.append(d['style'])
            if len(seen) >= p.get('n', 2): break
        out += ['#' + s for s in seen]
    return out
for sec in S['season']['sections']:
    for c in sec.get('cards', []) or []:
        if 'pick' in c: c['pick'] = pick(c['pick'])
        c.pop('sx', None)
S['season']['foot'] = '以上整理自原廠 27SS 商品簡報。可下單款式、顏色、尺寸與台灣建議售價，以本頁商品卡片（原廠 12.17 訂單表）為準。'
open(os.path.join(ROOT, '1217/story.js'), 'w').write('/* BLACK YAK 27SS 季節商品資訊（原廠 27SS 商品簡報中文整理，沿用舊站；pick 換成 12.17 資料的款號）。只放商品資訊，不放價格、目標、折扣。 */\nwindow.BY_STORY=' + json.dumps(S, ensure_ascii=False, indent=0) + ';\n')
print('cards', sum(len(s.get('cards', []) or []) for s in S['season']['sections']), 'empty picks', sum(1 for s in S['season']['sections'] for c in s.get('cards', []) or [] if 'pick' in c and not c['pick']))
