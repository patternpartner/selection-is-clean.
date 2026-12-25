import sys
s=open(sys.argv[1]).read(); DEF=sys.argv[3] if len(sys.argv)>3 else '1'
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
r("const TASK_ASK=TASK_OPEN?","""/* #714: TASK_ASKRG=4 - REGIONS THAT ASK FOR DIFFERENT THINGS. Every universe was one kind of creature (#697), because it had one job. The world is cut in four regions of equal numbers (the median of the living across, then of each half down,
   taken again every ASK_EV ticks); a creature belongs to the region it is born in, for life. Each region keeps an ask list of its own, grown out of what a tenth of ITS creatures can do, and a circuit's parent is the most able of ASK_SEX askers of the region, or with
   odds ASK_MIG of any. A quarter of the creatures learns nearly as much a head as all of them do, so four kinds cost each creature little. A universe saved with one list deals it out, each ask to one region. Reads positions, moves nothing: the world of words does not
   see it. 1: one list, as #704 shipped it. */
const ASK_RG=(__tk('__TASK_ASKRG',"""+DEF+""")|0)>1?4:1, ASK_MIG=__tk('__TASK_ASKMIG',20)/1000; let askCut=null, askDonG=-1;
const TASK_ASK=TASK_OPEN?""")
r("aGen=new Uint16Array(ASK_ON?CAP:0);","aGen=new Uint16Array(ASK_ON?CAP:0), aRg=new Uint8Array(ASK_ON?CAP:0);")
r("const askW=new Uint32Array(ASK_M*8), askL=new Int16Array(ASK_M), askOn=new Uint8Array(ASK_M), askMast=new Int32Array(ASK_M), askAt=new Map(), askKnown=new Set(), askPW=[], askPL=[];",
  "const ASK_MM=ASK_M*ASK_RG, askEach=f=>Array.from({length:ASK_RG},f), askW=new Uint32Array(ASK_MM*8), askL=new Int16Array(ASK_MM), askOn=new Uint8Array(ASK_MM), askMast=new Int32Array(ASK_MM), askAt=askEach(()=>new Map()), askKnown=askEach(()=>new Set()), askPW=askEach(()=>[]), askPL=askEach(()=>[]);   /* one list after another, ASK_M asks a region; askAt gives the place in the region's own list */")
r("let askSeed=null, askSeedG=0;","const askSeed=askEach(()=>null), askSeedG=askEach(()=>0);")
r("function askEval(i){ const p=aProg[i], b=i*ASK_FW;","""function askRgAt(x,y){ return ASK_RG===1||askCut===null?0:x<askCut[0]?(y<askCut[1]?0:1):(y<askCut[2]?2:3); }
function askCutNow(){ if(ASK_RG===1)return; const v=[]; for(let i=0;i<N;i++) if(palive[i])v.push(i); if(v.length<50)return; v.sort((a,b)=>px[a]-px[b]); const h=v.length>>1, md=a=>{ const y=a.map(i=>py[i]).sort((p,q)=>p-q); return y[y.length>>1]; }; askCut=[px[v[h]],md(v.slice(0,h)),md(v.slice(h))]; }
function askEval(i){ const g0=aRg[i], at=askAt[g0], lb=g0*ASK_M, p=aProg[i], b=i*ASK_FW;""")
r("else if(op===3){ const k=askAt.get(aKey(r,d)); if(k!==undefined&&!((aCan[b+(k>>5)]>>>(k&31))&1)){ aCan[b+(k>>5)]|=1<<(k&31); sum+=askL[k]; n++; } } }",
  "else if(op===3){ const k=at.get(aKey(r,d)); if(k!==undefined&&!((aCan[b+(k>>5)]>>>(k&31))&1)){ aCan[b+(k>>5)]|=1<<(k&31); sum+=askL[lb+k]; n++; } } }")
