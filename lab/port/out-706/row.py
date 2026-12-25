import re,sys
L=[l for l in sys.stdin if 'lines left' in l]; g=lambda p,t=float:[t(re.search(p,l).group(1)) for l in L]
print(sys.argv[1].ljust(24),'does',*[f'{x:.0f}' for x in g(r'does ([\d.]+)')],'| lines',*[f'{x:.1f}' for x in g(r'lines left ([\d.]+)')],'| 2nd %',*[f'{x/17:.0f}' for x in g(r'largest \d+ (\d+)')],'| alone(min)',*[str(min(map(int,re.search(r'alone (\d+) (\d+)',l).groups()))) for l in L],'| by1%',*[f'{x:.0f}' for x in g(r'by 1%: (\d+)')])
