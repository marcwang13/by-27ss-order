import sys; sys.path.insert(0,'cfg'); from by_common import story, mk_intro
REPO='/home/claude/t1217'; KEY='by-27ss-1217'
TITLE='BLACK YAK 27SS 系列樹狀圖'; WM='BLACK YAK'; H1='27SS 系列樹狀圖'
LINK='https://marcwang13.github.io/by-27ss-order/1217/'; PDF='BLACKYAK_27SS_系列樹狀圖.pdf'
ROOT='BLACK YAK 27SS'; ROOTSUB='2027 春夏'; COLS=3
FOOT='資料來源：BLACK YAK 27SS 訂貨系統（原廠 27SS 訂單本、27SS Visual Strategy 中文版），原廠 12.17 版。建議售價＝台灣建議售價（NTD）。角色標籤依台灣氣候與通路建議、款色數判斷，為艾盟仕內部整理，供選貨參考。'
ST=story('/home/claude/by-27ss-order/1217'); intro=mk_intro(ST)
def series(x):
    if x['sheet'] in ('上身','下身'): return x['theme']
    if x['sheet']=='配件': return {'太陽眼鏡':'太陽眼鏡／燈具','燈具':'太陽眼鏡／燈具'}.get(x['cat'],x['cat'])
    return x['theme']
APP=lambda x:x['sheet'] in ('上身','下身')
BOOKS=[
 dict(k='app',t='服裝',sub='上身＋下身',season='27SS',col='#2d4a3e',lines=[
   dict(name='都會日常',series=['日常機能','涼感透氣'],t='日常與郊山兩用的機能服，春季洋蔥式穿搭、夏季涼感速乾。'),
   dict(name='山岳戶外',series=['登山健行','GORE-TEX／防水','DNS 頂規線'],t='登山健行、防水外層到高山驗證的 DNS 頂規線。'),
   dict(name='專業運動',series=['越野跑','攀岩'],t='越野跑一整組裝備，加上攀岩出身、日常也能穿的系列。'),
 ]),
 dict(k='acc',t='配件',sub='Accessories',season='27SS',col='#8a6d1f',lines=[
   dict(name='配件',match=lambda x:x['sheet']=='配件',t='帽款、背包、襪子、手套與登山用品，依品類分。'),
 ]),
 dict(k='ftw',t='鞋款',sub='Footwear',season='27SS',col='#5a3e2b',lines=[
   dict(name='鞋款',match=lambda x:x['sheet']=='鞋款',t='健行鞋、越野跑鞋、高階登山鞋與夏季涼拖鞋。'),
 ]),
]
MAP=dict(t='服裝系列定位圖',d='橫軸是使用情境（日常 → 高山），縱軸是產品層級（依機能、材質與系列角色判斷）。圓點大小＝款色數，顏色＝角色。',
 xl=[['日常',0.8],['郊山',3],['登山',5.5],['越野／攀岩',7.4],['高山',9.5]],yl=['基本','日常','主力','進階','頂規'])
P={
'日常機能':dict(role='主力',map=1,ctx=1.5,tier=1.6,pos='款數最多的基本盤：吸濕排汗T、POLO、輕外套與長短褲，日常與郊山都賣。'),
'涼感透氣':dict(role='主力',tag2='台灣夏季加深',map=1,ctx=2.6,tier=1.2,pos='台灣 4–10 月濕熱，涼感款銷售期長，建議加深。'),
'登山健行':dict(role='主力',map=1,ctx=5.4,tier=2.3,pos='春季登山主力，長褲與防護外套是台灣山友基本配備。'),
'GORE-TEX／防水':dict(role='專業機能',map=1,ctx=7,tier=3.2,pos='春季多雨的防水外層，登山專門店重點。'),
'DNS 頂規線':dict(role='高單形象',map=1,ctx=9.4,tier=4,pos='高山驗證的頂規線，形象陳列與進階山友。'),
'越野跑':dict(role='專業機能',map=1,ctx=7.8,tier=2.7,pos='越野跑外套、背心與短褲，搭配越野鞋與背心包成套賣。'),
'攀岩':dict(role='補充款',map=1,ctx=6.6,tier=2,pos='攀岩出身、日常也能穿，給喜歡戶外風格的客人。'),
'帽子':dict(role='主力',pos='防曬需求高，帽款是最好帶的加購品，款數最多的配件。',intro='季節配色的棒球帽、漁夫帽與 GORE-TEX 帽款，跟著服裝系列搭配。'),
'背包':dict(role='主力',pos='日常與郊山兩用的中小容量包在台灣最好賣。',intro=ST.get('配件|登山健行',{}).get('gist','')),
'配件包':dict(role='加購小物',pos='腰包、小包與收納包，結帳區加購。',intro='腰包、斜背小包、收納包與越野跑背心包配件。'),
'襪子':dict(role='加購小物',pos='登山、越野跑襪，跟鞋款一起帶。',intro='登山健行襪與越野跑襪，分厚度與長度。'),
'手套':dict(role='補充款',pos='春季登山與防曬手套。',intro='輕量登山手套與防曬手套。'),
'登山杖':dict(role='專業機能',pos='登山杖，登山專門店基本品。',intro='摺疊與伸縮登山杖。'),
'其他配件':dict(role='加購小物',pos='袖套、頭巾、水壺等小配件，好帶的加購品。',intro='袖套、頭巾、頸圍與登山小配件。'),
'太陽眼鏡／燈具':dict(role='試單觀察',pos='太陽眼鏡與頭燈，建議少量試單。',intro='運動太陽眼鏡與登山頭燈。'),
'健行鞋':dict(role='主力',pos='快速健行鞋，台灣郊山與步道最實用，鞋款主力。'),
'越野跑鞋':dict(role='專業機能',pos='Vibram 大底越野跑鞋，依性能分級。'),
'登山鞋':dict(role='高單形象',pos='YAK LOAD 高階登山鞋，形象款。'),
'涼拖鞋':dict(role='試單觀察',pos='夏季涼鞋與運動後恢復拖鞋，12.17 原廠新增，建議少量試單。'),
}
SHORT={'GORE-TEX／防水':'GORE-TEX／防水','DNS 頂規線':'DNS 頂規線'}