r("function askBirth(i,pa){ if(askDon>=0","function askBirth(i,pa){ aRg[i]=askDonG>=0?askDonG:askRgAt(px[i],py[i]); if(askDon>=0")
r("if(askSeed!==null){ aProg[i]=askSeed; aGen[i]=askSeedG+1; }","if(askSeed[aRg[i]]!==null){ aProg[i]=askSeed[aRg[i]]; aGen[i]=askSeedG[aRg[i]]+1; }")
r("function askPick(m){ let b=-1;","function askPick(m){ let b=-1; if(askDonG>=0&&aR()>=ASK_MIG){ for(let q=0,t=0;q<ASK_SEX&&t<64;t++){ const i=rAll[(aR()*m)|0]; if(!palive[i]||aRg[i]!==askDonG)continue; q++; if(b<0||aSum[i]>aSum[b])b=i; } return b; }")
r("function askMove(w,r){ aGen[w]=aGen[r];","function askMove(w,r){ aGen[w]=aGen[r]; aRg[w]=aRg[r];")
r("if(ASK_ON)askDon=askPick(m0); try{","if(ASK_ON){ if(ASK_RG>1&&askCut!==null)askDonG=askRgAt(px[i],py[i]); askDon=askPick(m0); } try{")
r("genome=g0; askDon=-1; }","genome=g0; askDon=-1; askDonG=-1; }")
# askAdd, askGrow
i=s.index("function askAdd(o,lev){"); j=s.index("function askWork(){"); 
s=s[:i]+"""function askAdd(o,lev,g){ const key=aKey(aTmp,0), kn=askKnown[g], B=g*ASK_M; if(kn.has(key))return false; let z=true, f=true; for(let x=0;x<8;x++){ if(aTmp[x]!==0)z=false; if(aTmp[x]!==0xFFFFFFFF)f=false; } if(z||f)return false; let k=-1; for(let q=0;q<ASK_M;q++) if(!askOn[B+q]){ k=q; break; }
  if(k<0){ for(let q=0;q<ASK_M;q++) if(askMast[B+q]>0&&(k<0||askMast[B+q]<askMast[B+k]))k=q; if(k<0)return false; askAt[g].delete(aKey(askW,(B+k)*8)); }   /* full: the oldest mastered ask makes room */
  askW.set(aTmp,(B+k)*8); askL[B+k]=lev; askOn[B+k]=1; askMast[B+k]=0; askAt[g].set(key,k); kn.add(key); return true; }
function askGrow(){ if(!askInit){ askInit=true; let h=0; for(let i=0;i<N;i++) if(palive[i])h=(Math.imul(h,31)+((px[i]*64)|0)+((py[i]*4096)|0))|0; askS=h||1; for(const kn of askKnown)for(let v=0;v<8;v++)kn.add(aKey(aIn,v*8)); askCutNow(); for(let i=0;i<N;i++) if(palive[i]&&aProg[i]===null){ aProg[i]=ASK_F0; aRg[i]=askRgAt(px[i],py[i]); } }
  else askCutNow();
  let H=0, L=0, S=0, D=0, tot=0, most=0; const uni=ASK_RG>1?new Set():null;
  for(let g=0;g<ASK_RG;g++){ const Bk=g*ASK_M, pw=askPW[g], pl=askPL[g], c=new Int32Array(ASK_M); let al=0; for(let i=0;i<N;i++){ if(!palive[i]||aRg[i]!==g)continue; al++; for(let f=0;f<ASK_FW;f++){ let v=aCan[i*ASK_FW+f]; while(v!==0){ const t=v&-v; c[f*32+31-Math.clz32(t)]++; v^=t; } } }
    let open=0; for(let k=0;k<ASK_M;k++){ const K=Bk+k; if(!askOn[K])continue; if(askMast[K]===0&&c[k]>=0.1*al&&al>=50){ askMast[K]=++askN; pw.push(askW.slice(K*8,K*8+8)); pl.push(askL[K]); if(askL[K]>askTop)askTop=askL[K]; } if(askMast[K]===0)open++; }
    let made=false; const m=pw.length; for(let t=0;t<400&&open<ASK_M/2;t++){ let a=(aR()*(m+8))|0, b=(aR()*(m+8))|0; if(m>40&&a>=8&&aR()<0.7)a=8+m-1-((aR()*40)|0); const A=a<8?aIn:pw[a-8], ao=a<8?a*8:0, B=b<8?aIn:pw[b-8], bo=b<8?b*8:0, la=a<8?0:pl[a-8], lb=b<8?0:pl[b-8];
      for(let x=0;x<8;x++)aTmp[x]=~(A[ao+x]&B[bo+x]); if(askAdd(0,1+Math.max(la,lb),g)){ open++; made=true; } }
    if(made)for(let i=0;i<N;i++) if(palive[i]&&aRg[i]===g)askEval(i);
    let best=-1; for(let i=0;i<N;i++){ if(!palive[i]||aRg[i]!==g)continue; H+=aN[i]; S+=aSum[i]; if(aProg[i]!==null)L+=aProg[i].length; if(best<0||aSum[i]>aSum[best])best=i; } for(let k=0;k<ASK_M;k++) if(askOn[Bk+k]&&c[k]>=0.1*al){ D++; if(uni!==null&&al>=50)uni.add(aKey(askW,(Bk+k)*8)); }
    if(ASK_SEED&&al>=50&&best>=0&&aN[best]>0){ askSeed[g]=aProg[best]; askSeedG[g]=aGen[best]; } tot+=al; if(best>=0&&aN[best]>most)most=aN[best]; }
  const E=tEv; E.aMast=askN; E.aTop=askTop; E.aDone=D; if(uni!==null)E.aUni=uni.size; E.aHeld=+(H/Math.max(1,tot)).toFixed(2); E.aLev=+(S/Math.max(1,tot)).toFixed(1); E.aLen=+(L/Math.max(1,tot)).toFixed(1); E.aBest=most; }
"""+s[j:]
i=s.index("function askSave(){"); j=s.index("\n",s.index("for(let v=0;v<8;v++)askKnown.add(aKey(aIn,v*8)); for(let q=0;q*8<P.length;q++)"))
s=s[:i]+"""function askSave(){ const t=askTab===null?[]:askTab.t; askTab=null; const pack=pw=>{ const P=new Uint32Array(pw.length*8); pw.forEach((w,q)=>P.set(w,q*8)); return askB64(P); }; const o={v:ASK_RG>1?2:1,s:askS,n:askN,top:askTop,w:askB64(askW),l:Array.from(askL),on:Array.from(askOn),m:Array.from(askMast),pw:ASK_RG>1?askPW.map(pack):pack(askPW[0]),pl:ASK_RG>1?askPL.map(x=>x.slice()):askPL[0].slice(),t}; if(ASK_RG>1)o.cut=askCut; return o; }
function askLoad(A){ if(!A||(A.v!==1&&A.v!==2)||(A.v===2&&ASK_RG===1))return; try{ const w=askU(A.w,Uint32Array), deal=A.v===1&&ASK_RG>1; if(w.length!==(deal?ASK_M*8:askW.length))return; const pws=(A.v===2?A.pw:[A.pw]).map(x=>askU(x,Uint32Array)), pls=A.v===2?A.pl:[A.pl]; askInit=true; askS=A.s|0; askN=A.n|0; askTop=A.top|0;
    if(!deal){ askW.set(w); for(let k=0;k<ASK_MM;k++){ askL[k]=A.l[k]|0; askOn[k]=A.on[k]|0; askMast[k]=A.m[k]|0; } if(Array.isArray(A.cut))askCut=A.cut.slice(); }
    else { askOn.fill(0); for(let k=0;k<ASK_M;k++) if(A.on[k]){ const K=((aR()*ASK_RG)|0)*ASK_M+k; askW.set(w.subarray(k*8,k*8+8),K*8); askL[K]=A.l[k]|0; askOn[K]=1; askMast[K]=A.m[k]|0; } askCutNow(); for(let i=0;i<N;i++) if(palive[i])aRg[i]=askRgAt(px[i],py[i]); }   /* one list, dealt out */
    for(let g=0;g<ASK_RG;g++){ const kn=askKnown[g], at=askAt[g], P=pws[deal?0:g], pl=pls[deal?0:g]; askPW[g].length=0; askPL[g].length=0; at.clear(); kn.clear(); for(let v=0;v<8;v++)kn.add(aKey(aIn,v*8)); for(let q=0;q*8<P.length;q++){ const x=P.slice(q*8,q*8+8); askPW[g].push(x); askPL[g].push(pl[q]|0); kn.add(aKey(x,0)); }
      for(let k=0;k<ASK_M;k++){ const K=g*ASK_M+k; if(askOn[K]){ const y=aKey(askW,K*8); at.set(y,k); kn.add(y); } } if(deal)for(let k=0;k<ASK_M;k++) if(A.on[k])kn.add(aKey(w,k*8)); } for(let i=0;i<N;i++) if(palive[i])askEval(i); }catch(_){} }"""+s[j:]
