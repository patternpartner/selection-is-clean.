import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
r("function tnbMemo(i,s){ if(!TNB_MEMO)return taskNeighbour(i,s);","""/* #798: THE EIGHT ANSWERS IN ONE LOOK (#631's idea again, world-identical). A loop turns its READ one sector a pass, so nearly every creature asks all eight; the nine cells were walked once for each.
   Those standing in the cells are laid side by side once a tick, in the order of sunStep's lists (so a tie falls as before; a creature is its own distance nought), and the first question answers all. #631 was refused on two
   noisy field pairs; the same world is timed under node (#766). TNB_ALL=0 walks as before, 2 does both and counts where they differ (tEv.tnbBad). */
const TNB_ALL=__tk('__TNB_ALL',1)|0, _pkS=new Int32Array(FIELD_W*FIELD_H+1), _pkI=new Int32Array(CAP), _pkX=new Float64Array(CAP), _pkY=new Float64Array(CAP), _pkB=new Float64Array(8); let _pkT=-1;
function tnbPack(){ let n=0; const C=FIELD_W*FIELD_H; for(let c=0;c<C;c++){ _pkS[c]=n; for(let j=sunHead[c];j>=0;j=sunNext[j]){ _pkI[n]=j; _pkX[n]=px[j]; _pkY[n++]=py[j]; } } _pkS[C]=n; _pkT=tick; }
function tnbAll(i){ if(_pkT!==tick)tnbPack(); const X=px[i], Y=py[i], cx=__cl(Math.floor(X/(W/FIELD_W)),0,FIELD_W-1), cy=__cl(Math.floor(Y/(H/FIELD_H)),0,FIELD_H-1), x0=cx>0?cx-1:0, x1=cx<FIELD_W-1?cx+1:cx, y1=cy<FIELD_H-1?cy+1:cy, R=CELL*CELL; _pkB.fill(R); _tnbV.fill(-1);
  for(let y=cy>0?cy-1:0;y<=y1;y++)for(let q=_pkS[y*FIELD_W+x0], e=_pkS[y*FIELD_W+x1+1];q<e;q++){ const ex=_pkX[q]-X, ey=_pkY[q]-Y, d2=ex*ex+ey*ey; if(d2>=R||d2===0)continue;
    const ax=ex<0?-ex:ex, ay=ey<0?-ey:ey, t=1e-9*(ax+ay), d=ax-ay; let s; if(ax>t&&ay>t&&(d>t||-d>t))s=ey<0?(ex<0?(d>0?0:1):(d>0?3:2)):(ex>0?(d>0?4:5):(d>0?7:6)); else s=taskSect(ex,ey);
    if(d2<_pkB[s]){ const j=_pkI[q]; if(j<N&&palive[j]){ _pkB[s]=d2; _tnbV[s]=j; } } } }
function tnbMemo(i,s){ if(TNB_ALL>0&&TNB_MEMO){ if(_tnbI!==i||_tnbT!==tick){ _tnbI=i; _tnbT=tick; tnbAll(i); } if(TNB_ALL===2){ tEv.tnbN=(tEv.tnbN|0)+1; if(taskNeighbour(i,s)!==_tnbV[s])tEv.tnbBad=(tEv.tnbBad|0)+1; } return _tnbV[s]; } if(!TNB_MEMO)return taskNeighbour(i,s);""")
r("  sunCnt.fill(0); sunHead.fill(-1); for(let i=0;i<N;i++) if(palive[i]){","  _pkT=-1; sunCnt.fill(0); sunHead.fill(-1); for(let i=0;i<N;i++) if(palive[i]){")
open(p,'w').write(s)
