#!/usr/bin/env python3
# #759: A RING OF THE KIND'S COLOUR ROUND ITS DISC.  python3 ring.py in.html out.html
# The discs are the ablest organism of each large kind, the river its history: the ring says which band is which. Drawing only.
import sys
s=open(sys.argv[1]).read()
a="if(wide)X.drawImage(P.c,a-w/2,far?H-w-H*0.06:H*0.1); else X.drawImage(P.c,far?W-w-m:m,H*0.03+a-w/2); }"; assert s.count(a)==1
s=s.replace(a,"const x0=wide?a-w/2:far?W-w-m:m, y0=wide?(far?H-w-H*0.06:H*0.1):H*0.03+a-w/2; X.drawImage(P.c,x0,y0); const u=kdHu.get(P.id); if(u!==undefined){ X.globalAlpha=0.95; X.strokeStyle=kdCol(P.id,u); X.lineWidth=Math.max(1.5,w*0.022); X.beginPath(); X.arc(x0+w/2,y0+w/2,w/2+X.lineWidth*0.4,0,6.2832); X.stroke(); } }")
a="const d=kdOd[o], u=kdHu.get(d); g.fillStyle='hsl('+u+','+(50+(d*7)%25)+'%,'+(40+(d*11)%30)+'%)'; g.fill();"; assert s.count(a)==1
s=s.replace(a,"const d=kdOd[o]; g.fillStyle=kdCol(d,kdHu.get(d)); g.fill();")
a="let kdPic=null, kdPicN=-1;"; assert s.count(a)==1
s=s.replace(a,"function kdCol(d,u){ return 'hsl('+u+','+(50+(d*7)%25)+'%,'+(40+(d*11)%30)+'%)'; }   /* #759: the river's bands and the ring round a kind's disc */ "+a)
open(sys.argv[2],'w').write(s)
