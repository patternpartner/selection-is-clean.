import re,sys
L=[l for l in sys.stdin if 'lines left' in l]; g=lambda p:[float(re.search(p,l).group(1)) for l in L]
print(sys.argv[1].ljust(26),'does',*[f'{x:.0f}' for x in g(r'does ([\d.]+)')],'| len',*[f'{x:.0f}' for x in g(r'length (\d+)')],'| by1%',*[f'{x:.0f}' for x in g(r'by 1%: (\d+)')],'| err x',*[f'{x:.2f}' for x in g(r'error x([\d.]+)')],'| grade tenth',*[f'{x:.0f}' for x in g(r'by a tenth (\d+)')],'| best one does',*[f'{x:.0f}' for x in g(r'hardest (\d+),')],'| mean',*[f'{x:.0f}' for x in g(r'grade: mean ([\d.]+)')],'| wrong',*[f'{x:.1f}' for x in g(r'birth ([\d.]+)')])
