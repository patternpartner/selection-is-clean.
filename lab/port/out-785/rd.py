import re,sys
for l in open(sys.argv[1]):
    g=lambda p:(re.search(p,l) or [0,'?'])[1]; n=[int(x) for x in g(r'NZ (\S+)').split('/')] if 'NZ' in l else [0]*4
    print(l.split('|')[0][:22].ljust(22),g(r'\| (\d+) home').rjust(5),'held',g(r'a head ([\d.]+)').rjust(7),'shut',g(r'shut ([\d.]+)').rjust(6),'does',g(r'does (\d+)').rjust(6),'top',g(r'top (\d+)').rjust(4),'len',g(r'length (\d+)').rjust(6),'core',g(r'CORE \d+ of (\d+)').rjust(6),'grade %5.1f'%(int(g(r'CORE (\d+)'))/max(1,int(g(r'CORE \d+ of (\d+)')))),'free: few-in',n[0],'quarter',n[1],'half',n[2],'noise',n[3],'emptied',g(r'emptied (\d+)'))
