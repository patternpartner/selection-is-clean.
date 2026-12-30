#!/usr/bin/env python3
# #755: THE RIVER OF KINDS.  python3 river.py engine.html out.html
# Along the foot of a universe, the whole history of its kinds: time runs left to right, a band is a kind as wide as its share of the living, a new kind opens beside the one it came from and in a colour near it, one that dies out pinches shut. Drawing, and names that
# last through a reload; the world's own draws and choices are untouched.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
r("function askKinds(c){ if(kdN>0)kdOld.set(aKd); else kdOld.fill(-1);",r'''/* #755: kdRv is the river: s the columns (kind, how many, kind, how many ...), e how many looks one stands for, c looks since the last. At 200 columns every second one goes and e doubles, so it always holds the whole life. kdHu: a kind's colour; kdOd: the order of the bands; kdPa: of a kind not drawn yet, the nearest one drawn that it came from */
let kdRv={e:1,c:0,s:[]}, kdRe=false, kdRn=0; const kdHu=new Map(), kdOd=[], kdPa=new Map();
function kdNote(){ const T=kdS.reduce((a,b)=>a+b,0); if(T<50)return; const here=new Set(kdId); for(const d of [...kdPa.keys()])if(!here.has(d))kdPa.delete(d); if(++kdRv.c<kdRv.e)return; kdRv.c=0; const L=[]; for(let k=0;k<kdN;k++) if(kdS[k]>=0.01*T){ const d=kdId[k]; L.push(d,kdS[k]);
    if(!kdHu.has(d)){ const p=kdPa.get(d)||0, at=p?kdOd.indexOf(p):-1; if(at>=0){ kdHu.set(d,Math.round((kdHu.get(p)+(d%2?1:-1)*(42+46*((d*0.618034)%1))+360)%360)); kdOd.splice(at+(d%2),0,d); } else { kdHu.set(d,Math.round(((askS>>>0)%360+kdHu.size*137.508)%360)); kdOd.push(d); } } }
  kdRv.s.push(L); if(kdRv.s.length>=200){ kdRv.s=kdRv.s.filter((x,q)=>(q&1)===1); kdRv.e*=2; const on=new Set(kdId); for(const x of kdRv.s)for(let q=0;q<x.length;q+=2)on.add(x[q]); for(let q=kdOd.length-1;q>=0;q--) if(!on.has(kdOd[q])){ kdHu.delete(kdOd[q]); kdOd.splice(q,1); } } kdRn++; }
function kdSave(){ return {nx:kdNext,b:tEv.kBorn|0,x:tEv.kDead|0,est:[...kdEst],e:kdRv.e,c:kdRv.c,s:kdRv.s,od:kdOd.slice(),hu:kdOd.map(d=>kdHu.get(d)),pa:[...kdPa]}; }
function kdLoad(h){ try{ if(!h||!Array.isArray(h.s)||!Array.isArray(h.od)||!Array.isArray(h.hu)||h.od.length!==h.hu.length)return; const n=v=>typeof v==='number'&&isFinite(v)?v|0:0; kdNext=n(h.nx); tEv.kBorn=n(h.b); tEv.kDead=n(h.x); kdEst.clear(); for(const d of h.est||[])kdEst.add(n(d)); kdRv={e:Math.max(1,n(h.e)),c:n(h.c),s:h.s.slice(-200).map(x=>x.map(n))}; kdOd.length=0; kdHu.clear(); h.od.forEach((d,q)=>{ kdOd.push(n(d)); kdHu.set(n(d),n(h.hu[q])); }); kdPa.clear(); for(const x of h.pa||[])kdPa.set(n(x[0]),n(x[1])); kdRe=true; kdRn++; }catch(_){} }
function askKinds(c){ if(kdN>0)kdOld.set(aKd); else kdOld.fill(-1); if(kdN===0&&kdRe){ const M=new Map(); kdId=[]; for(let i=0;i<N;i++) if(palive[i]&&aKd[i]>0){ let k=M.get(aKd[i]); if(k===undefined){ M.set(aKd[i],k=kdId.length); kdId.push(aKd[i]); } kdOld[i]=k; } } kdRe=false;''')
r("else { id[k]=++kdNext; from[k]=d; } }","else { id[k]=++kdNext; from[k]=d; if(d>0)kdPa.set(id[k],kdHu.has(d)?d:kdPa.get(d)||0); } }")
r("kdAt=-1; tEv.kinds=kdN;","kdAt=-1; if(c)kdNote(); tEv.kinds=kdN;")
r("if(ASK_RG>1)rows[rows.length-1].push(aRg[i]); }","if(ASK_RG>1)rows[rows.length-1].push(aRg[i]); else if(ASK_KIN)rows[rows.length-1].push(kdN>0?kdId[aKd[i]]|0:kdRe?aKd[i]:0); }")
r("aRg[i]=ASK_RG>1?(R[20]|0)&3:0; }","aRg[i]=ASK_RG>1?(R[20]|0)&3:0; aKd[i]=ASK_RG===1&&ASK_KIN?R[20]|0:0; }")
r("if(ASK_RG>1)o.cut=askCut; return o; }","if(ASK_RG>1)o.cut=askCut; if(ASK_KIN&&(kdN>0||kdRe))o.kh=kdSave(); return o; }")
r("function askLoad(A){ askLoad0(A); askSettle(A); }","function askLoad(A){ askLoad0(A); askSettle(A); if(ASK_KIN&&A)kdLoad(A.kh); }")
r("let askPic=null, askPicAt=-1; function askSlots(){",r'''let kdPic=null, kdPicN=-1; function askRiver(){ const S=kdRv.s, m=S.length; if(m<3)return; const w=Math.round(W*0.96), h=Math.max(10,Math.round(Math.min(H*0.055,W*0.13))); if(kdPic===null||kdPic.width!==w||kdPic.height!==h){ kdPic=__artCanvas(w,h); kdPicN=-1; } if(kdPicN!==kdRn){ kdPicN=kdRn; const g=kdPic.getContext('2d'); if(!g)return; g.clearRect(0,0,w,h);
    const at=new Map(kdOd.map((d,q)=>[d,q])), n=kdOd.length, Y=new Float64Array(m*(n+1)); S.forEach((x,c)=>{ const v=new Float64Array(n); let T=0; for(let q=0;q<x.length;q+=2){ const o=at.get(x[q]); if(o!==undefined){ v[o]=x[q+1]; T+=x[q+1]; } } let y=0; for(let o=0;o<n;o++){ Y[c*(n+1)+o]=y; y+=v[o]/Math.max(1,T)*h; } Y[c*(n+1)+n]=y; });
    const X=c=>c/(m-1)*w, dx=w/(m-1)/2; for(let o=0;o<n;o++){ const top=c=>Y[c*(n+1)+o], bot=c=>Y[c*(n+1)+o+1]; for(let c=0;c<m;){ while(c<m&&bot(c)-top(c)<=0)c++; if(c>=m)break; let e=c; while(e<m&&bot(e)-top(e)>0)e++; const a=Math.max(0,c-1), b=Math.min(m-1,e); g.beginPath(); g.moveTo(X(a),top(a)); for(let q=a+1;q<=b;q++)g.bezierCurveTo(X(q)-dx,top(q-1),X(q)-dx,top(q),X(q),top(q)); g.lineTo(X(b),bot(b)); for(let q=b-1;q>=a;q--)g.bezierCurveTo(X(q)+dx,bot(q+1),X(q)+dx,bot(q),X(q),bot(q)); g.closePath(); const d=kdOd[o], u=kdHu.get(d); g.fillStyle='hsl('+u+','+(50+(d*7)%25)+'%,'+(40+(d*11)%30)+'%)'; g.fill(); g.strokeStyle='rgba(8,10,16,0.55)'; g.lineWidth=Math.max(0.6,h*0.012); g.stroke(); c=e; } } }
  X.globalCompositeOperation='source-over'; X.globalAlpha=0.82; X.drawImage(kdPic,W*0.02,H-h-Math.max(3,H*0.006)); X.globalAlpha=1; }
let askPic=null, askPicAt=-1; function askSlots(){''')
r("for(let g=0;g<8;g++) if(askPic[g].id>0)askDrawG(g); return; }","for(let g=0;g<8;g++) if(askPic[g].id>0)askDrawG(g); askRiver(); return; }")
open(sys.argv[2],'w').write(s)
