#!/usr/bin/env python3
"""Out of the Noise - the evolution behind the song. Real genetic algorithms, run once, recorded generation by generation.

PHASE A (the hidden target): five populations of 60 - drum patterns, a bassline, a chord progression, a riff, and a voice (eight
syllables, each an onset, a vowel, a coda and a pitch) - each with a PURITY gene (0 is noise, 10 is a clean instrument). Fitness is
how much of a genome matches a target I wrote and hid: the chorus of the song. Tournament selection, uniform crossover, mutation,
two elites. This is Dawkins' weasel, played: the target is mine, the path to it is selection's.
PHASE B (the target deleted): one population of riffs, started from the found hook. Fitness is now "sounds like a hook" (chord
tones on the strong beats, mostly steps, one peak, a repeated rhythm, a home ending) times NOVELTY (how far it is from the hook I
wrote). Whatever it ends on is the last chorus's melody. I did not write it.
Everything is seeded, so the song is reproducible. Writes out/noise/evolution.json.
"""
import os, json
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'out', 'noise')

POP = 60; PURE = 10                                     # purity levels 0..10
P = [67, 69, 71, 72, 74, 76, 77, 79, 81]                # G4..A5, A minor / C major
REST, HOLD = 0, 1                                        # riff symbols; 2.. are P
ri = lambda m: 2 + P.index(m)
ONS = ['', 'b', 'd', 'f', 'g', 'h', 'k', 'l', 'm', 'n', 'p', 's', 't', 'v', 'w', 'z', 'ð', 'ʃ', 'ɹ']
VOW = ['ɑ', 'æ', 'ɛ', 'ɪ', 'i', 'u', 'ʊ', 'ʌ', 'ə', 'O', 'A', 'I', 'W', 'Y']
COD = ['', 't', 'd', 'n', 'm', 's', 'z', 'v', 'k', 'nd', 'ŋ', 'l']

# ---- the hidden targets (the chorus)
KICK = [1 if s % 4 == 0 else 0 for s in range(16)]
CLAP = [1 if s in (4, 12) else 0 for s in range(16)]
HAT = [1 if s % 4 == 2 else 0 for s in range(16)]
T_DRUMS = KICK + CLAP + HAT
T_BASS = [1 if s == 0 else (3 if s % 4 == 2 else 0) for s in range(16)]   # 0 rest, 1 root, 2 fifth, 3 octave
T_CHORDS = [5, 3, 0, 4]                                  # Am F C G (degrees of C major)
T_RIFF = [ri(72), HOLD, ri(72), ri(71), ri(76), HOLD, ri(74), ri(72),
          ri(69), HOLD, ri(72), ri(71), ri(69), ri(67), ri(69), REST]
LINE1 = [('', 'W', 't', 72), ('', 'ʌ', 'v', 72), ('ð', 'ə', '', 71), ('n', 'Y', 'z', 76)]     # out of the NOISE
LINE2 = [('', 'I', '', 67), ('f', 'W', 'nd', 72), ('m', 'I', '', 74), ('v', 'Y', 's', 76)]   # I found my VOICE
T_VOICE = [g for o, v, c, m in LINE1 + LINE2 for g in (ONS.index(o), VOW.index(v), COD.index(c), P.index(m))]
VSIZES = [len(ONS), len(VOW), len(COD), len(P)] * 8
WORDS = ['out', 'of', 'the', 'noise', 'I', 'found', 'my', 'voice']
STRESS = [{0, 3}, {1, 3}]

LAYERS = {   # name: (target, sizes)
    'drums': (T_DRUMS, [2] * 48),
    'bass': (T_BASS, [4] * 16),
    'chords': (T_CHORDS, [7] * 4),
    'riff': (T_RIFF, [11] * 16),
    'voice': (T_VOICE, VSIZES),
}
SEEDS = {'drums': 11, 'bass': 12, 'chords': 13, 'riff': 14, 'voice': 15}


def evolve(target, sizes, seed, rate_k=1.0):
    """weasel with a purity gene at the end; returns per-generation best genome, best fitness, and the population's fitnesses"""
    rng = np.random.default_rng(seed)
    target = np.array(list(target) + [PURE]); sizes = np.array(list(sizes) + [PURE + 1]); L = len(target)
    wp = max(2.0, 0.15 * (L - 1))                       # the purity gene weighs like 15% of the genome
    Pp = rng.integers(0, sizes, size=(POP, L)); Pp[:, -1] = 0
    def fit(X):
        m = (X[:, :-1] == target[:-1]).sum(1) + wp * X[:, -1] / PURE
        return m / (L - 1 + wp)
    hist = []
    for g in range(2000):
        f = fit(Pp); o = np.argsort(-f, kind='stable')
        hist.append({'best': Pp[o[0]].tolist(), 'fit': float(f[o[0]]), 'pop': np.round(f[o], 3).tolist()})
        if f[o[0]] >= 1 - 1e-12:
            break
        new = [Pp[o[0]].copy(), Pp[o[1]].copy()]
        rate = rate_k / L
        while len(new) < POP:
            a = rng.integers(0, POP, 3); a = a[np.argmax(f[a])]
            b = rng.integers(0, POP, 3); b = b[np.argmax(f[b])]
            ch = np.where(rng.random(L) < 0.5, Pp[a], Pp[b])
            mu = rng.random(L - 1) < rate
            ch[:-1] = np.where(mu, rng.integers(0, sizes[:-1]), ch[:-1])
            if rng.random() < 0.35:
                ch[-1] = np.clip(ch[-1] + rng.choice([-1, 1, 1]), 0, PURE)
            new.append(ch)
        Pp = np.array(new)
    return hist


