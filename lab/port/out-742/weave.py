#!/usr/bin/env python3
# #743: AN ORGANISM IS DRAWN BY WHAT IT CAN DO. python3 weave.py in.html out.html    drawing only: nothing here is read by the world
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("function askDrawG(G){ const P=askPic[G];","""/* #743: A SKILL IS A PICTURE. What a circuit has learnt is a function of up to sixteen inputs, and that is a yes or a no for each of 65,536 cases: 256 by 256 of them. Past 1,400 instructions the seed head told a viewer nothing, so a head is now what the
   most able organism of its region was last seen doing: three of its asked-for functions laid over one another, eight colours for the eight ways they can agree, wound round a disc. The inputs that matter most to the three set the large shapes and those that matter least the finest,
   and the disc has a fold for every two inputs that count. Each time it is redrawn (100 ticks) the newest skill not yet in it takes the place of the oldest. Nothing in it is drawn by hand. Returns false when there is nothing to show yet, and the seed head is drawn. */
const ASK_INK=[[[14,20,34],[38,70,83],[42,157,143],[233,196,106],[112,58,120],[231,111,81],[180,200,220],[250,240,220]],[[20,14,30],[74,48,109],[170,68,120],[247,178,103],[34,90,110],[244,132,95],[140,190,178],[252,236,214]],[[10,24,26],[24,82,80],[88,150,96],[222,214,120],[60,70,130],[214,120,70],[150,205,215],[244,246,226]],[[24,16,18],[104,42,52],[196,82,60],[240,190,110],[52,64,104],[108,142,168],[214,168,170],[250,240,230]]];
function askWeave(P,p,G,R){ const z=Math.ceil(2*R); if(P.c===null)P.c=__artCanvas(z,z); const W=askOW, B=p.b, n=W*32; if(P.w!==W){ P.w=W; P.l=[]; }
  const keep=aReg.slice(0,ASK_REG*W); let got=null; { let k=Math.max(0,B.length-4), wants=[]; for(let j=k;j<B.length;j++)for(let q=0;q<B[j].a.length;q++)wants.push(askAt[G].has((B[j].a[q]>>>0)*2097152+B[j].b[q])); const e=askAtB(B,k), outs=[]; askRx=null; aReg.set(e); let q=0;
    for(;k<B.length;k++)for(const x of B[k].o){ askStep(x); if((x&15)===3&&wants[q++]===true){ const d=((x>>4)&ARM)*W; outs.push(aReg.slice(d,d+W)); if(outs.length>16)outs.shift(); } }
    const same=(a,b)=>{ for(let y=0;y<W;y++) if(a[y]!==b[y])return false; return true; }; for(let y=outs.length-1;y>=0&&P.l.length<3;y--) if(!P.l.some(a=>same(a,outs[y])))P.l.push(outs[y]); if(P.l.length===3) for(let y=outs.length-1;y>=0;y--) if(!P.l.some(a=>same(a,outs[y]))){ P.l.pop(); P.l.unshift(outs[y]); break; } }
  aReg.set(keep); askRx=null; if(P.l.length<3)return false; const ni=Math.round(Math.log2(n)), inf=new Float64Array(ni), M5=[0x55555555,0x33333333,0x0F0F0F0F,0x00FF00FF,0x0000FFFF], pop=v=>{ v-=(v>>>1)&0x55555555; v=(v&0x33333333)+((v>>>2)&0x33333333); return Math.imul((v+(v>>>4))&0x0F0F0F0F,0x01010101)>>>24; };
  for(const t of P.l)for(let k=0;k<ni;k++){ let c=0; if(k<5)for(let y=0;y<W;y++)c+=pop((t[y]^(t[y]>>>(1<<k)))&M5[k]); else for(let y=0,h=1<<(k-5);y<W;y++) if((y&h)===0)c+=pop(t[y]^t[y|h]); inf[k]+=c; }
  const by=[...inf.keys()].filter(k=>inf[k]>0).sort((a,b)=>inf[b]-inf[a]||a-b), m=by.length; if(m<2)return false; const nu=(m+1)>>1, nv=m>>1, U=new Uint32Array(1<<nu), V=new Uint32Array(1<<nv); for(let u=0;u<U.length;u++){ const c=u^(u>>1); for(let y=0;y<nu;y++) if((c>>(nu-1-y))&1)U[u]|=1<<by[2*y]; } for(let v=0;v<V.length;v++){ const c=v^(v>>1); for(let y=0;y<nv;y++) if((c>>(nv-1-y))&1)V[v]|=1<<by[2*y+1]; }
  P.c.width=z; P.c.height=z; const g=P.c.getContext('2d'); if(!g||typeof g.createImageData!=='function')return false; const I=g.createImageData(z,z); if(!I||!I.data)return false; const D=I.data, ink=ASK_INK[G&3], F=Math.max(3,(m+1)>>1), [A,E,C]=P.l;
  for(let y=0,o=0;y<z;y++)for(let x=0;x<z;x++,o+=4){ let cr=0,cg=0,cb=0,h=0; for(let q=0;q<4;q++){ const X0=(x+0.25+0.5*(q&1)-R)/R, Y0=(y+0.25+0.5*(q>>1)-R)/R, d=Math.sqrt(X0*X0+Y0*Y0); if(d>=1)continue; h++; let a=(Math.atan2(X0,-Y0)/6.283185307+1)%1*F; a-=Math.floor(a); a=2*Math.min(a,1-a); const i=(U[Math.min(U.length-1,(a*U.length)|0)]|V[(d*V.length)|0])>>>0, w=i>>>5, b=i&31, c=ink[((A[w]>>>b)&1)*4+((E[w]>>>b)&1)*2+((C[w]>>>b)&1)]; cr+=c[0]; cg+=c[1]; cb+=c[2]; }
    if(h>0){ D[o]=cr/h; D[o+1]=cg/h; D[o+2]=cb/h; D[o+3]=h*63.75; } }
  g.putImageData(I,0,0); P.v=true; return true; }
function askDrawG(G){ const P=askPic[G];""")
r("if(b>=0&&aProg[b]!==P.p){ P.p=aProg[b]; if(P.p.b===undefined)askChunk(P.p);","P.v=false; const Rw=Math.min(W,H)*0.2; if(b>=0&&aProg[b].length>1400&&(aProg[b].b!==undefined||(askChunk(aProg[b]),true))&&askWeave(P,aProg[b],G,Rw))P.p=null; else if(b>=0&&aProg[b]!==P.p){ P.p=aProg[b]; if(P.p.b===undefined)askChunk(P.p);")
r("X.globalAlpha=0.6; const m=Math.min(W,H)*0.015;","X.globalAlpha=P.v?0.88:0.6; const m=Math.min(W,H)*0.015;")
r("if(P.at<0||tick-P.at>=100||tick<P.at){ P.at=tick;","if(P.at<0||tick-P.at>=100||tick<P.at){ P.at=P.at<0?Math.max(0,tick-25*G):tick;")   # the four a quarter of a round apart
open(sys.argv[2],'w').write(s)
