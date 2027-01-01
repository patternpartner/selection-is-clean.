# #791: python3 patch.py engine.html out.html   (sim.worker.js is edited by hand: api.finish, handle)
import sys
s=open(sys.argv[1]).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("  bc.onmessage=function(ev){handleNetworkMessage(ev.data)};","  bc.onmessage=function(ev){ if(__tickG!==null){ __bcQ.push(ev.data); return; } handleNetworkMessage(ev.data); };   /* #791: what comes in the middle of a tick is heard at its end, as it always was */")
r("function executeSoloVM0(){\n  for(let i=0;i<N;i++){\n","function executeSoloVM0(from,until){   /* #791: from creature `from` on, and with until>0 no later than that moment; returns where it stopped */\n  for(let i=from|0;i<N;i++){\n    if(until>0&&(i&7)===0&&i>from&&performance.now()>=until)return i;\n")
r("""                                          // the same honesty op227/op231 already use in solo context.
    }finally{genome=_selfG;}
  }
}""","""                                          // the same honesty op227/op231 already use in solo context.
    }finally{genome=_selfG;}
  }
  return N;
}""")
r("  executeSoloVM();\n\n  networkBroadcast();","""  if(!flowWanted())executeSoloVM(); else { const t0=performance.now(); let at=0; try{ while((at=executeSoloVM0(at,performance.now()+flowGap))<N){ flowDraw(); lastLoopTime=performance.now(); yield; } }finally{ if(REPL_RANK)replRankPass(); } }

  networkBroadcast();""")
