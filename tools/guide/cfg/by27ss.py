# BLACK YAK 27SS 下單指南（12/17 新版收單站 1217/）
# ★ 品牌主推＝原廠標 HERO；☆ 品牌必訂＝原廠標 MUST ORDER（data.js tag）。BLACK YAK 剛代理，沒有台灣銷售資料，第三段放品牌重點。
import json, os, collections
ROOT_REL = '../../..'
TREE = '1217/tree'
OUT = '1217/guide/index.html'
TITLE = 'BLACK YAK 27SS 下單指南'
WM = 'BLACK YAK'
H1 = '27SS 下單指南'
SUB = '27SS 經銷訂貨'
DEADLINE = ''
ACC = '#b4232a'
G1, G2 = '★ 品牌主推', '☆ 品牌必訂'
L1 = '品牌指定的本季主推款（HERO）'
L2 = '品牌列為每間店都要有的必訂款（MUST ORDER）'
_d = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../1217/data.js'), encoding='utf-8').read()
_it = json.JSONDecoder().raw_decode(_d[_d.index('window.SDR_ITEMS=') + 17:])[0]
_tag = collections.defaultdict(set); _tech = collections.defaultdict(set); _cat = {}
for x in _it:
    _tag[x['style']].add(x.get('tag') or '')
    for k in ('GORE-TEX', 'CORDURA', 'POLARTEC', 'PRIMALOFT', 'Vibram', 'VIBRAM', 'WINDSTOPPER'):
        if k.upper() in (' '.join(str(x.get(k) or '') for k in ('icon','fab','tech','en','zh'))).upper(): _tech[x['style']].add(k.upper().replace('VIBRAM', 'Vibram'))
    _cat[x['style']] = x.get('cat') or ''
def _why(no, g):
    t = '、'.join(sorted(_tech[no]))
    base = '品牌本季主推款' if g == 1 else '品牌列為必訂，每間店都要有'
    return base + (f'，{t}。' if t else '。')
GR = {}
for no, tg in _tag.items():
    if 'HERO' in tg: GR[no] = [1, _why(no, 1)]
    elif 'MUST ORDER' in tg: GR[no] = [2, _why(no, 2)]
WHY = dict(short='戶外與運動消費還在長', h2='為什麼值得下：運動的人變多，機能外套全球還在長',
  stats=[dict(n='83.3', unit='%', l='2025 年台灣有運動習慣的人口比例，規律運動 35.6% 創十年新高', src='運動部〈114 年運動現況調查〉（Yahoo 新聞 2025/12/22）', url='https://tw.news.yahoo.com/114%E5%B9%B4%E9%81%8B%E5%8B%95%E7%8F%BE%E6%B3%81%E8%AA%BF%E6%9F%A5%E5%85%AC%E5%B8%83-%E8%A6%8F%E5%BE%8B%E9%81%8B%E5%8B%95%E4%BA%BA%E5%8F%A3%E9%81%9435-6-081044600.html'),
         dict(n='1,190', unit='億元', l='2025 年台灣運動經濟規模，運動用品與服飾佔 57.4%', src='未來流通研究所〈台灣運動經濟關鍵數據〉（2026/6/22）', url='https://www.mirai.com.tw/key-statistics-and-trends-in-taiwans-sports-economy-diagram/'),
         dict(n='182', unit='億美元', l='2025 年全球機能外套（衝鋒衣）市場，2021 年起每年成長約 5%', src='前瞻產業研究院（網易 2026）', url='https://www.163.com/dy/article/KQT591GM051480KF.html')],
  concl='台灣人越來越常運動，郊山、步道、越野跑都是日常。BLACK YAK 這季主打輕量＋耐用，從春天的防護外套接到夏天的涼感與親水。')
OURS = dict(nav='品牌這季的重點', kicker='BRAND FOCUS', short='主推、必訂怎麼分', h2='品牌這季的重點', lead='整理自品牌 27SS 商品簡報與訂單資料。',
  pts=[('輕量＋耐用', '27SS 的主軸。春天講洋蔥式穿搭與防護，夏天講輕量、涼感、親水。', '春季先上防護外套，夏季接涼感 T。'),
       ('HERO', '品牌主推款集中在 DNS 頂規線、越野跑鞋、背包和帽子。', '形象牆用 DNS＋越野跑鞋，背包、帽子成套陳列。'),
       ('MUST ORDER', '品牌必訂款集中在登山健行服裝、越野跑服裝和健行鞋。', '登山長褲、防護外套、健行鞋每間店都要有。'),
       ('4–10 月', '台灣濕熱期長，涼感、速乾款能賣大半年。', '涼感透氣系列加深，帽子、袖套一起帶。')])
HOW = {
 '日常機能': '款數最多的基本盤，先下主推的 2 款，再補吸濕排汗 T、POLO。',
 '涼感透氣': '台灣濕熱期長，涼感 T 加深。',
 '登山健行': '春季登山主力，必訂款最多；長褲、防護外套先下。',
 'GORE-TEX／防水': '春季多雨的防水外層，登山專門店重點。',
 'DNS 頂規線': '品牌主推的頂規線，專賣店做形象牆。',
 '越野跑': '外套、背心、短褲搭越野鞋成套賣。',
 '攀岩': '攀岩出身、日常也能穿，依客群加。',
 '帽子': '防曬需求高，主推、必訂款先下，最好帶的加購品。',
 '背包': '主推款最多的配件，中小容量包先下。',
 '其他配件': '袖套、頭巾、水壺，好帶的加購品。',
 '襪子': '登山、越野跑襪，跟鞋一起帶。',
 '配件包': '腰包、小包，放結帳區加購。',
 '手套': '春季登山與防曬手套，依客群加。',
 '登山杖': '登山專門店基本品。',
 '太陽眼鏡／燈具': '少量試單。',
 '越野跑鞋': '全部是品牌主推，Vibram 大底；依店型挑性能等級。',
 '涼拖鞋': '夏季涼鞋與恢復拖鞋，少量試單。',
 '健行鞋': '全部是品牌必訂，台灣郊山最實用，鞋款主力。',
 '登山鞋': 'YAK LOAD 高階登山鞋，品牌主推的形象款。',
}
STORES = [
 ('品牌專賣店', 'BLACK YAK 單品牌店', ['★ 品牌主推、☆ 品牌必訂全下。', 'DNS 頂規線、越野跑鞋做形象牆。', '每個系列都上，背包、帽子成套陳列。', '涼感透氣系列加深，接夏季。']),
 ('戶外多品牌店、登山專門店', '跟其他戶外品牌放同一區', ['登山健行長褲、防護外套、健行鞋先下。', 'GORE-TEX 防水外層、登山杖補齊。', '越野跑客多的店：越野跑服裝＋越野跑鞋成套。', '配件挑主推背包與帽子。']),
 ('百貨櫃、社區店', '款少、要好賣、好解釋', ['日常機能 T、POLO、輕外套先下。', '涼感 T 下足，夏季好賣。', '帽子、袖套好加購。', '鞋款挑 1–2 款健行鞋。']),
]
CHECK = ['★ 品牌主推、☆ 品牌必訂有沒有排進去？必訂款每間店都要有。', '春季防護外套＋夏季涼感 T 都有排。', '帽子、背包、襪子這些加購品有帶。', '鞋款：健行鞋必訂、越野跑鞋依店型挑。']
