import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("m=by.length; if(m<2)return false; const nu=(m+1)>>1","m=by.length; if(m<2)return false; P.by=by; const nu=(m+1)>>1")
r("function askDraw(){ if(!ASK_ON)return;","""/* #795: THE KINDS SING. bars bars from bar b0, 32 steps each, for the page to play: each of the four largest kinds is a voice and plays the three skills woven into its disc. A skill is a table, and the step counted in twos says which place of it is read: the input that matters most turns over fastest and the one that matters least
   slowest, so there is a figure that varies over bars and over an hour. Of the three the one nearest two fifths yes (or no, whichever is rarer) says when the voice sounds, and the other two which of four notes; a place that says the same as the one before holds the note. The largest kind reads a place every 4 steps, the next every 2, the third every step, the fourth every 3. Reads only; the world does not know */
function askSong(b0,bars){ if(!ASK_ON||!ASK_KIN||askPic===null||!(b0>=0))return null; const V=askPic.filter(P=>P.id>0&&P.v&&P.by!==undefined&&P.l.length===3).sort((a,b)=>b.s-a.s).slice(0,4), pc=v=>{ v-=(v>>>1)&0x55555555; v=(v&0x33333333)+((v>>>2)&0x33333333); return Math.imul((v+(v>>>4))&0x0F0F0F0F,0x01010101)>>>24; }; if(V.length===0)return null;
  return V.map((P,r)=>{ const by=P.by, m=by.length, lim=2**m, div=[4,2,1,3][r], L=P.l.map(t=>{ let c=0; for(let y=0;y<t.length;y++)c+=pc(t[y]); const f=c/(32*t.length); return {t,inv:f>0.5?1:0,d:Math.abs(Math.min(f,1-f)-0.4)}; }); let g=0; for(let q=1;q<3;q++) if(L[q].d<L[g].d)g=q; const O=[0,1,2].filter(q=>q!==g), at=(q,i)=>((L[q].t[i>>>5]>>>(i&31))&1)^L[q].inv, notes=[]; let on=null;
    for(let x=b0*32, e=x+bars*32;x<e;x++){ if(x%div!==0)continue; const n=Math.floor(x/div)%lim; let i=0; for(let q=0;q<m;q++) if((n>>q)&1)i|=1<<by[q]; if(at(g,i)===0){ on=null; continue; } const d=at(O[0],i)+2*at(O[1],i); if(on!==null&&on[1]===d&&on[2]<8)on[2]++; else notes.push(on=[x-b0*32,d,1]); } const h=kdHu.get(P.id); return {id:P.id,hue:h===undefined?0:h,share:+(P.s/Math.max(1,N)).toFixed(3),x:+((P.x||W/2)/W).toFixed(4),y:+((P.y||H/2)/H).toFixed(4),rad:+((P.w||0)/W).toFixed(4),col:h===undefined?'hsl(200,60%,60%)':kdCol(P.id,h),div,notes}; }); }
function askDraw(){ if(!ASK_ON)return;""")
r("try{collapsed=localStorage.getItem('metabCollapsed')==='1';}catch(_){}","try{const v=localStorage.getItem('metabCollapsed'); collapsed=v===null?window.innerWidth<=640:v==='1';}catch(_){} /* #795: on a phone it starts folded: open, it lay over two organisms and the river */")
open(p,'w').write(s)
