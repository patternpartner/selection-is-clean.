# #790: python3 patch.py engine.html out.html
import sys
s=open(sys.argv[1]).read(); k=open('lab/port/out-790/k1.html').read()
def r(a,b,n=1):
    global k; assert k.count(a)==n,(k.count(a),a[:90]); k=k.replace(a,b)
r("  { const d=s.id.data; let n=0;\n","""  { const d=s.id.data; let n=0, gm=0; if(kin&&tGZ!==null){ for(let i=0;i<FIELD_W*FIELD_H;i++){ const z=tGZ[i]; if(z>0){ const k0=z>GROUND_DEEP?1:z/GROUND_DEEP; gm+=k0*k0; } } gm/=FIELD_W*FIELD_H; }   /* #790: in a grown world every place is deep and all of them glowed: a brown veil over everything. What is deeper than the ground is on average glows */
""")
r("k=k0*k0*GROUND_GLOW; r+=255*k;","k=Math.max(0,k0*k0-gm)*GROUND_GLOW; r+=255*k;")
r("const ta=Math.min(0.34,0.26*dens+0.08)*thin;","const ta=Math.min(0.34,0.26*dens+0.08)*thin*(kin?0.6:1);")
r("kdC.set(h,c=[f(0),f(8),f(4)]);","c=[f(0),f(8),f(4)]; c.push('rgb('+c+')'); kdC.set(h,c);")
r("`rgb(${c[0]},${c[1]},${c[2]})`; X.fillRect","c[3]; X.fillRect")
open(sys.argv[2],'w').write(k)
