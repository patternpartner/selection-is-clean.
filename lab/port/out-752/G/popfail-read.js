// #770 probe reader: lists every popfail_ key a probed engine (x768pf.html) wrote into a saved field's localStorage. Reads only.
const { chromium } = (function(){ try{ return require('playwright-core'); }catch(e){ return require('playwright'); } })();
const http=require('http');
const server=http.createServer((q,r)=>{ r.writeHead(200,{'Content-Type':'text/html'}); r.end('<!doctype html><title>p</title>'); });
(async()=>{ await new Promise(r=>server.listen(+process.env.PORT,'127.0.0.1',r));
  const ctx=await chromium.launchPersistentContext(process.env.PROFILE,{executablePath:(process.env.CHROME_PATH||'/opt/pw-browsers/chromium'),args:['--no-sandbox','--disable-dev-shm-usage']});
  const page=ctx.pages()[0]||await ctx.newPage(); await page.goto('http://127.0.0.1:'+process.env.PORT+'/probe.html');
  const out=await page.evaluate(()=>{ const o=[]; for(let i=0;i<localStorage.length;i++){ const k=localStorage.key(i); if(/^popfail_/.test(k)) o.push([k,localStorage.getItem(k)]); } return o.sort(); });
  console.log('popfail keys:',out.length); for(const [k,v] of out) console.log(k,v);
  await ctx.close(); server.close(); })().catch(e=>{ console.error(e); process.exit(1); });
