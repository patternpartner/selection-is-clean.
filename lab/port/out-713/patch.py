import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("const TASK_ASK=TASK_OPEN?","""/* #713: TASK_ASKCHR=n - A CIRCUIT IS n CHROMOSOMES, AND A NEWBORN'S HAS TWO PARENTS. Copying errors are what ends the growth of circuits (#707): every line loses skills as fast as it finds them. The chromosomes run one after another, registers cleared between; a border is op 15 and never
   changes. Both parents are picked as before (the most able of ASK_SEX askers, twice) and each chromosome comes from either, so one line's losses are not every child's. TASK_ASKONE=1 is the control: the same chromosomes, one parent. A circuit from before is one chromosome and n-1 empty ones. 0: circuits as #704 shipped them. */
const ASK_CHR=Math.max(0,Math.min(64,__tk('__TASK_ASKCHR',0)|0)), ASK_ONE=(__tk('__TASK_ASKONE',0)|0)!==0, ASK_BORD=15; let askDon2=-1;
const TASK_ASK=TASK_OPEN?""")
r("function askEval(i){","""function askCross(a,b){ const o=[]; let i=0, j=0; for(let c=0;c<ASK_CHR;c++){ let x=i, y=j; while(x<a.length&&(a[x]&15)!==ASK_BORD)x++; while(y<b.length&&(b[y]&15)!==ASK_BORD)y++; const w=aR()<0.5, q=w?a:b, s=w?i:j, e=Math.min(w?x:y,s+Math.max(0,ASK_CAP-ASK_CHR-o.length)); for(let k=s;k<e;k++)o.push(q[k]); if(c<ASK_CHR-1)o.push(ASK_BORD); i=Math.min(a.length,x+1); j=Math.min(b.length,y+1); } return o; }
function askMutC(a){ for(let q=0;q<a.length;q++) if((a[q]&15)!==ASK_BORD&&aR()<ASK_MU){ const f=(aR()*4)|0, sh=f*4, v=f===0?((aR()*5)|0):((aR()*16)|0); a[q]=(a[q]&~(15<<sh))|(v<<sh); }
  if(aR()<ASK_INS&&a.length<ASK_CAP)a.splice((aR()*(a.length+1))|0,0,aIns()); if(aR()<ASK_DEL&&a.length>1){ const q=(aR()*a.length)|0; if((a[q]&15)!==ASK_BORD)a.splice(q,1); }
  if(aR()<ASK_DUP){ const l=1+((aR()*Math.min(12,a.length))|0), f=(aR()*(a.length-l+1))|0, c=a.slice(f,f+l); if(a.length+l<=ASK_CAP&&!c.some(x=>(x&15)===ASK_BORD))a.splice((aR()*(a.length+1))|0,0,...c); } return Uint16Array.from(a); }
function askEval(i){""")
r("else if(op===3){ const k=askAt.get(aKey(r,d));","else if(op===15){ r.fill(0); } else if(op===3){ const k=askAt.get(aKey(r,d));")
r("const q=askMut(aProg[from]); aProg[i]=q;","if(ASK_CHR>0){ const m=askDon2>=0&&pa===askDon&&palive[askDon2]&&aProg[askDon2]!==null?askDon2:from; aProg[i]=askMutC(askCross(aProg[from],aProg[m])); askEval(i); return; } const q=askMut(aProg[from]); aProg[i]=q;")
r("if(ASK_ON)askDon=askPick(m0); try{ replBirth(i); }finally{ genome=g0; askDon=-1; }","if(ASK_ON){ askDon=askPick(m0); if(ASK_CHR>0&&!ASK_ONE)askDon2=askPick(m0); } try{ replBirth(i); }finally{ genome=g0; askDon=-1; askDon2=-1; }")
# drawing: a border clears what the instructions before it made
r("if(op===1){ for(let k=0;k<8;k++)r[d*8+k]=~(r[s*8+k]&r[t*8+k]); last[d]=q; }","if(op===15){ r.fill(0); last.fill(-1); } else if(op===1){ for(let k=0;k<8;k++)r[d*8+k]=~(r[s*8+k]&r[t*8+k]); last[d]=q; }")
open(sys.argv[2],'w').write(s)
