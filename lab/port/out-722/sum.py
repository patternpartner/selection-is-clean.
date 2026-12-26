import re,collections,sys
D=collections.defaultdict(list)
for l in open(sys.argv[1]):
    k=l.split('|')[0].split(' ',1)[1].strip(); t=l.split('|')[1].split()[0]; g=lambda p:float((re.search(p,l) or [0,'nan'])[1])
    D[t.rjust(5),k].append((g(r'home ([\d.]+)'),g(r'home [\d.]+ away ([\d.]+)'),g(r'length (\d+)'),g(r'by 43: (\d+)'),g(r'by 43: \d+ \((\d+)'),g(r'mastered ever (\d+)'),g(r'hardest by 43 (\d+)'),g(r'FREE \d+ above2 (\d+)'),g(r'above2 \d+ grade (\d+)'),100*g(r'BIRTHS up ([\d.]+)'),g(r'up [\d.]+ by ([\d.]+)'),100*g(r'down ([\d.]+)'),g(r'down [\d.]+ by ([\d.]+)'),g(r'STRUCT (\d+)'),*[g(r'SPAN'+r' \d+'*q+r' (\d+)') for q in range(6)]))
for k in sorted(D): v=D[k]; print(k[0],k[1].ljust(34),len(v),'held %.1f away %.1f len %.0f things %.0f grade %.0f mastered ever %.0f hardest %.0f | free above2 %.0f grade %.0f | births up %.2f%% by %.2f down %.0f%% by %.1f | STRUCT %.0f needs 3-8 inputs %.0f %.0f %.0f %.0f %.0f %.0f'%tuple(sum(x[i] for x in v)/len(v) for i in range(20)))
