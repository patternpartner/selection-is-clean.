// Every universe's record {genome, population} out of a saved field profile, as plain JSON files. Point it at a COPY.
//   PROFILE=dir PORT=8971 OUT=/path/prefix unshare -n python3 lab/port/own-net.py node lab/port/out-681/extract.js   -> prefix-<slot>.json
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })(); const http=require('http'), fs=require('fs');
const server=http.createServer((q,r)=>{ r.writeHead(200,{'Content-Type':'text/html'}); r.end('<!doctype html><title>p</title>'); });
(async()=>{ await new Promise(r=>server.listen(+process.env.PORT,'127.0.0.1',r));
  const ctx=await chromium.launchPersistentContext(process.env.PROFILE,{executablePath:'/opt/pw-browsers/chromium',args:['--no-sandbox','--disable-dev-shm-usage']});
  const page=ctx.pages()[0]||await ctx.newPage(); await page.goto('http://127.0.0.1:'+process.env.PORT+'/probe.html');
  const keys=await page.evaluate(async()=>{ const db=await new Promise((s,j)=>{ const r=indexedDB.open('selection_pop',1); r.onsuccess=()=>s(r.result); r.onerror=()=>j(r.error); }); window.__db=db;
    return await new Promise(s=>{ const q=db.transaction('pop','readonly').objectStore('pop').getAllKeys(); q.onsuccess=()=>s(q.result); }); });
  for(const k of keys){ const r=await page.evaluate(async k=>{ const v=await new Promise(s=>{ const q=window.__db.transaction('pop','readonly').objectStore('pop').get(k); q.onsuccess=()=>s(q.result); });
      const g=(v&&typeof v==='object'&&!(v instanceof Blob)&&typeof v.g==='string')?v.g:null, b=g!==null?v.b:v; let t=b instanceof Blob?await new Response(b.stream().pipeThrough(new DecompressionStream('gzip'))).text():String(b||'');
      const P=JSON.parse(t); return {g:g!==null?g:localStorage.getItem(k==='pop_genome'?'selection_genome':'selection_'+k.replace(/^pop_/,'')),p:JSON.stringify(P)}; },k);
    const P=JSON.parse(r.p); fs.writeFileSync(process.env.OUT+'-'+k.replace(/^pop_/,'')+'.json',JSON.stringify(r)); console.log(k,'ticks',P.ticks,'creatures',P.rows.length,'inputs',P.world&&P.world.open&&P.world.open.n,'bytes',r.p.length); }
  await ctx.close(); server.close(); })().catch(e=>{ console.error(e); process.exit(1); });
