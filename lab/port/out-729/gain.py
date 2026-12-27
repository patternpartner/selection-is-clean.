import re,sys
for n in sys.argv[1:]:
    for u in ('u0','collective'):
        t=open('/home/user/s729/%s-%s.log'%(n,u)).read(); h=[float(m) for m in re.findall(r'"aHeld":([\d.]+)',t)]; g=[float(m) for m in re.findall(r'"aLev":([\d.]+)',t)]; l=[float(m) for m in re.findall(r'"aLen":([\d.]+)',t)]
        print('%-6s %-10s held'%(n,u),*[round(x) for x in h],' grade',*[round(x) for x in g],' len',round(l[-1]))
