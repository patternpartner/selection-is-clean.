#!/usr/bin/env python3
# #749: the same save, for a third of the garbage.  python3 save.py in.html out.html     (lab/port/save-alloc.js prints a save's sha and what it allocated)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:110]); s=s.replace(a,b)
r("function askHex(p){ let s=''; for(let q=0;q<p.length;q++)s+=(p[q]+65536).toString(16).slice(1); return s; }",
"""/* #749: a save's text is written as bytes in one buffer (askO, askOp of it) and made a string once: a string for each instruction was two hundred megabytes a save, all of it thrown away */
let askO=new Uint8Array(ASK_ON?65536:0), askOp=0; function askOh(v){ if(askOp+4>askO.length)askOm(4); const o=askO; for(let k=12;k>=0;k-=4){ const x=(v>>k)&15; o[askOp++]=x<10?48+x:87+x; } } function askOm(n){ const a=new Uint8Array(Math.max(askO.length*2,askOp+n)); a.set(askO); askO=a; }
function askOn36(c,n){ const t=n.toString(36); if(askOp+1+t.length>askO.length)askOm(16); askO[askOp++]=c; for(let q=0;q<t.length;q++)askO[askOp++]=t.charCodeAt(q); } function askOs(){ const n=askOp; askOp=0; if(askO.length>1<<22){ const t=bytesStr(askO.subarray(0,n)); askO=new Uint8Array(65536); return t; } return bytesStr(askO.subarray(0,n)); }
function askHex(p){ askOp=0; for(let q=0;q<p.length;q++)askOh(p[q]); return askOs(); }""")
i=s.index("function askDiff(p,r,P){"); j=s.index("function askPatch(t,r)",i)
s=s[:i]+"""function askDiff(p,r,P){ const n=p.length, m=r.length; let i=0, j=0, lit=false, sk=0, bad=0; askOp=0; askO[askOp++]=61; if(P>0){ while(i<n&&i<m&&p[i]===r[i])i++; j=i; askOn36(67,P+i); } const fl=()=>{ lit=false; if(sk>0){ askOn36(83,sk); sk=0; } }, hx=v=>{ if(!lit){ if(askOp>=askO.length)askOm(1); askO[askOp++]=72; lit=true; } askOh(v); }, eq=(a,b)=>{ let c=0; while(c<6&&a+c<n&&b+c<m&&p[a+c]===r[b+c])c++; return c===6||(a+c===n&&c>0); };
  while(i<n){ let c=0; while(i+c<n&&j+c<m&&p[i+c]===r[j+c])c++; if(c>=6||(c>0&&i+c===n)){ fl(); askOn36(67,c); i+=c; j+=c; bad=0; continue; }
    let A=-1, B=0; if(bad<64)for(let q=1;q<=32&&A<0;q++)for(let a=Math.max(0,q-16);a<=Math.min(q,16);a++) if(i+a<n&&eq(i+a,j+q-a)){ A=a; B=q-a; break; }
    if(A<0){ bad++; hx(p[i++]); if(j<m){ sk++; j++; } continue; } for(let a=0;a<A;a++)hx(p[i++]); sk+=B; j+=B; }
  return askOs(); }
"""+s[j:]
r("let last=null; const from=(p,k,P)=>{ const a=new Uint16Array(p.length-P); let f=0; for(;k<p.b.length;k++){ a.set(p.b[k].o,f); f+=p.b[k].o.length; } return a; };",
  "let last=null, a0=new Uint16Array(65536), a1=new Uint16Array(65536); const from=(p,k,P,a)=>{ let f=0; for(;k<p.b.length;k++){ const o=p.b[k].o; for(let q=0;q<o.length;q++)a[f++]=o[q]; } return a.subarray(0,f); };")
