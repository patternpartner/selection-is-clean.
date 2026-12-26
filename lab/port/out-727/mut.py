# #727: THE COPIER. (1) the same edits made on typed arrays, for everybody: identical. (2) only where circuits are learnt (ASK_PACE>1): the distance to the next copying error is drawn, not one number an instruction; same rate, other draws. python3 mut.py in out
import sys
s=open(sys.argv[1]).read()
i=s.index("function askMut(p){"); j=s.index("let __askB=0, askNb=0; function askBirth",i)
s=s[:i]+"""const askPut=(a,y,x)=>{ const b=new Uint16Array(a.length+x.length); b.set(a.subarray(0,y)); b.set(x,y); b.set(a.subarray(y),y+x.length); return b; }, ASK_LQ=Math.log(1-ASK_MU);
function askMut(p){ let a=null; const e=p.length, hop=ASK_PACE>1&&ASK_MU>0, far=()=>Math.min(1e9,Math.log(1-aR())/ASK_LQ)|0;   /* #727: with learning the distance to the next copying error is drawn; the rate is the same */
  for(let q=hop?far():0;q<e;q+=hop?1+far():1) if(hop||aR()<ASK_MU){ if(a===null)a=p.slice(); const f=(aR()*4)|0, sh=f*4, v=f===0?((aR()*5)|0):((aR()*16)|0); a[q]=(a[q]&~(15<<sh))|(v<<sh); }
  if(aR()<ASK_INS&&p.length<ASK_CAP){ if(a===null)a=p; const y=askSpot(a.length), x=aIns(); a=askPut(a,y,ASK_PAIR>0&&aR()<ASK_PAIR?[(x&~15)|1,(x&~15)|3]:[x]); } if(aR()<ASK_DEL&&p.length>1){ if(a===null)a=p; const y=(aR()*a.length)|0, b=new Uint16Array(a.length-1); b.set(a.subarray(0,y)); b.set(a.subarray(y+1),y); a=b; }
  if(aR()<ASK_DUP){ if(a===null)a=p; const l=1+((aR()*Math.min(12,a.length))|0), f=(aR()*(a.length-l+1))|0; if(a.length+l<=ASK_CAP)a=askPut(a,askSpot(a.length),a.slice(f,f+l)); else if(a===p)a=p.slice(); } return a===null?p:a; }
"""+s[j:]
open(sys.argv[2],'w').write(s)
