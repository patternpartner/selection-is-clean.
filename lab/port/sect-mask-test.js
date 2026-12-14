// #607: checks that the sector masks in taskNeighbour (TNB_RM, TNB_CM) cover every sector taskSect returns for a strictly signed offset,
// including the atan2 roundings at the axes. Prints bad 0 and the sectors seen per side (they should equal the masks exactly).
function taskSect(ex,ey){ const ax=Math.abs(ex), ay=Math.abs(ey), t=1e-9*(ax+ay); if(ax>t&&ay>t){ const d=ax-ay; if(d>t||-d>t) return ey<0?(ex<0?(d>0?0:1):(d>0?3:2)):(ex>0?(d>0?4:5):(d>0?7:6)); }
  return Math.floor((Math.atan2(ey,ex)+Math.PI)*4/Math.PI)&7; }
const RM=[0x1F,0xFF,0xF1], CM=[0xC7,0xFF,0x7C];
const seen=[new Set(),new Set(),new Set(),new Set()]; let bad=0, n=0;
function mag(){ const r=Math.random(); if(r<0.3) return Math.pow(10,-300+Math.random()*303); if(r<0.6) return Math.random()*1000; if(r<0.8) return Math.pow(10,-20+Math.random()*23); return Math.random()*1e-12; }
for(let k=0;k<3e7;k++){ let ex=mag()*(Math.random()<.5?-1:1), ey=mag()*(Math.random()<.5?-1:1);
  const m=Math.random(); if(m<0.05) ey=ex*(Math.random()<.5?-1:1)*(1+(Math.random()-.5)*1e-15); else if(m<0.1) ex=0; else if(m<0.15) ey=0; else if(m<0.2) ey=-0; else if(m<0.25) ex=-0;
  if(ex===0&&ey===0) continue;
  const s=taskSect(ex,ey); n++;
  const rows=ey<0?[0,1]:ey>0?[1,2]:[1], cols=ex<0?[0,1]:ex>0?[1,2]:[1];
  // a strictly-signed offset can only come from the matching side; check the side's mask
  if(ey<0&&!((RM[0]>>s)&1)){bad++; if(bad<5)console.log('ey<0',ex,ey,s);}
  if(ey>0&&!((RM[2]>>s)&1)){bad++; if(bad<5)console.log('ey>0',ex,ey,s);}
  if(ex<0&&!((CM[0]>>s)&1)){bad++; if(bad<5)console.log('ex<0',ex,ey,s);}
  if(ex>0&&!((CM[2]>>s)&1)){bad++; if(bad<5)console.log('ex>0',ex,ey,s);}
  if(ey<0)seen[0].add(s); if(ey>0)seen[1].add(s); if(ex<0)seen[2].add(s); if(ex>0)seen[3].add(s);
}
console.log('n',n,'bad',bad, seen.map(x=>[...x].sort().join('')));
