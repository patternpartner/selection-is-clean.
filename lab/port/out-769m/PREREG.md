# M2 of #769's second registration, on the measuring session's machine (written 31 Dec ~00:30 UTC, before leg 1)
The engine session's text (lab/port/out-769/PREREG.md on its branch, "Second registration", M2) is taken as written:
a COPY of G's leg-47 profile (/home/user/n753/prof, 47 legs old), three 1,260 s legs alone on this box on xB.html
(sha1 e06b915d4b9b, built here with out-769/forget.py from x768.html 6ca7fa52fad0 = xA; page-check FIT, threw 0), same args as G.
Ruled on leg 3 against the mean of G's own legs 45-47 on #768 (lab/port/out-752/G/legs.txt, same host, same field-rate args):
- highest at most 0.6 x 7,294 = 4,377 MB; floor (min page memory after 240 s, legs.txt's rule) at most 0.6 x 4,370 = 2,622 MB;
- all back at every load (each leg's first slots row: restored not null for all three; fpcheck 3/3 after each close);
- nothing thrown (field-rate `threw` 0 in every sample); none under 1,000 alive at any leg's end.
My attacks, none changing a line: (1) the reference is a different run (G itself), not a concurrent arm; beside it I report the two
#770 probe closes on a copy of the same profile on the world-identical x768pf.html (highest 7,241 and 6,864 MB), which are the
nearest thing to an A arm on the copy. (2) The bars are 2.9 GB under the reference, far beyond one leg's 500 MB swing, so one leg
can carry them. (3) M2 says nothing about invention: newly mastered and new kinds are reported for the copy legs (aMast, lines2.js)
but not ruled. (4) A load that silently fails to restore would lower the memory: the "all back" line is read from `restored`, not K.