r("h=askDiff(from(p,k,P),from(last,k,P),P);","{ const n=Math.max(p.length,last.length)-P; if(n>a0.length){ a0=new Uint16Array(n*2); a1=new Uint16Array(n*2); } h=askDiff(from(p,k,P,a0),from(last,k,P,a1),P); }")
r("for(const p of ps) if(p!==null)for(const z of (p.b===undefined?askChunk(p):p.b)) if(!Z.has(z)){ Z.add(z); T+=z.a.length; }","let O=null; for(let v=0;v<ps.length;v++){ const p=ps[v]; if(p===null)continue; const B=p.b===undefined?askChunk(p):p.b; for(let q=0;q<B.length;q++){ const z=B[q]; if(O!==null&&q<O.length&&O[q]===z)continue; if(!Z.has(z)){ Z.add(z); T+=z.a.length; } } O=B; }")
# --- bytes to text without a list of arguments for every 8,192 of them, and base64 straight to bytes
r("function askB64(u){ return btoa(bytesStr(new Uint8Array(u.buffer,u.byteOffset,u.byteLength))); }","function askB64(u){ return bytes64(new Uint8Array(u.buffer,u.byteOffset,u.byteLength)); }")
r("function bytesStr(u){","const __b64T=typeof TextDecoder!=='undefined'?new TextDecoder():null, __b64C=Uint8Array.from('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/',c=>c.charCodeAt(0));\nfunction asciiStr(u){ return __b64T!==null&&u.length>64?__b64T.decode(u):bytesStr(u); }   /* #749: bytes under 128 as a string, made once */\nfunction bytes64(u){ if(__b64T===null||u.length<64)return btoa(bytesStr(u)); const n=u.length, o=new Uint8Array(Math.ceil(n/3)*4), C=__b64C; let q=0, w=0; for(;q+2<n;q+=3){ const x=u[q]<<16|u[q+1]<<8|u[q+2]; o[w]=C[x>>18]; o[w+1]=C[(x>>12)&63]; o[w+2]=C[(x>>6)&63]; o[w+3]=C[x&63]; w+=4; } if(q<n){ const two=q+1<n, x=u[q]<<16|(two?u[q+1]<<8:0); o[w]=C[x>>18]; o[w+1]=C[(x>>12)&63]; o[w+2]=two?C[(x>>6)&63]:61; o[w+3]=61; } return __b64T.decode(o); }\nfunction bytesStr(u){")
r("function oSave(world){ const s=u=>btoa(bytesStr(u)),","function oSave(world){ const s=bytes64,")
s=s.replace("const t=bytesStr(askO.subarray(0,n)); askO=new Uint8Array(65536); return t; } return bytesStr(askO.subarray(0,n));","const t=asciiStr(askO.subarray(0,n)); askO=new Uint8Array(65536); return t; } return asciiStr(askO.subarray(0,n));")
# --- lists of a quarter of a million small numbers, made at their length
r("gr:Array.from(cut(askGr),(v,q)=>on[q]?v:0),sp:Array.from(cut(askSp),(v,q)=>on[q]?v:0),on:Array.from(on),","gr:list(cut(askGr),(v,q)=>on[q]?v:0),sp:list(cut(askSp),(v,q)=>on[q]?v:0),on:list(on,v=>v),")
r("b:Array.from(cut(askBorn),(v,q)=>m[q]>0||!on[q]?0:v),pk,t,hx:2}","b:list(cut(askBorn),(v,q)=>m[q]>0||!on[q]?0:v),pk,t,hx:2}")
r("function askSave(){ const T0=askTab;","function askSave(){ const T0=askTab, list=(a,f)=>{ const o=new Array(a.length); for(let q=0;q<a.length;q++)o[q]=f(a[q],q); return o; };")
r("const a=[]; for(const y of askKnown[g]) if(!askAt[g].has(y)&&!bare.has(y))a.push(y); pk.push(askPack(a));","const a=[]; askKnown[g].forEach(y=>{ if(!askAt[g].has(y)&&!bare.has(y))a.push(y); }); pk.push(askPack(a));")
r("if(Array.isArray(v)){ for(const x of v) if(!popPlain(x,d+1))return false; return true; }","if(Array.isArray(v)){ for(let q=0;q<v.length;q++){ const x=v[q]; if(typeof x==='number'?!isFinite(x):!popPlain(x,d+1))return false; } return true; }")
open(sys.argv[2],'w').write(s)
