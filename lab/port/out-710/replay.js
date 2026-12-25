// #710: run a saved universe on and watch its circuits.   F=save.json INDEX=x.html TICKS=.. EVERY=.. node replay.js
const fs=require('fs'),path=require('path'),ROOT=path.join(__dirname,'..','..','..');
const H=require(path.join(ROOT,'harness-env.js')); H.applyKnobs(globalThis); H(globalThis); const r=JSON.parse(fs.readFileSync(process.env.F,'utf8')); globalThis.localStorage={getItem:k=>k==='selection_genome'?r.g:null,setItem(){},removeItem(){},key:()=>null,length:0};
const code=fs.readFileSync(process.env.INDEX,'utf8').match(/<script>([\s\S]*)<\/script>/)[1]; const Module=require('module'), m=new Module('/tmp/rp.js'); m.filename='/tmp/rp.js'; m.paths=Module._nodeModulePaths('/tmp');
m._compile(code+`
;globalThis.__T=function(p,g,T,E){ __popGenomeStr=g; const n=decodePopulation(p); let errs=0, z0=0; console.log('restored',n); for(let t=0;t<=T;t++){ if(t%E===0){ let a=0,G=0,z=0,nul=0,S=0,bad=0,best=0; for(let i=0;i<N;i++) if(palive[i]){ a++; G+=aGen[i]; if(aGen[i]<20)z++; if(aProg[i]===null)nul++; S+=aN[i]; if(!(aSum[i]>=0))bad++; if(aSum[i]>best)best=aSum[i]; } console.log(JSON.stringify({t,alive:a,gen:+(G/a).toFixed(1),young:z,nul,held:+(S/a).toFixed(2),bad,best,mast:askN,errs,births:repBirths})); }
    globalThis.__detMs+=5; try{loop();}catch(e){ if(errs++<3)console.log(String(e&&e.stack||e).slice(0,300)); } } };`.replace('repBirths','0'),'/tmp/rp.js');
globalThis.__T(r.p,r.g,+(process.env.TICKS||2000),+(process.env.EVERY||250)); process.exit(0);
