# #910: TASK_ASKEVEN=1 - asks are built from every established kind alike and not from every creature alike.   python3 patch.py OLD NEW
import sys
s=open(sys.argv[1]).read(); a="const p=aProg[L[(aR()*L.length)|0]]; if(p===null||p.length<1)continue;"; assert s.count(a)==1
s=s.replace(a,"let i=L[(aR()*L.length)|0]; if(ASK_EVEN&&kdN>0)for(let t=0;t<60&&aR()*(kdS[aKd[i]]||1)>=ASK_MIN*L.length;t++)i=L[(aR()*L.length)|0]; const p=aProg[i]; if(p===null||p.length<1)continue;")
b="function askFill(L){"; assert s.count(b)==1
s=s.replace(b,"/* #910: an ask is built from what a living creature nearly does, and a creature was drawn from all: the larger a kind, the more of the asks were its own, which outweighed the shared pay that favours the rare. Now every kind of ASK_MIN of the living or more gives as many as any other (a smaller one by its size) */\nconst ASK_EVEN=ASK_ON&&__tk('__TASK_ASKKIN',1)>0&&__tk('__TASK_ASKEVEN',0)>0; "+b)
open(sys.argv[2],'w').write(s)
