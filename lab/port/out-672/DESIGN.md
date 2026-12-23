# #672 design: MUX at the 12-input ceiling, where #671 found cofactor reuse rarest
#668 (MUX in node at 8 inputs) was below its bar. #671: within a load, a mature 12-input field's new functions have a recorded top-input half
0.019 of the time, against ~0.6 at eight inputs in a fresh field, so a cheap cofactor join is predicted to add more at 12 than at 8.
Mature restarts of /home/user/sw601/prof, alone, 1,300 s, one run each: A today's engine (ruler on, world identical), B the same plus MUX
(seventh task op, dst = x ? dst : src, x the input at the INPUT counter). Digests: A at 12 inputs = the engine (430aae99 at 300 ticks), B differs.
- B ahead of A by > 10% on S AND on zQ (and its cofactor share above A's): register a mature set.
- Otherwise record; MUX stays removed.

## RESULT (one run each, one host, v5705): behind; MUX stays removed
A 167.2M new, deep 128.5M, 23,347 ticks; B 146.8M (0.88x), 111.4M (0.87x), 22,027 ticks (0.94x); payments 0.87x. Share of halves recorded
0.0184 -> 0.0216: the op does make cofactor joins a little commoner, and what they displace was worth more.
