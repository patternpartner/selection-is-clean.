// how many different pictures a second each quarter of a phone field shows (the browser's own screencast):  ENGINE= WORKER= PROFILE= WARM=45 SECS=20 OUT=dir ... node fps.js   (inside own-net.py, like shots.js); then fps.py DIR
const fs=require('fs'); let s=fs.readFileSync(__dirname+'/../shots.js','utf8'); s=s.slice(s.indexOf('const {chromium}'));
s=s.replace(/for\(const T of process\.env\.AT[\s\S]*?\} await c\.close\(\)/,`await p.waitForTimeout(+(process.env.WARM||45)*1000); fs.mkdirSync(process.env.OUT,{recursive:true}); let n=0; const q=await c.newCDPSession(p);
 q.on('Page.screencastFrame',e=>{ fs.writeFileSync(process.env.OUT+'/'+String(n++).padStart(4,'0')+'_'+Math.round(e.metadata.timestamp*1000)+'.png',Buffer.from(e.data,'base64')); q.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{}); });
 await q.send('Page.startScreencast',{format:'png',everyNthFrame:1}); await p.waitForTimeout(+(process.env.SECS||20)*1000); await q.send('Page.stopScreencast'); console.log(n,'frames'); await c.close()`);
module._compile(s,__dirname+'/../shots.js');
