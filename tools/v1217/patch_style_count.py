# 2026-12-18 Marc：數量一律用「款式」算（同款不同色算 1 款），篩選、商品卡、統計列都改；「舊系統」改稱「舊訂單」。
# 只改網頁顯示；送到後台的 styles（試算表「款色數」欄）不動。重跑安全。
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, '1217/index.html'); s = open(P).read()
if 'const NS=' in s: print('already patched'); sys.exit()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)
rep("// ---------- tabs & filters ----------", "// ---------- tabs & filters ----------\nconst NS=a=>new Set(a.map(i=>i.style)).size; // 款數：同款不同色算 1 款")
rep("seg('','全部',ITEMS.length,S.gens.size===0)+GEN_ORDER.map(g=>seg(g,g,ITEMS.filter(i=>i.gen===g).length,", "seg('','全部',NS(ITEMS),S.gens.size===0)+GEN_ORDER.map(g=>seg(g,g,NS(ITEMS.filter(i=>i.gen===g)),")
rep("ct('','全部',gI.length,S.cgs.size===0)+CG_ORDER.map(g=>ct(g,g,gI.filter(i=>cgOf(i)===g).length,", "ct('','全部',NS(gI),S.cgs.size===0)+CG_ORDER.map(g=>ct(g,g,NS(gI.filter(i=>cgOf(i)===g)),")
rep("const n=gI.filter(i=>i.sheet===s&&inCg(i)).length;", "const n=NS(gI.filter(i=>i.sheet===s&&inCg(i)));")
rep("const cnt={}; base.forEach(i=>{ cnt[i[k]]=(cnt[i[k]]||0)+1; });", "const cs={}; base.forEach(i=>{ (cs[i[k]]=cs[i[k]]||new Set()).add(i.style); }); const cnt={}; for(const v in cs) cnt[v]=cs[v].size;")
rep("b('','全部',base.length)", "b('','全部',NS(base))")
rep("<span>${g.items.length} 款色${", "<span>${NS(g.items)} 款${")
rep("if(!th.has(it.theme)) th.set(it.theme,{n:0,tech:it.tech||''}); }\n  its.forEach(it=>{ const o=th.get(it.theme); if(o) o.n++; });",
    "if(!th.has(it.theme)) th.set(it.theme,{n:0,ss:new Set(),tech:it.tech||''}); }\n  its.forEach(it=>{ const o=th.get(it.theme); if(o&&!o.ss.has(it.style)){ o.ss.add(it.style); o.n++; } });")
rep("<span>${e.n} 款色</span>", "<span>${e.n} 款</span>")
# 下單統計：顯示款數（nst），送後台的 sty 照舊
rep("function totals(){ let sty=0,qty=0,amt=0; const bySheet={}; for(const id in S.qty){ const q=itemQty(id); if(!q) continue; const it=BY[id]; if(!it) continue; sty++;",
    "function totals(){ let sty=0,qty=0,amt=0; const bySheet={}, st=new Set(); for(const id in S.qty){ const q=itemQty(id); if(!q) continue; const it=BY[id]; if(!it) continue; sty++; st.add(it.style);")
rep("return {sty,qty,amt,bySheet}; }", "return {sty,nst:st.size,qty,amt,bySheet}; }")
rep("let sty=0,qty=0,amt=0; for(const id in m){ let q=0; for(const z in m[id]) q+=m[id][z]||0; if(q){ sty++;", "let sty=0,qty=0,amt=0; const st=new Set(); for(const id in m){ let q=0; for(const z in m[id]) q+=m[id][z]||0; if(q){ sty++; BY[id]&&st.add(BY[id].style);")
rep("return {sty,qty,amt}; }", "return {sty:st.size,qty,amt}; }")
rep('<th class="r">款色</th><th class="r">件數</th></tr></thead><tbody>${rows}</tbody><tfoot><tr><td>合計</td><td class="r num">${T.sty}</td>', '<th class="r">款</th><th class="r">件數</th></tr></thead><tbody>${rows}</tbody><tfoot><tr><td>合計</td><td class="r num">${T.nst}</td>')
rep('<div class="stat"><small>款色</small><b class="num" id="t-sty">0</b></div>', '<div class="stat"><small>款</small><b class="num" id="t-sty">0</b></div>')
rep("$('#t-sty').textContent=t.sty;", "$('#t-sty').textContent=t.nst;")
rep('<div class="kpi"><small>款色</small><b>${t.sty}</b></div>', '<div class="kpi"><small>款</small><b>${t.nst}</b></div>', 2)
rep("${t.sty} 款色、${fmt(t.qty)} 件", "${t.nst} 款、${fmt(t.qty)} 件", 3)
rep("agg.forEach(l=>{ ks.add(l.k); tq+=l.qty; ta+=l.qty*l.price; }); sty=ks.size;", "agg.forEach(l=>{ ks.add(l.style); tq+=l.qty; ta+=l.qty*l.price; }); sty=ks.size;")
rep("`合計 ${sty} 款色、${tq} 件`", "`合計 ${sty} 款、${tq} 件`")
# 資料說明
rep("const nNoP=ITEMS.filter(i=>!i.price).length, nNoImg=ITEMS.filter(i=>!i.doll).length, nCN=ITEMS.filter(i=>/^9BY/.test(i.style)).length, nRPS=ITEMS.filter(i=>i.rpBorrow).length;",
    "const nNoP=NS(ITEMS.filter(i=>!i.price)), nNoImg=NS(ITEMS.filter(i=>!i.doll)), nCN=NS(ITEMS.filter(i=>/^9BY/.test(i.style)&&!i.price)), nRPS=NS(ITEMS.filter(i=>i.rpBorrow));")
rep("共 '+ITEMS.length+' 款色；舊版 27SS 系統有、這份訂單表沒有的款色已拿掉", "共 '+NS(ITEMS)+' 款（'+ITEMS.length+' 個顏色）；舊訂單有、這份訂單表沒有的款色已拿掉")
rep("台灣建議售價沿用 27SS 舊系統；原廠新增款比照同品名舊款'+(nNoP?`，還有 ${nNoP} 款色定價待定（含中國專屬款 ${nCN} 款色，", "台灣建議售價沿用舊訂單；原廠新增款比照同品名舊款'+(nNoP?`，還有 ${nNoP} 款定價待定（含中國專屬款 ${nCN} 款，")
rep("'款式圖：原廠訂單表附圖或舊系統款式圖'+(nNoImg?`，${nNoImg} 款色原表沒附圖`:'')", "'款式圖：原廠訂單表附圖或舊訂單款式圖'+(nNoImg?`，${nNoImg} 款原表沒附圖`:'')")
rep("`韓國舊款實拍：${nRPS} 款色附相似款實拍", "`韓國舊款實拍：${nRPS} 款附相似款實拍")
open(P, 'w').write(s)
print('patched; 舊系統 剩', s.count('舊系統'), '；款色 剩', s.count('款色'))
