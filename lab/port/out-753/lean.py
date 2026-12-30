#!/usr/bin/env python3
# #753: ONE INDEX OF THE ASKS IN PLACE OF THREE.  python3 lean.py engine.html out.html   The same world, byte for byte.
# What a region asks for was held as a Map (key to place), a Set (known already) and three typed tables (what askHits reads), some 160 bytes an ask beside the 20 of the list itself, and the lists never stop growing.
# Now one typed table a region: a word a slot, the ask's place in 21 bits and 11 bits of its key; the key itself is read from the list. askAt[g] keeps the Map's face (has, get, set, delete, size, keys) for the drawing and the readers. askKnown keeps only what is known and NOT on the list.
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:120]); s=s.replace(a,b)
def line(start,new):
    global s; a=s.index("\n"+start)+1; assert s.count("\n"+start)==1,start; b=s.index("\n",a); s=s[:a]+new+s[b:]
r("askAt=askEach(()=>new Map()), ","")
r("let askDon=-1, askS=0,","""
/* #753: a region's asks by key: askHx[g], a word a slot: 0 empty, -1 struck out, else 11 bits of the key and the place in the list, plus one */
class AskIx{ constructor(g){ this.g=g; this.b=g*ASK_M; this.size=0; this.used=0; this.V=new Int32Array(ASK_ON?32768:8); }
  at(key){ const lo=key%2097152; return this.find(((key-lo)/2097152)|0,lo); }
  find(hi,lo){ const V=this.V, K=V.length-1, T=hi>>>21, b=this.b, key=(hi>>>0)*2097152+lo; let y=(hi^lo)&K, e; while((e=V[y])!==0){ if((e>>>21)===T&&e!==-1&&askKy[b+(e&2097151)-1]===key)return (e&2097151)-1; y=(y+1)&K; } return -1; }
  has(key){ return this.at(key)>=0; } get(key){ const k=this.at(key); return k<0?undefined:k; }
  put(V,key,k){ const lo=key%2097152, hi=((key-lo)/2097152)|0, K=V.length-1; let y=(hi^lo)&K; while(V[y]!==0)y=(y+1)&K; V[y]=((hi>>>21)<<21)|(k+1); }
  set(key,k){ if((this.used+1)*2>this.V.length)this.grow(); this.put(this.V,key,k); this.size++; this.used++; return this; }   /* the list must hold the key at its place already; a key is set once */
  delete(key){ const lo=key%2097152, hi=((key-lo)/2097152)|0, V=this.V, K=V.length-1, k=this.find(hi,lo); if(k<0)return false; const w=((hi>>>21)<<21)|(k+1); let y=(hi^lo)&K; while(V[y]!==w)y=(y+1)&K; V[y]=-1; this.size--; return true; }   /* before the list lets go of the key */
  grow(){ let n=this.V.length; while(this.size*3>n)n*=2; const V=new Int32Array(n), O=this.V, b=this.b; for(let q=0;q<O.length;q++){ const e=O[q]; if(e!==0&&e!==-1)this.put(V,askKy[b+(e&2097151)-1],(e&2097151)-1); } this.V=V; this.used=this.size; }
  clear(){ this.V=new Int32Array(ASK_ON?32768:8); this.size=this.used=0; } *keys(){ for(const e of this.V) if(e!==0&&e!==-1)yield askKy[this.b+(e&2097151)-1]; } }
const askAt=Array.from({length:ASK_RG},(_,g)=>new AskIx(g)); let askDon=-1, askS=0,""")
line("const askHb0=ASK_ON","const askDirty=askEach(()=>true);")
line("function askTable(g){","function askTable(g){ askDirty[g]=false; askVer[g]=++askVn; }")
r("const askHu=askEach(()=>0), askGoneY=[], askGoneC","const askGoneC")
line("function askTableUp(g){","function askTableUp(g){ const lb=g*ASK_M;")
r("for(const k of askCame){ const key=askKy[lb+k], lo=key%2097152, hi=((key-lo)/2097152)|0; let x=(hi^lo)&K; while(V[x]!==0)x=(x+1)&K; A[x]=hi; B[x]=lo; V[x]=k+1; askHu[g]++; let y=","for(const k of askCame){ const key=askKy[lb+k], lo=key%2097152, hi=((key-lo)/2097152)|0; let y=")
line("function askHits(z,g){","function askHits(z,g){ const X=askAt[g], V=X.V, K=V.length-1, bs=X.b, A=z.a, B=z.b, H=askKh; let n=0; for(let q=0, e=A.length;q<e;q++){ const h=A[q], lo=B[q], T=h>>>21; let y=(h^lo)&K, w; while((w=V[y])!==0){ if((w>>>21)===T&&w!==-1&&askKy[bs+(w&2097151)-1]===(h>>>0)*2097152+lo){ H[n++]=(w&2097151)-1; break; } y=(y+1)&K; } } z.h=H.slice(0,n); z.v=askVer[g]; return z.h; }")
r("if(askKnown[g].has(y))continue;","if(askAt[g].at(y)>=0||askKnown[g].has(y))continue;")
r("askFull=true; askAt[g].delete(askKy[B+k]); }","askFull=true; askAt[g].delete(askKy[B+k]); askKnown[g].add(askKy[B+k]); }")
r("askDirty[g]=true; askKnown[g].add(askBk); askCame.push(k);","askDirty[g]=true; askCame.push(k);")
r("askGoneY.length=askGoneC.length","askGoneC.length"); r("const y=askKy[K]; askGoneY.push(y);","const y=askKy[K];")
r("askAt[G].set(y,k); if(deal)for(const kn of askKnown)kn.add(y); else askKnown[G].add(y); }","askAt[G].set(y,k); if(deal)for(let h=0;h<ASK_RG;h++) if(h!==G)askKnown[h].add(y); }")
# the count of different things done in any region (aUni): a bit an ask and a look at the other regions' tables, in place of a Set of all of them
r("?new Set():null;\n","?[]:null; let uniN=0;\n")
r("if(shw)for(let k=0;k<E;k++) if(askOn[Bk+k]&&c[k]>=0.1*al){ D++; if(uni!==null&&al>=50)uni.add(askKy[Bk+k]); }","let ub=null; if(uni!==null&&al>=50)uni.push(ub=[g,new Uint32Array(askHi)]); if(shw)for(let k=0;k<E;k++) if(askOn[Bk+k]&&c[k]>=0.1*al){ D++; if(ub!==null){ ub[1][k>>5]|=1<<(k&31); const y=askKy[Bk+k]; let was=false; for(const u of uni) if(u!==ub){ const h=askAt[u[0]].at(y); if(h>=0&&(u[1][h>>5]>>>(h&31)&1)!==0){ was=true; break; } } if(!was)uniN++; } }")
r("E.aUni=uni.size;","E.aUni=uniN;")
open(sys.argv[2],'w').write(s)
