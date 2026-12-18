# 2026-12-18 Marc：卡片加「顏色參考」按鈕 — BLACK YAK 其他款的同色碼照片（rp.js BY_CREF），只看顏色。重跑安全。
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, '1217/index.html'); s = open(P).read()
if 'BY_CREF' in s: print('already patched'); sys.exit()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep("const BY = Object.fromEntries(ITEMS.map(i=>[i.id,i]));",
    "const CREF = window.BY_CREF || {}; ITEMS.forEach(i=>{ if(CREF[i.id]) i.cref=CREF[i.id]; });\nconst CREF_NOTE='顏色參考：這張是 BLACK YAK 其他款、同色碼的官網照片，只用來看顏色，款式不是本款';\nconst BY = Object.fromEntries(ITEMS.map(i=>[i.id,i]));")
rep("${ph.length>1?' '+ph.length:''}</button></div>`;",
    "${ph.length>1?' '+ph.length:''}</button></div>${it.cref?`<button class=\"crefb\" data-pic=\"cref\" title=\"${esc(it.cref[1])}\">顏色參考</button>`:''}`;")
rep("function openLB(id,kind,ev){ const it=BY[id]; const ph=it.photos||[];",
    "function openLB(id,kind,ev){ const it=BY[id]; const ph=it.photos||[]; if(kind==='cref'&&!it.cref) kind='photo';")
rep("if(kind==='doll'&&!it.doll) kind='photo';", "if(kind==='doll'&&!it.doll) kind=ph.length?'photo':(it.cref?'cref':'photo');")
rep("  if(!LB||LB.kind!=='photo'){ z.style.width=''; z.style.height=''; return; }\n  const it=BY[LB.id], h=(it.photos||[])[LB.i], d=RP[h];",
    "  if(!LB||(LB.kind!=='photo'&&LB.kind!=='cref')){ z.style.width=''; z.style.height=''; return; }\n  const it=BY[LB.id], h=LB.kind==='cref'?it.cref[0]:(it.photos||[])[LB.i], d=RP[h];")
rep("  const it=BY[LB.id]; const ph=it.photos||[]; const isP=LB.kind==='photo';\n  const h=isP?ph[LB.i]:it.doll;",
    "  const it=BY[LB.id]; const ph=it.photos||[]; const isC=LB.kind==='cref'; const isP=LB.kind==='photo';\n  const h=isC?it.cref[0]:isP?ph[LB.i]:it.doll;")
rep("${(!isP&&PC[it.id])?` data-pc=", "${(!isP&&!isC&&PC[it.id])?` data-pc=")
rep("const cap=(isP&&it.phcap&&it.phcap[LB.i])?`<span class=\"zm-cap\">${esc(it.phcap[LB.i])}</span>`:'';",
    "const cap=isC?`<span class=\"zm-cap\">${esc(it.cref[1])}</span>`:(isP&&it.phcap&&it.phcap[LB.i])?`<span class=\"zm-cap\">${esc(it.phcap[LB.i])}</span>`:'';\n  const noteTxt=isC?CREF_NOTE:(it.rpBorrow||it.rpNote||'');")
rep("const tabs=(it.doll&&ph.length)?`<div class=\"zm-tabs\"><button data-lbk=\"doll\" aria-pressed=\"${!isP}\">款式圖</button><button data-lbk=\"photo\" aria-pressed=\"${isP}\">實體圖</button></div>`:'';",
    "const tb=[it.doll?['doll','款式圖']:null,ph.length?['photo','實體圖']:null,it.cref?['cref','顏色參考']:null].filter(Boolean);\n  const tabs=tb.length>1?`<div class=\"zm-tabs\">${tb.map(([k,t])=>`<button data-lbk=\"${k}\" aria-pressed=\"${LB.kind===k}\">${t}</button>`).join('')}</div>`:'';")
rep("if(existing && !anim){ existing.className='zm '+(isP?'photo':'doll');",
    "if(existing && !anim){ existing.className='zm '+((isP||isC)?'photo':'doll'); { const on=existing.querySelector('.zm-note'); if(on) on.remove(); if(noteTxt) existing.querySelector('.zm-bar').insertAdjacentHTML('beforebegin',`<div class=\"zm-note\">${esc(noteTxt)}</div>`); }")
rep("<div class=\"zm ${isP?'photo':'doll'}\" role=\"dialog\"", "<div class=\"zm ${(isP||isC)?'photo':'doll'}\" role=\"dialog\"")
rep("${(it.rpBorrow||it.rpNote)?`<div class=\"zm-note\">${esc(it.rpBorrow||it.rpNote)}</div>`:''}<div class=\"zm-bar\">",
    "${noteTxt?`<div class=\"zm-note\">${esc(noteTxt)}</div>`:''}<div class=\"zm-bar\">")
rep(".sw button:hover{background:#111111;color:#fff}", ".sw button:hover{background:#111111;color:#fff}\n.crefb{position:absolute;top:4px;right:4px;z-index:2;border:1.5px solid #111111;font-size:10px;line-height:1.4;padding:1px 6px;border-radius:10px;background:#fff;color:#111111;font-weight:600;cursor:zoom-in;white-space:nowrap}.crefb:hover{background:#111111;color:#fff}")
open(P, 'w').write(s); print('patched')