s=s.replace("const t0=performance.now(); let at=0; try{ while((at=","let at=0, t1=performance.now(), ms=0; try{ while((at=",1)
r("function loop(){\n","""/* #791: WORDS ON THEIR WAY. A grown universe ticks once or twice a second and is drawn every fourth tick, so what a viewer had was a still. Creatures hardly move (0.4 of a unit a tick); what moves is what they say: novelty here is creatures hearing each other (#673).
   So a spark runs down every thread from who said it to who heard it, in the thread's colour, several times a second, WHILE the universe works. A worker's picture is shown only when the worker lets go, so the long pass over the creatures' own programs lets go between two creatures (flowGap ms apart) and goes on.
   Only where creatures carry circuits (the phone's universes and three of the cube's): a kept picture is 3.7 MB. The world is the one it would have been: nothing else of this universe runs in between (a message finishes the tick first: loopFinish; the wire is kept for its end), and where nothing is drawn (node, a dark universe, a hidden page) a tick is never cut. ART_FLOW=0: as before */
const ART_FLOW=(__tk('__ART_FLOW',1)|0)!==0; let __tickG=null, __sliceOff=false, flowGap=70, flowB=null, flowN=0, flowL=null, flowCost=3; const __bcQ=[];
function flowWanted(){ return ART_FLOW&&!__sliceOff&&flowN>0&&flowB!==null&&!DARK&&tabVisible&&TURBO===1&&soloMs>150&&!__schedHalted()&&!(typeof __inst!=='undefined'&&__inst&&__inst.ph); }
/* after a whole picture: keep it, and where each thread runs in it; a thread under a disc or the river is left out */
function flowSnap(){ if(!ART_FLOW||!ASK_ON||soloMs<=150){ flowN=0; return; } if(flowB===null||flowB.width!==c.width||flowB.height!==c.height)flowB=__artCanvas(c.width,c.height); const g=flowB.getContext('2d'); g.globalCompositeOperation='copy'; g.drawImage(c,0,0);
  if(flowL===null)flowL=new Float32Array(CAP*5); let n=0; const D=ASK_ON?askPic.filter(P=>P.w>0&&P.c!==null):[], foot=ASK_ON&&ASK_KIN?H*0.94:H, v=__vz, vx=v===1?0:__vx, vy=v===1?0:__vy, hid=(x,y)=>{ if(y>foot)return true; for(const P of D){ const dx=x-P.x, dy=y-P.y; if(dx*dx+dy*dy<P.w*P.w)return true; } return false; };
  for(let i=0;i<N;i++){ if(!palive[i]||tRE[i]!==tEpoch)continue; const ax=(tRx[i]-vx)*v, ay=(tRy[i]-vy)*v, bx=(px[i]-vx)*v, by=(py[i]-vy)*v, ex=ax-bx, ey=ay-by, d=Math.sqrt(ex*ex+ey*ey); if(d<4||d>CELL*2*v||hid(ax,ay)||hid(bx,by))continue; const T=tRT[i], o=n*5; flowL[o]=ax; flowL[o+1]=ay; flowL[o+2]=bx; flowL[o+3]=by; flowL[o+4]=T>=0?((Math.imul(T,2654435761)>>>0)%24):24; n++; } flowN=n; }
function flowDraw(){ const t0=performance.now(); X.globalCompositeOperation='copy'; X.globalAlpha=1; X.drawImage(flowB,0,0); X.globalCompositeOperation='lighter'; const go=t0*0.05, z=1.5;
  for(let b=0;b<=24;b++){ let any=false; X.beginPath(); for(let k=0;k<flowN;k++){ const o=k*5; if(flowL[o+4]!==b)continue; const x0=flowL[o], y0=flowL[o+1], ex=flowL[o+2]-x0, ey=flowL[o+3]-y0, d=Math.sqrt(ex*ex+ey*ey), at=(go+k*61.8)%(d+90); if(at>d+6)continue;
      for(let q=0;q<3;q++){ const f=(at-q*3)/d; if(f<0||f>1)continue; const w=z-q*0.4; X.rect(x0+ex*f-w,y0+ey*f-w,2*w,2*w); } any=true; } if(any){ X.fillStyle=b<24?'hsla('+(b*15)+',90%,72%,0.85)':'rgba(190,190,190,0.5)'; X.fill(); } }
  X.globalCompositeOperation='source-over'; flowCost+=(performance.now()-t0-flowCost)*0.1; flowGap=Math.max(70,flowCost*14); }
function flowBack(){ if(flowN>0&&flowB!==null&&flowB.width===c.width&&flowB.height===c.height){ X.globalCompositeOperation='copy'; X.globalAlpha=1; X.drawImage(flowB,0,0); X.globalCompositeOperation='source-over'; } }
function loop(){ if(__tickG!==null){ loopFinish(); return; } const g=loopG(); if(g.next().done)return; __tickG=g; __schedKeep(setTimeout(__tickStep,0),false); }
function __tickStep(){ const g=__tickG; if(g===null)return; if(g.next().done)__tickEnd(); else __schedKeep(setTimeout(__tickStep,0),false); }
function __tickEnd(){ __tickG=null; while(__bcQ.length>0)handleNetworkMessage(__bcQ.shift()); }
/* the rest of a tick at once: for whoever needs the universe between two ticks */
function loopFinish(){ const g=__tickG; if(g===null)return; __sliceOff=true; try{ while(!g.next().done); }finally{ __sliceOff=false; __tickEnd(); } }
let soloMs=0;
function* loopG(){
""")
r("while((at=executeSoloVM0(at,performance.now()+flowGap))<N){","while((at=executeSoloVM0(at,__sliceOff?0:t1+flowGap))<N){ ms+=performance.now()-t1;")
r(" yield; } }finally{"," yield; t1=performance.now(); } soloMs=ms+performance.now()-t1; }finally{")
r("  lastLoopTime=performance.now();\n  try{\n  const frameStart=lastLoopTime;","  lastLoopTime=performance.now();\n  try{\n  const frameStart=lastLoopTime;")
r("  if(!flowWanted())executeSoloVM(); else {","  if(!flowWanted()){ const t0=performance.now(); executeSoloVM(); soloMs=performance.now()-t0; } else {")
r("if(__artWanted()){ try{ renderArt(); }catch(e)","if(__artWanted()){ try{ flowBack(); renderArt(); flowSnap(); }catch(e)")
r("x0=wide?a-w/2:far?W-w-m:m, y0=wide?(far?H-w-H*0.06:H*0.1):H*0.03+a-w/2; X.drawImage(P.c,x0,y0);","x0=wide?a-w/2:far?W-w-m:m, y0=wide?(far?H-w-H*0.06:H*0.1):H*0.03+a-w/2; X.drawImage(P.c,x0,y0); P.x=x0+w/2; P.y=y0+w/2; P.w=w*0.53;")
open(sys.argv[2],'w').write(s)
