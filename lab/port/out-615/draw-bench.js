// Does a phone cell's draw cost scale with buffer pixels? Same scene in world coordinates, drawn into a world-sized buffer and into a
// device-sized one with a transform. Worker OffscreenCanvas, as sim.worker.js uses.
const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage();
  const res=await p.evaluate(async()=>{ const src=`onmessage=e=>{ const [W,H,s]=e.data; const c=new OffscreenCanvas(Math.round(W*s),Math.round(H*s)); const X=c.getContext('2d');
    const sp=new OffscreenCanvas(32,32), sx=sp.getContext('2d'); const g=sx.createRadialGradient(16,16,0,16,16,16); g.addColorStop(0,'rgba(255,255,255,1)'); g.addColorStop(1,'rgba(255,255,255,0)'); sx.fillStyle=g; sx.fillRect(0,0,32,32);
    const b1=new OffscreenCanvas(Math.max(1,c.width>>2),Math.max(1,c.height>>2)); const N=1700; const px=new Float32Array(N), py=new Float32Array(N); let seed=1; const r=()=>{ seed=(seed*16807)%2147483647; return seed/2147483647; };
    for(let i=0;i<N;i++){ px[i]=r()*W; py[i]=r()*H; }
    const frame=()=>{ X.setTransform(s,0,0,s,0,0); X.globalCompositeOperation='source-over'; X.globalAlpha=1; X.fillStyle='rgba(2,2,7,0.2)'; X.fillRect(0,0,W,H);
      X.globalCompositeOperation='lighter'; X.lineWidth=0.6; for(let q=0;q<24;q++){ X.beginPath(); for(let k=0;k<90;k++){ const i=(q*90+k)%N, j=(i+7)%N; X.moveTo(px[i],py[i]); X.quadraticCurveTo((px[i]+px[j])/2+5,(py[i]+py[j])/2-5,px[j],py[j]); } X.strokeStyle='rgba('+(q*10)+',120,200,0.1)'; X.stroke(); }
      for(let i=0;i<N;i++){ for(let k=0;k<3;k++){ const rad=3+k*4; X.globalAlpha=0.1; X.drawImage(sp,px[i]-rad,py[i]-rad,rad*2,rad*2); } px[i]+=r()-0.5; py[i]+=r()-0.5; }
      X.globalAlpha=1; X.setTransform(1,0,0,1,0,0); const c1=b1.getContext('2d'); c1.globalCompositeOperation='copy'; c1.drawImage(c,0,0,b1.width,b1.height); X.globalCompositeOperation='lighter'; X.globalAlpha=0.1; X.drawImage(b1,0,0,c.width,c.height); X.globalAlpha=1; };
    for(let f=0;f<10;f++)frame(); const t=performance.now(); for(let f=0;f<60;f++)frame(); c.getContext('2d').getImageData(0,0,1,1); postMessage({w:c.width,h:c.height,ms:(performance.now()-t)/60}); };`;
    const url=URL.createObjectURL(new Blob([src],{type:'text/javascript'})); const out=[];
    for(const s of [1,0.55,0.3,0.21]){ const w=new Worker(url); out.push(await new Promise(r=>{ w.onmessage=e=>r(Object.assign({s},e.data)); w.postMessage([644,1429,s]); })); w.terminate(); }
    return out; });
  console.log(JSON.stringify(res)); await b.close(); })();
