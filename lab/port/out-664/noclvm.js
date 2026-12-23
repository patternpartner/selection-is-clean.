// #664: does the cluster VM change today's computing world? ARM=on|off SEED= TICKS= TASKS=1 node lab/port/out-664/noclvm.js (digest as digest.js, plus counts)
const fs=require('fs'), path=require('path'); const ROOT=path.join(__dirname,'..','..','..');
let src=fs.readFileSync(path.join(ROOT,'lab','port','digest.js'),'utf8');
if(process.env.ARM==='off'){ const a="m._compile(code+"; if(src.split(a).length!==2)throw new Error('marker'); src=src.replace(a,"const code2=code.replace('function executeClusterVM(i,j,sim,d){','function executeClusterVM(i,j,sim,d){ return;'); if(!code2.includes('executeClusterVM(i,j,sim,d){ return;'))throw new Error('patch'); m._compile(code2+"); }
const m2=new (require('module'))(path.join(ROOT,'lab','port','digest.js')); m2.filename=path.join(ROOT,'lab','port','digest.js'); m2.paths=require('module')._nodeModulePaths(path.join(ROOT,'lab','port')); m2._compile(src,m2.filename);