# ---- phase B: a hook nobody wrote
CH_A = {69, 72, 76, 81}                                   # A minor's chord tones in range (A C E)
CH_F = {69, 72, 77, 65}                                   # F major's (F A C)
TONIC = {69, 72, 76, 81}


def notes_of(M):
    """[(slot, len, midi)] of a riff genome"""
    out = []
    for s, x in enumerate(M):
        if x >= 2:
            out.append([s, 1, P[x - 2]])
        elif x == HOLD and out and out[-1][0] + out[-1][1] == s:
            out[-1][1] += 1
    return out


def music(M):
    """0..1: does this sound like a hook (my rules for one, stated)"""
    n = notes_of(M); sc = 0.0; tot = 0.0
    on = {s: m for s, l, m in n}
    for s in (0, 4, 8, 12):                               # chord tones on the strong eighths
        tot += 1; ch = CH_A if s < 8 else CH_F
        held = [m for s0, l, m in n if s0 <= s < s0 + l]
        sc += 1.0 if (held and held[0] in ch) else 0.0
    tot += 1; sc += 1.0 if (len(n) and 7 <= len(n) <= 12) else 0.0          # busy enough, not a machine gun
    ivs = [abs(P.index(b[2]) - P.index(a[2])) for a, b in zip(n, n[1:])]
    if ivs:                                                # mostly steps, no big leaps, at least one leap of a third
        tot += 2; sc += sum(i <= 2 for i in ivs) / len(ivs) + (1.0 if max(ivs) <= 4 and max(ivs) >= 2 else 0.0)
    if n:
        top = max(m for s, l, m in n)
        tot += 1; sc += 1.0 if [m for s, l, m in n].count(top) == 1 and [s for s, l, m in n if m == top][0] in (0, 2, 4, 6, 8) else 0.0
        tot += 1; sc += 1.0 if n[-1][2] in TONIC else 0.0
        tot += 1; sc += 1.0 if (max(P.index(m) for s, l, m in n) - min(P.index(m) for s, l, m in n)) <= 6 else 0.0
    r1 = [1 if (M[s] >= 2) else 0 for s in range(8)]; r2 = [1 if (M[s] >= 2) else 0 for s in range(8, 16)]
    tot += 1; sc += sum(a == b for a, b in zip(r1, r2)) / 8        # the second bar repeats the first's rhythm
    tot += 1; sc += 1.0 if M[0] >= 2 else 0.0                       # the hook starts on the one
    hold_after_rest = sum(1 for a, b in zip(M, M[1:]) if a == REST and b == HOLD) + (1 if M[0] == HOLD else 0)
    return max(0.0, sc / tot - 0.1 * hold_after_rest)


def novelty(M):
    return min(1.0, sum(a != b for a, b in zip(M, T_RIFF)) / 9)


def search(seed=21, gens=90):
    rng = np.random.default_rng(seed); L = 16
    Pp = np.array([T_RIFF] * POP)
    Pp[2:] = np.where(rng.random((POP - 2, L)) < 0.08, rng.integers(0, 11, (POP - 2, L)), Pp[2:])
    hist = []
    for g in range(gens + 1):
        mus = np.array([music(list(x)) for x in Pp]); nov = np.array([novelty(list(x)) for x in Pp])
        f = mus * (0.35 + 0.65 * nov); o = np.argsort(-f, kind='stable')
        hist.append({'best': Pp[o[0]].tolist(), 'fit': float(f[o[0]]), 'music': float(mus[o[0]]), 'novel': float(nov[o[0]]),
                     'pop': np.round(f[o], 3).tolist()})
        new = [Pp[o[0]].copy(), Pp[o[1]].copy()]
        while len(new) < POP:
            a = rng.integers(0, POP, 3); a = a[np.argmax(f[a])]
            b = rng.integers(0, POP, 3); b = b[np.argmax(f[b])]
            cut = rng.integers(1, L); ch = np.concatenate([Pp[a][:cut], Pp[b][cut:]])
            mu = rng.random(L) < 1.5 / L
            ch = np.where(mu, rng.integers(0, 11, L), ch)
            new.append(ch)
        Pp = np.array(new)
    return hist


def main():
    os.makedirs(OUT, exist_ok=True)
    E = {}
    for name, (tgt, sizes) in LAYERS.items():
        h = evolve(tgt, sizes, SEEDS[name])
        E[name] = h
        print(f'{name:7s} converged at generation {len(h) - 1:4d}  (gen 0 fitness {h[0]["fit"]:.2f})')
    B = search()
    E['search'] = B
    print('phase B: final', notes_of(B[-1]['best']), 'music', round(B[-1]['music'], 3), 'novelty', round(B[-1]['novel'], 3))
    print('target  music', round(music(T_RIFF), 3))
    for g in (0, 15, 30, 45, 60, 75, 90):
        print('  gen', g, B[g]['best'], round(B[g]['music'], 2), round(B[g]['novel'], 2))
    json.dump(E, open(f'{OUT}/evolution.json', 'w'))


if __name__ == '__main__':
    main()
