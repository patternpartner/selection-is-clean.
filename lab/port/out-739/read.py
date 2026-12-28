import glob,re,sys
for H in ('.5','0'):
    n=c=0
    for f in sorted(glob.glob('lab/port/out-739/p/h'+H+'-*.txt')):
        t=open(f).read()
        if t.count('other line')<2: continue
        L=re.findall(r'line (\d) length ([\d ]+)\n  strangers ([\d. ]+)\n  the other line\'s tenths 4-6 ([\d. ]+)',t)
        for k,l,s,o in L:
            l,s,o=[list(map(float,x.split())) for x in (l,s,o)]; m=lambda v:sum(v)/len(v); S,M,O=m(s[7:]),m(s[3:6]),m(o[7:]); ok=S>=.65 and S>=M+.02 and O>=.53; n+=1; c+=ok
            print(f.split('/')[-1],'line',k,'strangers mid %.3f late %.3f | other line late %.3f | length %d'%(M,S,O,l[-1]),'CLIMBS' if ok else '-')
    print('HOF',H,':',c,'of',n,'lines climb')
