#!/usr/bin/env python3
# #735: a smaller save (v 4). python3 save4.py in.html out.html
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
r("function askSave(){","""function askSum(ky){ let h=2166136261; for(let q=0;q<ky.length;q++){ const l=ky[q]%2097152; h=Math.imul(h^l,16777619); h=Math.imul(h^(((ky[q]-l)/2097152)|0),16777619); h^=h>>>13; } return h>>>0; }   /* over every key in its place: a list read back wrong says so */
/* #735 (v 4): AN ASK IS NAMED BY WHERE A LIVING CIRCUIT SHOWS IT. A key is 53 bits that nothing can shorten and keys were two fifths of a save, but nearly every ask on a list is shown by somebody, and the circuits are in the save. askRank numbers the different functions a row of circuits shows, in the order they first come, which does not
   depend on how a circuit is cut into blocks. kr: each place's number as a difference from the last (0 an empty place, 1 one nobody shows: its key is in km). m, the order asks were mastered in, is written as differences too */
function askRank(ps){ const Z=new Set(); let T=0; for(const p of ps) if(p!==null)for(const z of (p.b===undefined?askChunk(p):p.b)) if(!Z.has(z)){ Z.add(z); T+=z.a.length; } let L=64; while(L<2*T)L*=2; const A=new Int32Array(L), B=new Int32Array(L), V=new Int32Array(L), a=new Int32Array(T), b=new Int32Array(T), K=L-1; let n=0;
  for(const z of Z)for(let q=0;q<z.a.length;q++){ const h=z.a[q], l=z.b[q]; let y=(h^l)&K; while(V[y]!==0&&(A[y]!==h||B[y]!==l))y=(y+1)&K; if(V[y]===0){ A[y]=h; B[y]=l; a[n]=h; b[n]=l; V[y]=++n; } } return {n,key:v=>(a[v]>>>0)*2097152+b[v],at:k=>{ const l=k%2097152, h=((k-l)/2097152)|0; let y=(h^l)&K; while(V[y]!==0&&(A[y]!==h||B[y]!==l))y=(y+1)&K; return V[y]-1; }}; }
function askVar(v,skip){ const o=new Uint8Array(v.length*6); let n=0, l=0; for(let q=0;q<v.length;q++){ let x=v[q]; if(x>=skip){ const d=x-l; l=x; x=skip+(d<0?-2*d-1:2*d); } while(x>127){ o[n++]=x%128|128; x=Math.floor(x/128); } o[n++]=x; } return askB64(o.slice(0,n)); }   /* numbers under skip as they are, the others as differences from the last such, 7 bits a byte */
function askVarU(s,skip,N){ const o=askU(s,Uint8Array), v=new Float64Array(N); let n=0, l=0; for(let q=0;q<N;q++){ let x=0, f=1; for(;;){ if(n>=o.length)throw new Error('a save cut short'); const c=o[n++]; x+=(c&127)*f; f*=128; if(c<128)break; } if(x>=skip){ x-=skip; l+=x%2===1?-(x+1)/2:x/2; x=l; } v[q]=x; } return v; }
function askSave(){ const T0=askTab; """)
r("const m=cut(askMast), o={v:3,","const m=cut(askMast), row=[], kr=new Float64Array(ky.length), km=[]; if(T0!==null)for(const [p,k] of T0.m) if(row[k]===undefined)row[k]=p; const RK=askRank(row); for(let q=0;q<ky.length;q++) if(on[q]){ const v=RK.at(ky[q]); if(v<0){ kr[q]=1; km.push(ky[q]); } else kr[q]=v+2; } const o={v:4,")
r("ky:askPack(ky),","ck:askSum(ky),kr:askVar(kr,2),km:askPack(km),")
r("m:Array.from(m,(v,q)=>on[q]?v:0),","m:askVar(m.map((v,q)=>on[q]?v:0),1),")
r("function askLoad(A){ if(!A||(A.v!==1&&A.v!==2&&A.v!==3)||(A.v===3?","function askLoad(A){ if(!A||(A.v!==1&&A.v!==2&&A.v!==3&&A.v!==4)||(A.v>=3?")
r("const old=A.v!==3,","const old=A.v<3,")
r("ky=old?null:askUnpack(A.ky); if(om!==(om|0)||om>ASK_M||(old?w.length!==A.on.length*8:ky.length!==A.on.length))return;","ky=old?null:A.v===3?askUnpack(A.ky):askVarU(A.kr,2,A.on.length), am=A.v===4?askVarU(A.m,1,A.on.length):A.m; if(om!==(om|0)||om>ASK_M||(old?w.length!==A.on.length*8:ky.length!==A.on.length))return;")
r("askInit=true; askS=A.s|0;","if(A.v===4){ const RK=askRank(askOpen(A)), km=askUnpack(A.km); let f=0; for(let q=0;q<ky.length;q++){ if(ky[q]>=2&&ky[q]-2>=RK.n)throw new Error('an ask nobody shows'); ky[q]=ky[q]===0?0:ky[q]===1?km[f++]:RK.key(ky[q]-2); } if(askSum(ky)!==A.ck)throw new Error('the asks of this save do not add up'); } askInit=true; askS=A.s|0;")
r("askPut(G*ASK_M+k,y,z,s,A.m[q]|0,","askPut(G*ASK_M+k,y,z,s,am[q]|0,")
open(sys.argv[2],'w').write(s)
