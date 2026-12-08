// #556: when a leg is cut (OOM, container restart) and rerun from the chain, its samples appear twice with the same leg number.
// Keep, for each leg, only its LAST run (from the last sample whose t equals that leg's first t onward).   node dedupe-legs.js in out
const fs=require('fs'),[,,inp,out]=process.argv,L=fs.readFileSync(inp,'utf8').trim().split('\n').map(l=>{try{return JSON.parse(l)}catch(e){return null}}).filter(r=>r&&r.leg!==undefined);
const first={};for(const r of L)if(first[r.leg]===undefined)first[r.leg]=r.t;const start={};L.forEach((r,i)=>{if(r.t===first[r.leg])start[r.leg]=i;});
const keep=L.filter((r,i)=>i>=start[r.leg]);fs.writeFileSync(out,keep.map(r=>JSON.stringify(r)).join('\n')+'\n');console.log(L.length,'->',keep.length);
