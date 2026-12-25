# #708: the drawing frames the creatures.   python3 patch.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r('function renderArt(){\n','''// #708 - THE PICTURE FRAMES THE CREATURES. A third of the phone's universes come to live on one to three per cent of their ground, 1,700
// creatures inside a square of 40 units, and the picture of the most inventive world was a white dot. The view now closes in on the box
// that holds 84% of the living, slowly, when they fill less than about two thirds of it either way; a spread world is drawn as before.
// Only the distances grow, and a body in a crowd is drawn no larger than the room it has, so a crowd opens out. DRAWING ONLY: positions are moved into the view, drawn,
// and put back bit for bit, the grid is rebuilt from the true ones, and nothing is drawn from Math.random. VIEW_FIT=0 is the old picture.
const VIEW_FIT=(__tk('__VIEW_FIT',1)|0)!==0; let __vz=1, __vx=0, __vy=0, __vtz=1, __vtx=0, __vty=0, __vn=0, __vS=null; const __vA=[];
function __viewAim(){ const xs=new Float32Array(N), ys=new Float32Array(N); let n=0; for(let i=0;i<N;i++) if(palive[i]&&px[i]===px[i]&&py[i]===py[i]){ xs[n]=px[i]; ys[n++]=py[i]; } if(n<50){ __vtz=1; return; }
  const a=xs.subarray(0,n).sort(), b=ys.subarray(0,n).sort(), lo=(n*0.08)|0, hi=n-1-lo, bw=Math.max(8,a[hi]-a[lo]), bh=Math.max(8,b[hi]-b[lo]); let z=Math.min(W/bw,H/bh)/1.3; if(z<(__vtz>1?1.15:1.35))z=1; if(z>16)z=16;
  __vtz=z; __vtx=(a[hi]+a[lo])/2; __vty=(b[hi]+b[lo])/2; }
function renderArt(){
  if(!VIEW_FIT){ __renderArt(); return; }
  const first=__vn===0; if((__vn++%15)===0)__viewAim();
  if(__vtz===1&&__vz<1.02){ __vz=1; __renderArt(); return; }
  const w0=W/__vz, h0=H/__vz; if(first){ __vz=__vtz; __vx=__vtx-W/__vz/2; __vy=__vty-H/__vz/2; }   // a universe opened on a saved crowd starts framed
  else { if(__vz===1){ __vx=0; __vy=0; } let cx=__vx+w0/2, cy=__vy+h0/2; __vz*=Math.pow(__vtz/__vz,0.04); if(__vtz>1){ cx+=(__vtx-cx)*0.06; cy+=(__vty-cy)*0.06; } __vx=cx-W/__vz/2; __vy=cy-H/__vz/2; }
  __vx=__cl(__vx,0,W-W/__vz); __vy=__cl(__vy,0,H-H/__vz);
  const X0=[px,flashX1,flashX2], Y0=[py,flashY1,flashY2]; if(tRx!==null){ X0.push(tRx); Y0.push(tRy); }
  const all=X0.concat(Y0), m=X0.length; if(!__vS||__vS.length!==pSz.length)__vS=new Float32Array(pSz.length); __vS.set(pSz); for(let q=0;q<all.length;q++){ const a=all[q]; if(!__vA[q]||__vA[q].length!==a.length)__vA[q]=new Float32Array(a.length); __vA[q].set(a); const o=q<m?__vx:__vy; for(let i=0;i<a.length;i++)a[i]=(a[i]-o)*__vz; }
  try{ __renderArt(); }
  finally{ pSz.set(__vS); for(let q=0;q<all.length;q++)all[q].set(__vA[q]); clearGrid(); for(let i=0;i<N;i++){ if(!palive[i])continue; const k=gKey(px[i],py[i]); pnext[i]=grid[k]; grid[k]=i; } }
}
function __renderArt(){
''')
r("X.globalAlpha=0.04; X.drawImage(s.f,0,0,W,H);","X.globalAlpha=0.04; if(__vz===1)X.drawImage(s.f,0,0,W,H); else X.drawImage(s.f,__vx/W*FIELD_W,__vy/H*FIELD_H,FIELD_W/__vz,FIELD_H/__vz,0,0,W,H);")
r("if(ex*ex+ey*ey>CELL*CELL*4)continue; X.moveTo","if(ex*ex+ey*ey>CELL*CELL*4*__vz*__vz)continue; X.moveTo")
r("smx+=(mx-smx)*.05;smy+=(my-smy)*.05;","if(__vz>1&&mx>0){ smx+=(__vx+mx/__vz-smx)*.05; smy+=(__vy+my/__vz-smy)*.05; } else { smx+=(mx-smx)*.05;smy+=(my-smy)*.05; }   /* #708: a pointer rests on what is drawn under it */")
r("  X.lineWidth=0.6; const bk=ART_BONDQ","  let thin=1; if(__vz>1){ let o=0, n=0; for(let i=0;i<s.occ.length;i++){ const v=s.occ[i]; o+=v*v; n+=v; } if(n>0)thin=Math.min(1,5*n/o); }   /* #708: light a thread or a bond gives in a crowded view: the lines grow with the distances, the paper does not */\n  X.lineWidth=0.6; const bk=ART_BONDQ")
r("al=bond*(1-d/47)*0.06*dens*","al=bond*(1-d/47)*0.06*dens*")
r("X.lineWidth=0.7; const ta=Math.min(0.34,0.26*dens+0.08);","X.lineWidth=0.7; const ta=Math.min(0.34,0.26*dens+0.08)*thin;")
r("if(bond>0.2){ const d=Math.sqrt(d2),al=","if(bond>0.2&&(thin===1||((i*7+j*13)&63)<64*thin)){ const d=Math.sqrt(d2),al=")   # a bond's light has a floor (1/32), so thin by drawing fewer
r("X.globalAlpha=a*lw*0.35; X.lineWidth=Math.max(0.6,sz*0.9);","X.globalAlpha=a*lw*0.35*(__vz>1?Math.min(1,3/Math.sqrt(dx*dx+dy*dy))*Math.sqrt(thin):1); X.lineWidth=Math.max(0.6,sz*0.9);")
r("lw=oc>4?Math.pow(4/oc,0.85):1;","lw=oc>4?(__vz>1?4/oc:Math.pow(4/oc,0.85)):1;")
r("const sz=Math.max(0.6,pSz[i]), col=collapse[i]","if(__vz>1){ const o=s.occ[gKey(px[i],py[i])]; if(o>5)pSz[i]*=Math.sqrt(5/o); } const sz=Math.max(0.6,pSz[i]), col=collapse[i]")   # a body in a crowd is drawn no larger than the room it has
r("X.strokeStyle=`rgba(255,225,130,${bright*0.4})`; X.lineWidth=1.4*bright+0.3;","X.strokeStyle=`rgba(255,225,130,${bright*(__vz>1?0.4/Math.sqrt(__vz):0.4)})`; X.lineWidth=__vz>1?0.6:1.4*bright+0.3;")
open(sys.argv[2],'w').write(s)
