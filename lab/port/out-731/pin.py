# #731: python3 pin.py in.html out.html [NMAX PIN PAYN]   an inserted NAND may bring the input it reads with it: TASK_ASKPIN (thousandths of such insertions; 0: as before, bit for bit)
import sys
s=open(sys.argv[1]).read()
def r(x,y,n=1):
    global s; assert s.count(x)==n,(s.count(x),x[:80]); s=s.replace(x,y)
r("z=ASK_PAIR>0&&aR()<ASK_PAIR?[(x&~15)|1,(x&~15)|3]:[x];","z=ASK_PAIR>0&&aR()<ASK_PAIR?(ASK_PIN>0&&aR()<ASK_PIN?[((x>>4)&0xF0)|(((aR()*askNI)|0)<<8),(x&~15)|1,(x&~15)|3]:[(x&~15)|1,(x&~15)|3]):[x];")
r("ASK_ERR=__tk('__TASK_ASKERR',.3);","ASK_ERR=__tk('__TASK_ASKERR',.3), ASK_PIN=__tk('__TASK_ASKPIN',%s)/1000;   /* #731: TASK_ASKPIN - that share (thousandths) of inserted NANDs brings a bare input into the word it reads: once every insertion was a NAND with its OUT (#729), an input that opened was never read */"%(sys.argv[4] if len(sys.argv)>4 else '0'))
r("askPut(B+k,askBk,gr,askBm,0,askLook)","askPut(B+k,askBk,ASK_PAYN>0?askWorth(gr,askBm):gr,askBm,0,askLook)")
r("const h=askHard(); if(h>bz){","let h=askHard(); if(ASK_PAYN>1&&h>0)h=askWorth(h,askM); if(h>bz){")
r("let askBk=0, askBm=0,","""const ASK_PAYN=__tk('__TASK_ASKPAYN',0)|0; function askWorth(z,m){ return m>8?Math.max(1,Math.round(z*askZN[8]/askZN[m])):z; }   /* #731: TASK_ASKPAYN=1 - an ask of nine inputs or more pays as one of eight as far from a coin flip would: a grade is larger for a wide function by nature, and paid whole a wide skill was worth ten old ones. 2: asks are chosen by that too */
let askBk=0, askBm=0,""")
if len(sys.argv)>3: r("__tk('__TASK_ASKNMAX',8)","__tk('__TASK_ASKNMAX',%s)"%sys.argv[3])
if len(sys.argv)>5: r("__tk('__TASK_ASKPAYN',0)","__tk('__TASK_ASKPAYN',%s)"%sys.argv[5])
open(sys.argv[2],'w').write(s)