r("rows[rows.length-1].push(askRow(i),aGen[i]);","{ rows[rows.length-1].push(askRow(i),aGen[i]); if(ASK_RG>1)rows[rows.length-1].push(aRg[i]); }")
r("aGen[i]=R[19]|0; }catch","aGen[i]=R[19]|0; aRg[i]=ASK_RG>1?(R[20]|0)&3:0; }catch")
# drawing: one head a region, each in its corner
r("let askPic=null; function askDraw(){ if(!ASK_ON)return; if(askPic===null)askPic={c:null,p:null,at:-1,r:0}; const P=askPic;","let askPic=null; function askDraw(){ if(!ASK_ON)return; if(askPic===null)askPic=askEach(()=>({c:null,p:null,at:-1,r:0})); for(let g=0;g<ASK_RG;g++)askDrawG(g); }   /* #714: one head a region, each in its region's corner */\nfunction askDrawG(G){ const P=askPic[G];")
r("for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null&&(b<0||aSum[i]>aSum[b]))b=i;\n    if(b>=0&&aProg[b]!==P.p)","for(let i=0;i<N;i++) if(palive[i]&&aProg[i]!==null&&aRg[i]===G&&(b<0||aSum[i]>aSum[b]))b=i;\n    if(b>=0&&aProg[b]!==P.p)")
r("const u=Math.min(W,H)*0.0085,","const u=Math.min(W,H)*(ASK_RG>1?0.0065:0.0085),")
r("const k=askAt.get(aKey(r,d*8)); if(k!==undefined&&!seen","const k=askAt[G].get(aKey(r,d*8)); if(k!==undefined&&!seen")
r("X.drawImage(P.c,W-P.c.width-m,H*0.125);","X.drawImage(P.c,ASK_RG>1&&G<2?m:W-P.c.width-m,ASK_RG>1&&(G&1)?H-P.c.height-H*0.06:H*0.125);")
open(sys.argv[2],'w').write(s)
