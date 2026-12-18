# 2026-12-18 Marc：訂單彙整沒有訂單金額 → 總覽加總金額、每張單加金額、款色彙總加金額；每張單的數量改用款數。重跑安全。
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, '1217/index.html'); s = open(P).read()
if 'function oAmt(' in s: print('already patched'); sys.exit()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep("const NS=a=>new Set(a.map(i=>i.style)).size; // 款數：同款不同色算 1 款", "const NS=a=>new Set(a.map(i=>i.style)).size; // 款數：同款不同色算 1 款\nfunction oAmt(o){ const L=o.lines||[]; return L.length?L.reduce((t,l)=>t+(l.qty||0)*(l.price||0),0):(o.amount||0); } // 訂單金額＝各款色件數×台灣建議售價\nfunction oSty(o){ return new Set((o.lines||[]).map(l=>l.style)).size; }")
rep("T.qty+=o.qty||0; T.amt+=o.amount||0;", "T.qty+=o.qty||0; T.amt+=oAmt(o);")
rep('<div class="kpi"><small>總件數</small><b>${fmt(T.qty)}</b></div></div>', '<div class="kpi"><small>總件數</small><b>${fmt(T.qty)}</b></div><div class="kpi"><small>總金額（建議售價）</small><b>NT$ ${fmt(T.amt)}</b></div></div>')
rep("${o.styles} 款色 ・ <b>${fmt(o.qty)}</b> 件", "${oSty(o)} 款 ・ <b>${fmt(o.qty)}</b> 件 ・ <b>NT$ ${fmt(oAmt(o))}</b>", 2)
rep('<th class="r">店數</th><th class="r">件數</th></tr></thead><tbody>${aggRows.map', '<th class="r">店數</th><th class="r">件數</th><th class="r">金額（NT$）</th></tr></thead><tbody>${aggRows.map')
rep('<td class="r num">${a.stores.size}</td><td class="r num">${a.qty}</td></tr>`).join(\'\')}</tbody></table></div>', '<td class="r num">${a.stores.size}</td><td class="r num">${a.qty}</td><td class="r num">${fmt(a.qty*(a.l.price||0))}</td></tr>`).join(\'\')}</tbody><tfoot><tr><td colspan="5">合計</td><td class="r num">${fmt(T.qty)}</td><td class="r num">${fmt(T.amt)}</td></tr></tfoot></table></div>')
open(P, 'w').write(s); print('patched')
