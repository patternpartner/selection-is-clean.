#!/usr/bin/env python3
# #766: a save leaves in pieces, universes take turns to save, and what a load brings back is shared as it was.  python3 lean.py in.html out.html    the same world and the same save
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# --- the save, in pieces: the same text cut into strings of about five million characters, and what has been written is let go (the save's own holders only, never a live object: three levels down everything is written whole)
r("function encodePopulation(fp){","""/* #766: THE SAVE LEAVES IN PIECES. A grown save is 40 million characters; as one string it stood beside the parts it was made of and then beside its own bytes. popText writes the text JSON.stringify would, as strings of some five million characters, and lets go of each part once it is written (o is used up) */
function popText(o){ const P=[]; let L=[], n=0; const w=t=>{ L.push(t); n+=t.length; if(n>=5e6){ P.push(L.join('')); L=[]; n=0; } }, go=(v,d)=>{ if(Array.isArray(v)&&v.length>512){ for(let q=0;q<v.length;q+=512)w((q>0?',':'[')+JSON.stringify(v.slice(q,q+512)).slice(1,-1)); w(']'); } else if(d<3&&v!==null&&typeof v==='object'&&!Array.isArray(v)&&typeof v.toJSON!=='function'){ let c='{'; for(const k of Object.keys(v)){ const x=v[k]; v[k]=null; if(x===undefined||typeof x==='function')continue; w(c+JSON.stringify(k)+':'); c=','; go(x,d+1); } w(c==='{'?'{}':'}'); } else w(JSON.stringify(v)); }; go(o,0); if(n>0)P.push(L.join('')); return P; }
function encodePopulation(fp,cut){""")
r("  return JSON.stringify({v:1,fp,ticks:genome.totalTicks|0,W,H,DIMS,MEM:MEM_SIZE,rows,nk,genes,obj,world,run});","  const all={v:1,fp,ticks:genome.totalTicks|0,W,H,DIMS,MEM:MEM_SIZE,rows,nk,genes,obj,world,run}; if(cut!==true)return JSON.stringify(all); for(const k of ok)delete tabs[k]; return popText(all);")
r("__popHook(encodePopulation(popHash(g)));","__popHook(encodePopulation(popHash(g),typeof __inst!=='undefined'&&__inst&&__inst.popCut===true));")
# --- a load: a circuit's list of blocks is pieces of 64 that copies share, but a circuit that came from a save had its own of each. The table has relatives side by side: a piece that says what the one before it says is that one
r("function askFold(A){ let r=null; for(","function askFold(A){ let r=null, c0=null; for(")
r("p.raw=r; p.length=r.length; askChunk(p); } }\nfunction askSettle","p.raw=r; p.length=r.length; askChunk(p); const c=p.b.c; if(c0!==null)for(let y=0;y<c.length&&y<c0.length;y++){ const a=c[y], b=c0[y]; if(a.length!==b.length)continue; let x=0; while(x<a.length&&a[x]===b[x])x++; if(x===a.length)c[y]=b; } c0=c; } }\nfunction askSettle")
# --- the germline's coupling record is shared by every creature born; a load gave each its own (nothing reads a creature's, and it is replaced whole, never written into)
r("typeof g[k]==='object')))g[k]=JSON.parse(JSON.stringify(o.t[j])); }","typeof g[k]==='object')))g[k]=k==='coupling'?(cpl[j]||(cpl[j]=JSON.parse(JSON.stringify(o.t[j])))):JSON.parse(JSON.stringify(o.t[j])); }")
i=s.index("function decodePopulation(")
j=s.index("{",i)+1; s=s[:j]+" const cpl=[];"+s[j:]
# --- the universes of a page take turns to save
r("else if(SAVE_WALL_MS>0&&!__saveWallRun){ __saveWallRun=1; __saveWallAt=performance.now(); }","else if(SAVE_WALL_MS>0&&!__saveWallRun){ __saveWallRun=1; __saveWallAt=performance.now(); __saveTurn=saveTurn(); }")
r("else if(SAVE_WALL_MS>0&&tick>=SAVE_WALL_TICKS&&performance.now()-__saveWallAt>=SAVE_WALL_MS){ __saveWallAt=performance.now();","else if(SAVE_WALL_MS>0&&tick>=SAVE_WALL_TICKS&&(savePh<0?performance.now()-__saveWallAt>=SAVE_WALL_MS:saveTurn()!==__saveTurn&&performance.now()-__saveWallAt>=SAVE_WALL_MS/4)){ __saveWallAt=performance.now(); __saveTurn=saveTurn();")
r("const SAVE_WALL_TICKS=(()=>{","/* #766: THE UNIVERSES OF A PAGE TAKE TURNS. Their clocks all started at the load, so every two minutes they saved at the same moment, and those were the page's memory peaks. In a page each has its own place in the two minutes, by its number, on the clock on the wall, so they do not drift together again. Under node (no store key) as before */\nconst savePh=(()=>{ try{ if(typeof __inst==='undefined'||!__inst||typeof __inst.pkey!=='string')return -1; const m=__inst.pkey.match(/(\\d+)$/); return ((m?+m[1]:2)*0.618034)%1; }catch(_){ return -1; } })(), saveTurn=()=>Math.floor(Date.now()/SAVE_WALL_MS-savePh); let __saveTurn=0;\nconst SAVE_WALL_TICKS=(()=>{")
open(sys.argv[2],'w').write(s)
