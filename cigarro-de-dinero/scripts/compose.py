#!/usr/bin/env python3
"""Cigarro de Dinero | Cartyx. A looping scene.

Latin jazz in F major: a bossa nova at heart, with congas and hand percussion
all the way through, a strong piano carrying the theme and a nylon-string
guitar played the flamenco way (thumb-and-finger batida, rasgueado strums and
fast picado runs). Two sections lean toward 1970s British art rock: a swung
blues in 7/4 with a tenor sax, and a driving D minor groove with a chromatic
line falling through its chords. Every melody and riff here is original.

132 BPM. Bars 1-20 and 33-64 are in 4/4, bars 21-32 in 7/4: 64 bars, about
2:13. Bar 64 leads straight back to bar 1.

Run:  python3 cigarro-de-dinero/scripts/compose.py
Writes MIDI/Cigarro de Dinero.mid (all parts) and MIDI/Parts/ (one file per
part). Neither sets volume, pan or reverb, so Logic's faders stay where you
put them. Balance is carried by CC11 (expression) and velocity instead.

Times are in beats (quarter notes). C4 = MIDI 60. The three percussion parts
are on channel 10: Drums in the General MIDI map, Congas and Hand Percussion
mapped for Logic's Latin percussion kit.

Form:
  1-4    Intro       Congas, shaker, bass and guitar batida on F
  5-20   Theme       The piano sings the bossa theme
  21-32  Blues       Swung F blues in 7/4; the tenor sax takes the tune
  33-40  Groove      Straight D minor drive, chromatic chords, guitar melody
  41-56  Solo        Flamenco guitar solo over the theme's chords
  57-64  Theme       Second half of the theme, turning back to bar 1
"""
import itertools
import math
import os
import random
import struct

PPQ = 480
BPM = 132
TITLE = "Cigarro de Dinero"
HERE = os.path.dirname(os.path.abspath(__file__))
MIDI_DIR = os.path.join(HERE, "..", "MIDI")
OUT = os.path.join(MIDI_DIR, TITLE + ".mid")

STEP = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
        "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10,
        "B": 11}


def P(name):
    return STEP[name[:-1]] + 12 * (int(name[-1]) + 1)


# ---------------------------------------------------------------- meter
METER = [4] * 20 + [7] * 12 + [4] * 32
BAR_START = [0]
for m in METER:
    BAR_START.append(BAR_START[-1] + m)
END = BAR_START[-1]


def bar(n):
    """Start beat of bar n (1-based). bar(65) is the end."""
    return BAR_START[n - 1]


BLUES = (bar(21), bar(33))
GROOVE = (bar(33), bar(41))

# ---------------------------------------------------------------- harmony
# name: (root pitch class, voicing pitch classes, shell = 3rd and 7th)
CHORD = {
    "Fmaj9": (5, [9, 0, 4, 7], [9, 4]),
    "F6/9": (5, [9, 2, 7, 0], [9, 2]),
    "F13": (5, [9, 3, 7, 2], [9, 3]),
    "Gm9": (7, [10, 2, 5, 9], [10, 5]),
    "Gm7": (7, [10, 2, 5, 7], [10, 5]),
    "C13": (0, [10, 2, 4, 9], [4, 10]),
    "C7b9": (0, [4, 10, 1, 7], [4, 10]),
    "C7#9": (0, [4, 10, 3, 7], [4, 10]),
    "Am9": (9, [0, 4, 7, 11], [0, 7]),
    "D7b9": (2, [6, 0, 3, 9], [6, 0]),
    "D7#9": (2, [6, 0, 5, 9], [6, 0]),
    "Bbmaj7": (10, [2, 5, 9, 0], [2, 9]),
    "Bbm6": (10, [1, 5, 7, 10], [1, 7]),
    "Bb13": (10, [2, 8, 0, 7], [2, 8]),
    "A7#9": (9, [1, 7, 0, 4], [1, 7]),
    # the falling line of the groove: D, C#, C, B above F and A
    "Dm": (2, [5, 9, 2], [5, 0]),
    "DmMaj7": (2, [5, 9, 1], [5, 1]),
    "Dm7": (2, [5, 9, 0], [5, 0]),
    "Dm6": (2, [5, 9, 11], [5, 11]),
}
MINOR = {"Gm9", "Gm7", "Am9", "Bbm6", "Dm", "DmMaj7", "Dm7", "Dm6"}
MAJOR7 = {"Fmaj9", "F6/9", "Bbmaj7"}

THEME_CHORDS = [["Fmaj9"], ["Fmaj9"], ["Gm9"], ["C13"],
                ["Am9"], ["D7b9"], ["Gm9"], ["C13", "C7b9"],
                ["F6/9"], ["F13"], ["Bbmaj7"], ["Bbm6"],
                ["Am9"], ["D7b9"], ["Gm9", "C13"], ["F6/9", "C7b9"]]
INTRO = [["Fmaj9"], ["Gm9", "C13"], ["Fmaj9"], ["Gm9", "C7b9"]]
BLUES_CHORDS = [["F13"], ["Bb13"], ["F13"], ["F13"],
                ["Bb13"], ["Bb13"], ["F13"], ["D7#9"],
                ["Gm9"], ["C7#9"], ["F13"], ["Gm9", "A7#9"]]
GROOVE_CHORDS = [["Dm"], ["DmMaj7"], ["Dm7"], ["Dm6"],
                 ["Bbmaj7"], ["A7#9"], ["Gm7"], ["C7#9"]]
FORM = INTRO + THEME_CHORDS + BLUES_CHORDS + GROOVE_CHORDS \
    + THEME_CHORDS + THEME_CHORDS[8:]
assert len(FORM) == len(METER) == 64

HARMONY = []                       # (start, length, chord)
for i, chords in enumerate(FORM):
    m = METER[i]
    sizes = [m] if len(chords) == 1 else ([2, 2] if m == 4 else [4, 3])
    t = bar(i + 1)
    for c, size in zip(chords, sizes):
        HARMONY.append((t, size, c))
        t += size


def chord_at(t):
    for s, l, c in HARMONY:
        if s <= t < s + l:
            return c
    return HARMONY[-1][2]


def root(c, lo):
    """Lowest pitch at or above lo with the chord's root."""
    return lo + (CHORD[c][0] - lo) % 12


def voice(pcs, prev, lo, hi):
    """Voice-lead: give each previous note a different chord tone, moving
    as little as possible."""
    best = None
    for perm in itertools.permutations(pcs, len(prev)):
        out = []
        for v, pc in zip(prev, perm):
            cand = [p for p in range(lo, hi + 1) if p % 12 == pc]
            out.append(min(cand, key=lambda p: (abs(p - v), p)))
        if len(set(out)) < len(out):
            continue
        cost = sum(abs(a - b) for a, b in zip(sorted(out), sorted(prev)))
        if best is None or cost < best[0]:
            best = (cost, sorted(out))
    return best[1]


# ---------------------------------------------------------------- tracks
class Track:
    def __init__(self, name, volume, drums=False, swell=False, ring=0.0):
        self.name, self.volume, self.drums = name, volume, drums
        self.swell = swell
        # Shortest sounding length in beats. Sampled guitars and hand drums
        # click when a note-off cuts the sample a few ms after it starts.
        self.ring = ring
        self.notes = []          # (start, dur, pitch, vel)
        self.scoops = set()      # note starts that scoop up a semitone
        self.level = [(0, 100), (END, 100)]

    def add(self, start, dur, pitch, vel):
        if isinstance(pitch, str):
            pitch = P(pitch)
        if start >= END:
            return
        dur = min(dur, END - start)
        self.notes.append((start, dur, pitch, int(vel)))

    def line(self, notes, offset=0, vel=80, shift=0):
        for n in notes:
            s, d, p = n[:3]
            p = P(p) + shift
            accent = 6 if d >= 1 else 0
            self.add(s + offset, d, p, vel + accent)
            if "scoop" in n[3:]:
                self.scoops.add(s + offset)


piano = Track("Piano", 112, ring=0.2)
pcomp = Track("Piano comping", 112)   # merged into piano after make_room
nylon = Track("Nylon Guitar", 100, ring=0.3)
flamenco = Track("Flamenco Guitar", 108, ring=0.25)
bass = Track("Upright Bass", 112)
sax = Track("Tenor Sax", 104, swell=True)
organ = Track("Organ", 90, swell=True)
congas = Track("Congas", 110, drums=True, ring=0.5)
perc = Track("Hand Percussion", 100, drums=True, ring=0.5)
drums = Track("Drums", 100, drums=True, ring=0.25)
TRACKS = [piano, nylon, flamenco, bass, sax, organ, congas, perc, drums]

# Drums: the General MIDI kit map, as Drum Kit Designer plays it.
KICK, STICK, SNARE, HAT, PEDAL, OPEN_HAT = 36, 37, 38, 42, 44, 46
CRASH, RIDE, SPLASH = 49, 51, 49
# Congas and hand percussion: Logic's "Latin" kit (Latin Percussion.exs).
# It follows General MIDI except where noted. Each conga key switches
# articulation by velocity: soft is a muted touch, medium an open tone,
# hard a slap.
HI_BONGO, LO_BONGO = 60, 61
MUTE_CONGA = 62                 # the high conga, played soft (heel, toe) or hard (slap)
OPEN_CONGA = LOW_CONGA = 63     # the low conga; GM 64 is a timbale in this kit
HI_TIMBALE, LO_TIMBALE, HI_AGOGO, LO_AGOGO = 65, 66, 67, 68
COWBELL, CABASA, CLAVES = 56, 69, 75
SHAKER = 70                     # maracas; GM 82 is a jam block in this kit
SHEKERE = 71                    # stands in for the guiro, which the kit lacks
MUTE_TRI, OPEN_TRI = 80, 81


def bars_in(a, b):
    """Bar numbers whose start is in [a, b)."""
    return [n for n in range(1, 65) if a <= bar(n) < b]


SECTIONS = {
    "intro": (bar(1), bar(5)), "theme": (bar(5), bar(21)),
    "blues": BLUES, "groove": GROOVE, "solo": (bar(41), bar(57)),
    "return": (bar(57), END),
}


def section(t):
    for k, (a, b) in SECTIONS.items():
        if a <= t < b:
            return k
    return "return"


# ================================================================ piano
# The theme: syncopated, with bossa anticipations across the bar line.
THEME = [
    (0, 1.5, "E5"), (1.5, 0.5, "D5"), (2, 0.5, "C5"), (2.5, 1.5, "A4"),
    (4.5, 0.5, "G4"), (5, 0.5, "A4"), (5.5, 2.5, "C5"),
    (8, 1.5, "D5"), (9.5, 0.5, "C5"), (10, 0.5, "Bb4"), (10.5, 1.5, "A4"),
    (12.5, 0.5, "G4"), (13, 0.5, "A4"), (13.5, 0.5, "Bb4"), (14, 1.5, "D5"),
    (15.5, 1.5, "E5"), (17, 0.5, "D5"), (17.5, 0.5, "C5"), (18, 2, "B4"),
    (20.5, 0.5, "A4"), (21, 0.5, "C5"), (21.5, 2.5, "Eb5"),
    (24, 1.5, "D5"), (25.5, 0.5, "Bb4"), (26, 0.5, "A4"), (26.5, 1.5, "F4"),
    (28.5, 0.5, "G4"), (29, 0.5, "A4"), (29.5, 0.5, "Bb4"), (30, 1, "Db5"),
    (31, 1, "Bb4"),
    # second half: it climbs, then falls home through Bbm6
    (32, 0.5, "C5"), (32.5, 0.5, "D5"), (33, 0.5, "F5"), (33.5, 2.5, "G5"),
    (36, 1, "A5"), (37, 0.5, "G5"), (37.5, 0.5, "F5"), (38, 1, "Eb5"),
    (39, 1, "D5"),
    (40, 1.5, "D5"), (41.5, 0.5, "C5"), (42, 0.5, "D5"), (42.5, 1.5, "F5"),
    (44, 1.5, "Db5"), (45.5, 0.5, "C5"), (46, 0.5, "Bb4"), (46.5, 1.5, "G4"),
    (48, 1.5, "C5"), (49.5, 0.5, "B4"), (50, 0.5, "C5"), (50.5, 1.5, "E5"),
    (52, 1.5, "Eb5"), (53.5, 0.5, "D5"), (54, 0.5, "C5"), (54.5, 1.5, "A4"),
    (56, 1, "Bb4"), (57, 0.5, "A4"), (57.5, 0.5, "G4"), (58, 1, "E4"),
    (59, 1, "G4"),
    (60, 2.5, "F4"),
]
SECOND_HALF = [(s - 32,) + n[1:] for n in THEME for s in [n[0]] if s >= 32]

# Right hand in octaves, the top line strongest.
for offset, notes in ((bar(5), THEME), (bar(57), SECOND_HALF)):
    piano.line(notes, offset, vel=84)
    piano.line(notes, offset, vel=62, shift=-12)

# Left hand: guide tones (3rd and 7th) on beat 1 and the "and" of 2,
# low under the melody. Where a bar has two chords, one shell on each.
prev_shell = [P("A2"), P("E3")]
for s, l, c in HARMONY:
    sec = section(s)
    if sec not in ("intro", "theme", "solo", "return"):
        continue
    shell = voice(CHORD[c][2], prev_shell, P("G2"), P("G3"))
    prev_shell = shell
    hits = [(0, 1.4), (2.5, 1.4)] if l == 4 else [(0, 1.9)]
    for k, d in hits:
        for p in shell:
            pcomp.add(s + k, d, p, 58)

# Right-hand comping where the theme isn't playing: the intro and the solo.
prev = [P("A3"), P("C4"), P("E4"), P("G4")]
for s, l, c in HARMONY:
    sec = section(s)
    if sec not in ("intro", "solo"):
        continue
    v = voice(CHORD[c][1], prev, P("G3"), P("A4"))
    prev = v
    pattern = [(0, 1.4, 56), (1.5, 0.4, 50), (2.5, 1.4, 54)] if l == 4 \
        else [(0, 1.4, 54)]
    if sec == "solo":
        pattern = [(k, d, vv - 6) for k, d, vv in pattern]
    for k, d, vv in pattern:
        for p in v:
            pcomp.add(s + k, d, p, vv)

# Blues: swung stabs, short, around the sax.
prev = [P("A3"), P("Eb4"), P("G4"), P("D5")]
for s, l, c in HARMONY:
    if not BLUES[0] <= s < BLUES[1]:
        continue
    v = voice(CHORD[c][1], prev, P("G3"), P("D5"))
    prev = v
    hits = [(0, 0.9, 66), (1.5, 0.35, 58), (3.5, 0.35, 60), (5.5, 0.9, 62)]
    if l == 4:
        hits = [(0, 0.9, 64), (1.5, 0.35, 58), (3.5, 0.4, 58)]
    elif l == 3:
        hits = [(0, 0.4, 62), (1.5, 1.4, 66)]
    for k, d, vv in hits:
        for p in v:
            pcomp.add(s + k, d, p, vv)
    pcomp.add(s, 0.9, root(c, P("F2")), 64)
    pcomp.add(s, 0.9, root(c, P("F2")) - 12 if root(c, P("F2")) > P("Bb2")
              else root(c, P("F2")) + 12, 56)

# Groove: hard sixteenth-note stabs with the falling line on top, and
# octaves in the left hand with the bass.
prev = [P("F4"), P("A4"), P("D5")]
for s, l, c in HARMONY:
    if not GROOVE[0] <= s < GROOVE[1]:
        continue
    pcs = CHORD[c][1]
    v = voice(pcs[:3], prev, P("D4"), P("D5"))
    prev = v
    for k, d, vv in [(0, 0.45, 82), (0.75, 0.2, 66), (1.5, 0.45, 76),
                     (2.5, 0.2, 70), (3, 0.7, 80)]:
        for p in v:
            pcomp.add(s + k, d, p, vv)
    r = root(c, P("C2"))
    pcomp.add(s, 0.9, r, 80)
    pcomp.add(s, 0.9, r + 12, 70)
    pcomp.add(s + 2, 0.9, r, 72)
    pcomp.add(s + 2, 0.9, r + 12, 64)


# ================================================================ guitars
def strum(track, t, pitches, d, vel, spread=0.012, up=False):
    order = sorted(pitches, reverse=up)
    for i, p in enumerate(order):
        track.add(t + i * spread, d - i * spread, p, vel - i * 2)


def rasgueado(track, t, pitches, vel, d=0.6):
    """Two finger flicks and a held downstroke. The flicks brush the low
    strings, then the high ones, and each string rings on until it is
    struck again, so no sample is cut off after a few ms."""
    ps = sorted(pitches)
    half = len(ps) // 2
    flicks = [(0.0, ps[:half], False, -14),
              (0.12, ps[half:], True, -10)]
    for off, group, up, dv in flicks:
        strum(track, t + off, group, 0.3 - off, vel + dv, 0.008, up=up)
    strum(track, t + 0.28, ps, d, vel, 0.01)


# Nylon guitar: the batida. Thumb on beats 1 and 3 alternating root and
# fifth; fingers pluck chords on the bossa clave (3 + 3 + 2 + 3 + 3 eighths
# over two bars).
CLAVE = [0, 1.5, 3, 5, 6.5]
prev = [P("A3"), P("C4"), P("E4"), P("G4")]


def batida(a, b, vel=60):
    global prev
    for n in bars_in(a, b):
        t0 = bar(n)
        for k in range(2):
            c = chord_at(t0 + k * 2)
            r = root(c, P("E2"))
            thumb = r if k == 0 else (r + 7 if r + 7 <= P("D3") else r - 5)
            nylon.add(t0 + k * 2, 1.8, thumb, vel + 2)
        first = (n - bars_in(a, b)[0]) % 2 == 0
        for hit in CLAVE:
            t = t0 + hit - (0 if first else 4)
            if not t0 <= t < t0 + 4:
                continue
            c = chord_at(t)
            v = voice(CHORD[c][1], prev, P("G3"), P("C5"))
            prev = v
            strum(nylon, t, v, 0.9 if hit in (3, 6.5) else 0.45, vel - 4)


batida(bar(1), bar(21))
batida(bar(41), END, vel=56)

# Blues: a rasgueado on each new chord, low in the mix.
for s, l, c in HARMONY:
    if BLUES[0] <= s < BLUES[1] and (s == BLUES[0] or chord_at(s - 1) != c):
        v = voice(CHORD[c][1], [P("A3"), P("Eb4"), P("G4"), P("D5")],
                  P("G3"), P("D5"))
        rasgueado(nylon, s, v, 70, d=1.2)

# Groove: rasgueado accents on 1 and the "and" of 2, a downstroke on 4.
for s, l, c in HARMONY:
    if not GROOVE[0] <= s < GROOVE[1]:
        continue
    v = [root(c, P("D3"))] + voice(CHORD[c][1][:3], [P("F3"), P("A3"), P("D4")],
                                   P("E3"), P("F4"))
    rasgueado(nylon, s - 0.28 if s > GROOVE[0] else s, v, 84, d=0.5)
    rasgueado(nylon, s + 1.5 - 0.28, v, 76, d=0.4)
    strum(nylon, s + 3, v, 0.45, 80)

# Flamenco guitar: a picado run up into the theme (bar 4).
F_MAJOR = [5, 7, 9, 10, 0, 2, 4]
C_MIXO_B9 = [0, 1, 4, 5, 7, 9, 10]
D_PHRYG_DOM = [2, 3, 6, 7, 9, 10, 0]
BB_LYDIAN = [10, 0, 2, 4, 5, 7, 9]
G_DORIAN = [7, 9, 10, 0, 2, 4, 5]


def run(track, t, frm, to, scale, vel=74, step=0.25, hold=0.5):
    """Scale run, one note per step, from frm to to (both in the scale)."""
    a, b = P(frm), P(to)
    up = b > a
    rng = range(a, b + 1) if up else range(a, b - 1, -1)
    notes = [p for p in rng if p % 12 in scale]
    for i, p in enumerate(notes):
        last = i == len(notes) - 1
        accent = 8 if i % 4 == 0 else 0
        track.add(t + i * step, hold if last else step * 0.95, p,
                  vel + accent + (6 if last else 0))
    return t + len(notes) * step


run(flamenco, bar(4) + 1.5, "C4", "C5", F_MAJOR, vel=66, hold=0.4)

# Groove melody (bars 33-40), doubled by the piano's stabs underneath.
GROOVE_LINE = [
    (0, 0.5, "A4"), (0.5, 0.5, "D5"), (1, 0.25, "E5"), (1.25, 0.25, "F5"),
    (1.5, 1, "E5"), (2.5, 0.5, "D5"), (3, 1, "A4"),
    (4.5, 0.5, "C#5"), (5, 0.5, "E5"), (5.5, 0.5, "A5"), (6, 1.5, "G5"),
    (7.5, 0.5, "E5"),
    (8, 0.5, "F5"), (8.5, 0.5, "E5"), (9, 0.5, "D5"), (9.5, 0.5, "C5"),
    (10, 1.5, "A4"), (11.5, 0.5, "C5"),
    (12, 1, "B4"), (13, 0.5, "D5"), (13.5, 0.5, "F5"), (14, 2, "E5"),
    (16, 0.5, "D5"), (16.5, 0.5, "F5"), (17, 1, "A5"), (18, 0.5, "G5"),
    (18.5, 0.5, "F5"), (19, 1, "E5"),
    (20, 0.25, "C#5"), (20.25, 0.25, "D5"), (20.5, 0.25, "E5"),
    (20.75, 0.25, "F5"), (21, 0.5, "G5"), (21.5, 0.5, "F5"), (22, 0.5, "E5"),
    (22.5, 0.5, "C5"), (23, 1, "C#5"),
    (24, 0.5, "Bb4"), (24.5, 0.5, "D5"), (25, 1, "F5"), (26, 0.5, "E5"),
    (26.5, 0.5, "D5"), (27, 1, "Bb4"),
    (28, 0.5, "Eb5"), (28.5, 0.5, "E5"), (29, 0.5, "G5"), (29.5, 0.5, "Bb5"),
    (30, 1, "A5"), (31, 0.5, "G5"), (31.5, 0.5, "E5"),
]
flamenco.line(GROOVE_LINE, offset=bar(33), vel=82)

# Solo (bars 41-56) over the theme's chords: chord-tone phrases answered by
# picado runs, the D7b9 bars in the Phrygian dominant mode of flamenco.
S = bar(41)
flamenco.line([
    (0.5, 0.5, "C5"), (1, 0.5, "E5"), (1.5, 1, "G5"), (2.5, 0.5, "E5"),
    (3, 1, "C5"),
], S, vel=78)
run(flamenco, S + 4.5, "A5", "C5", F_MAJOR, hold=1.5)                 # bar 2
flamenco.line([
    (8, 0.5, "D5"), (8.5, 0.5, "F5"), (9, 1.5, "A5"), (10.5, 0.5, "G5"),
    (11, 1, "F5"),
], S, vel=78)
run(flamenco, S + 12, "C5", "A5", C_MIXO_B9[:3] + [5, 7, 9, 10], hold=2)  # bar 4
flamenco.line([
    (16, 1, "E5"), (17, 0.5, "D5"), (17.5, 0.5, "C5"), (18, 2, "B4"),
], S, vel=78)
run(flamenco, S + 20, "Bb5", "F#4", D_PHRYG_DOM, hold=1)              # bar 6
flamenco.line([
    (24, 0.5, "G4"), (24.5, 0.5, "Bb4"), (25, 0.5, "D5"), (25.5, 1.5, "F5"),
    (27, 0.5, "E5"), (27.5, 0.5, "D5"),
    (28, 1, "Bb4"), (29, 0.5, "A4"), (29.5, 0.5, "G4"),
], S, vel=78)
run(flamenco, S + 30, "E4", "Db5", C_MIXO_B9, hold=0.25)              # bar 8
flamenco.line([
    (32, 1.5, "C5"), (33.5, 0.5, "D5"), (34, 2, "F5"),
    (36, 0.5, "Ab5"), (36.5, 0.5, "A5"), (37, 0.5, "G5"), (37.5, 0.5, "F5"),
    (38, 1, "Eb5"), (39, 1, "C5"),
], S, vel=80)
run(flamenco, S + 40, "F5", "A4", BB_LYDIAN, hold=0.5)                # bar 11
flamenco.line([
    (42, 0.5, "D5"), (42.5, 1.5, "F5"),
    (44, 0.5, "Db5"), (44.5, 0.5, "F5"), (45, 1, "G5"), (46, 0.5, "F5"),
    (46.5, 0.5, "Db5"), (47, 1, "Bb4"),
    (48, 1, "C5"), (49, 0.5, "E5"), (49.5, 0.5, "G5"), (50, 2, "B5"),
], S, vel=82)
run(flamenco, S + 52, "A5", "D4", D_PHRYG_DOM, vel=80, hold=1)        # bar 14
flamenco.line([
    (56, 0.5, "Bb4"), (56.5, 0.5, "D5"), (57, 1, "F5"), (58, 0.5, "E5"),
    (58.5, 0.5, "G5"), (59, 1, "Bb5"),
    (60, 1.5, "A5"), (61.5, 0.5, "G5"),
], S, vel=82)
rasgueado(flamenco, S + 62, [P("C4"), P("E4"), P("G4"), P("Bb4"), P("Db5")],
          84, d=1.6)                                                  # bar 16

# ================================================================ bass
# Bossa: root on 1 and the "and" of 2, fifth on 3 and the "and" of 4.
for s, l, c in HARMONY:
    sec = section(s)
    if sec in ("blues", "groove"):
        continue
    r = root(c, P("F1"))
    fifth = r + 7
    if l == 4:
        pat = [(0, 1.4, r, 84), (1.5, 0.45, r, 62),
               (2, 1.4, fifth, 76), (3.5, 0.45, fifth, 60)]
    else:
        pat = [(0, 1.4, r, 82), (1.5, 0.45, fifth, 64)]
    for k, d, p, v in pat:
        bass.add(s + k, d, p, v)

# Blues: a 7/4 riff felt 2 + 2 + 3, up from the root through the octave,
# then the blue third. Minor chords keep the minor third.
RIFF = [(0, 0.9, 0), (1, 0.45, 7), (1.5, 0.45, 10), (2, 0.9, 12),
        (3, 0.45, 10), (3.5, 0.45, 7), (4, 0.9, 3), (5, 0.45, 4),
        (5.5, 0.45, 7), (6, 0.9, 0)]
for s, l, c in HARMONY:
    if not BLUES[0] <= s < BLUES[1]:
        continue
    r = root(c, P("F1"))
    start = bar(next(n for n in range(64, 0, -1) if bar(n) <= s))
    for k, d, iv in RIFF:
        t = start + k
        if not s <= t < s + l:
            continue
        if c in MINOR and iv == 4:
            continue
        bass.add(t, d * (2 if c in MINOR and iv == 3 else 1), r + iv,
                 88 if k in (0, 2, 4) else 72)

# Groove: driving sixteenths with octave pops and a chromatic walk into
# each next root.
for i, (s, l, c) in enumerate(h for h in HARMONY if GROOVE[0] <= h[0] < GROOVE[1]):
    r = root(c, P("Bb1"))
    nxt = HARMONY[[h[0] for h in HARMONY].index(s) + 1][2]
    nr = root(nxt, P("Bb1"))
    seventh = 9 if c in MAJOR7 else 10
    third = 3 if c in MINOR else 4
    for pos, d, p, v in [(0, 0.45, r, 96), (3, 0.2, r, 70), (4, 0.45, r + 12, 88),
                         (6, 0.45, r + seventh, 76), (8, 0.45, r + 7, 86),
                         (10, 0.2, r, 74), (11, 0.2, r, 70), (12, 0.45, r + third, 82),
                         (14, 0.2, nr - 2 if nr - 2 >= P("E1") else nr + 10, 78),
                         (15, 0.2, nr - 1 if nr - 1 >= P("E1") else nr + 11, 80)]:
        bass.add(s + pos * 0.25, d, p, v)

# ================================================================ tenor sax
# The blues tune, concert pitch, AAB like a blues lyric.
SAX = [
    (0, 0.5, "C4"), (0.5, 0.5, "Eb4"), (1, 1, "F4"), (2, 0.5, "Eb4"),
    (2.5, 0.5, "C4"), (3, 1.5, "Bb3"), (4.5, 0.5, "Ab3"), (5, 2, "A3", "scoop"),
    (7.5, 0.5, "F3"), (8, 1, "Ab3"), (9, 1, "Bb3"), (10, 0.5, "D4"),
    (10.5, 1.5, "C4"), (12, 2, "Ab3", "scoop"),
    (14, 0.5, "C4"), (14.5, 0.5, "Eb4"), (15, 1, "F4"), (16, 0.5, "G4"),
    (16.5, 0.5, "F4"), (17, 1, "Eb4"), (18, 1, "C4"), (19, 2, "D4"),
    (21, 4, "C4", "scoop"), (25.5, 0.5, "Bb3"), (26, 1, "A3"), (27, 1, "C4"),
    # over Bb: the same shape a fourth higher
    (28, 0.5, "F4"), (28.5, 0.5, "Ab4"), (29, 1, "Bb4"), (30, 0.5, "Ab4"),
    (30.5, 0.5, "F4"), (31, 1.5, "Eb4"), (32.5, 0.5, "Db4"), (33, 2, "D4", "scoop"),
    (35.5, 0.5, "Bb3"), (36, 1, "C4"), (37, 1, "D4"), (38, 0.5, "F4"),
    (38.5, 1.5, "Eb4"), (40, 2, "D4"),
    (42, 0.5, "C4"), (42.5, 0.5, "Eb4"), (43, 1, "F4"), (44, 1, "Eb4"),
    (45, 0.5, "C4"), (45.5, 1.5, "A3"), (47, 2, "C4"),
    (49, 1.5, "F4"), (50.5, 0.5, "Eb4"), (51, 1, "C4"), (52, 1, "A3"),
    (53, 3, "F#3", "scoop"),
    # the turnaround climbs
    (56, 0.5, "D4"), (56.5, 0.5, "F4"), (57, 1, "A4"), (58, 0.5, "G4"),
    (58.5, 0.5, "F4"), (59, 1, "D4"), (60, 0.5, "Bb3"), (60.5, 1.5, "A3"),
    (62, 1, "G3"),
    (63, 0.5, "E3"), (63.5, 0.5, "G3"), (64, 1, "Bb3"), (65, 1, "Eb4"),
    (66, 0.5, "E4"), (66.5, 1.5, "G4", "scoop"), (68, 2, "Bb3"),
    (70, 0.5, "C4"), (70.5, 0.5, "Eb4"), (71, 1, "F4"), (72, 0.5, "Eb4"),
    (72.5, 0.5, "C4"), (73, 1.5, "Bb3"), (74.5, 0.5, "Ab3"), (75, 2, "A3", "scoop"),
    (77, 1, "G3"), (78, 1, "Bb3"), (79, 1, "D4"), (80, 1, "F4"),
    (81, 1.5, "C4"), (82.5, 0.5, "C#4"), (83, 1, "E4"),
]
sax.line(SAX, offset=bar(21), vel=86)

# ================================================================ organ
# A soft bed under the blues; in the groove it holds the falling line.
prev = [P("A3"), P("Eb4"), P("G4"), P("D5")]
for s, l, c in HARMONY:
    if BLUES[0] <= s < BLUES[1]:
        v = voice(CHORD[c][1], prev, P("G3"), P("D5"))
        prev = v
        for p in v:
            organ.add(s, l - 0.05, p, 56)
prev = [P("F4"), P("A4"), P("D5")]
for s, l, c in HARMONY:
    if GROOVE[0] <= s < GROOVE[1]:
        v = voice(CHORD[c][1][:3], prev, P("D4"), P("D5"))
        prev = v
        for p in v + [root(c, P("D3"))]:
            organ.add(s, l - 0.05, p, 70)

# ================================================================ percussion
rng = random.Random(7)


def hit(track, t, note, vel, d=0.1):
    track.add(t, d, note, vel)


def tumbao(t0, vel=0):
    """One 4/4 bar of conga tumbao: heel and toe, slap on 2, open tones on 4."""
    for k, note, v in [(0, MUTE_CONGA, 38), (0.5, MUTE_CONGA, 32),
                       (1, MUTE_CONGA, 116), (1.5, MUTE_CONGA, 34),
                       (2, MUTE_CONGA, 40), (2.5, MUTE_CONGA, 34),
                       (3, OPEN_CONGA, 82), (3.5, OPEN_CONGA, 76)]:
        hit(congas, t0 + k, note, v + vel)


# Congas through the bossa sections, with low-conga answers every other bar.
for n in bars_in(bar(1), bar(21)) + bars_in(bar(41), END):
    t0 = bar(n)
    tumbao(t0, 4 if n >= 41 else 0)
    if n % 2 == 0:
        hit(congas, t0 + 3.75, LOW_CONGA, 74)
    if n % 4 == 0:
        hit(congas, t0 + 2.75, MUTE_CONGA, 72)

# 7/4 congas: 2 + 2 + 3.
for n in bars_in(*BLUES):
    t0 = bar(n)
    for k, note, v in [(0, MUTE_CONGA, 40), (0.5, MUTE_CONGA, 34),
                       (1, MUTE_CONGA, 78), (1.5, MUTE_CONGA, 70),
                       (2, MUTE_CONGA, 40), (2.5, MUTE_CONGA, 34),
                       (3, LOW_CONGA, 84), (3.5, LOW_CONGA, 74),
                       (4, MUTE_CONGA, 118), (4.5, MUTE_CONGA, 36),
                       (5, MUTE_CONGA, 40), (5.5, MUTE_CONGA, 36),
                       (6, LOW_CONGA, 84), (6.5, LOW_CONGA, 78)]:
        hit(congas, t0 + k, note, v)

# Groove congas: slaps on the backbeat, open tones on the offbeats, ghosts.
for n in bars_in(*GROOVE):
    t0 = bar(n)
    for k in range(16):
        t = t0 + k * 0.25
        if k in (4, 12):
            hit(congas, t, MUTE_CONGA, 120)
        elif k in (2, 10):
            hit(congas, t, MUTE_CONGA, 80)
        elif k in (7, 14, 15):
            hit(congas, t, LOW_CONGA, 84 if k != 15 else 76)
        else:
            hit(congas, t, MUTE_CONGA, 30 + (6 if k % 2 == 0 else 0))

# Shaker: sixteenths, leaning on the second and fourth.
for n in range(1, 65):
    t0 = bar(n)
    sec = section(t0)
    if sec == "blues":
        for k in range(14):
            hit(perc, t0 + k * 0.5, SHAKER, 60 if k % 2 else 44)
        continue
    for k in range(16):
        v = [46, 30, 62, 36][k % 4] + (6 if sec in ("groove", "solo") else 0)
        hit(perc, t0 + k * 0.25, SHAKER if sec != "groove" else CABASA, v)

# Claves on the bossa clave under the solo and the last theme.
for n in bars_in(bar(41), END):
    t0 = bar(n)
    first = (n - 41) % 2 == 0
    for h in CLAVE:
        t = t0 + h - (0 if first else 4)
        if t0 <= t < t0 + 4:
            hit(perc, t, CLAVES, 70)

# Bongos: the martillo under the solo, opening on the fourth beat.
for n in bars_in(bar(41), bar(57)):
    t0 = bar(n)
    for k in range(8):
        note = LO_BONGO if k in (3, 7) else HI_BONGO
        hit(perc, t0 + k * 0.5, note, [70, 40, 58, 82, 66, 40, 58, 86][k])

# Blues: agogo bells in 2 + 2 + 3 and a triangle on each downbeat.
for n in bars_in(*BLUES):
    t0 = bar(n)
    for k, note, v in [(0, HI_AGOGO, 74), (1.5, LO_AGOGO, 60), (2, HI_AGOGO, 66),
                       (3.5, LO_AGOGO, 60), (4, HI_AGOGO, 72), (5.5, LO_AGOGO, 58),
                       (6, LO_AGOGO, 64), (6.5, HI_AGOGO, 56)]:
        hit(perc, t0 + k, note, v)
    hit(perc, t0, OPEN_TRI, 60, d=1)
    for k in (1.5, 3.5, 5.5):
        hit(perc, t0 + k, MUTE_TRI, 44)

# Groove: cowbell on the beat and a shekere.
for n in bars_in(*GROOVE):
    t0 = bar(n)
    for k in range(4):
        hit(perc, t0 + k, COWBELL, 92 if k == 0 else 74)
        hit(perc, t0 + k + 0.5, COWBELL, 52)
    hit(perc, t0, SHEKERE, 70, d=0.5)
    hit(perc, t0 + 2, SHEKERE, 66, d=0.5)
    hit(perc, t0 + 1.5, SHEKERE, 54)
    hit(perc, t0 + 3.5, SHEKERE, 54)


# Timbale fills into each new section.
def timbale_fill(t, beats, vel=70):
    n = int(beats / 0.25)
    for k in range(n):
        note = HI_TIMBALE if (k // 2) % 2 == 0 else LO_TIMBALE
        hit(perc, t + k * 0.25, note, vel + int(30 * k / n))


timbale_fill(bar(4) + 2, 2, 56)
timbale_fill(bar(21) - 2, 2, 66)
timbale_fill(bar(33) - 3, 3, 70)
timbale_fill(bar(41) - 2, 2, 70)
timbale_fill(bar(57) - 1, 1, 66)
for t in (bar(5), bar(21), bar(33), bar(41)):
    hit(perc, t, HI_TIMBALE, 104)

# ================================================================ drums
for n in range(1, 65):
    t0 = bar(n)
    sec = section(t0)
    if sec in ("intro", "theme", "solo", "return"):
        soft = -8 if sec == "intro" else 0
        # surdo-like kick, cross-stick on the clave, light hats
        for k, v in [(0, 74), (1.5, 52), (2, 70), (3.5, 52)]:
            hit(drums, t0 + k, KICK, v + soft)
        first = n % 2 == 1
        for h in CLAVE:
            t = t0 + h - (0 if first else 4)
            if t0 <= t < t0 + 4 and sec != "solo":
                hit(drums, t, STICK, 64 + soft)
        cym = RIDE if sec == "solo" else HAT
        for k in range(8):
            hit(drums, t0 + k * 0.5, cym, (52 if k % 2 == 0 else 38) + soft)
        for k in (1, 3):
            hit(drums, t0 + k, PEDAL, 40)
        if sec == "solo":
            hit(drums, t0 + 1, STICK, 58)
            hit(drums, t0 + 3, STICK, 62)
    elif sec == "blues":
        for k, v in [(0, 96), (2, 88), (2.5, 56), (4, 92), (5.5, 60)]:
            hit(drums, t0 + k, KICK, v)
        for k in (1, 3, 5):
            hit(drums, t0 + k, SNARE, 92)
        hit(drums, t0 + 6.5, SNARE, 54)
        cym = RIDE if n >= 27 else HAT
        for k in range(14):
            hit(drums, t0 + k * 0.5, cym, 70 if k % 2 == 0 else 50)
    elif sec == "groove":
        for k, v in [(0, 108), (1.5, 86), (2.5, 94), (2.75, 70)]:
            hit(drums, t0 + k, KICK, v)
        for k in (1, 3):
            hit(drums, t0 + k, SNARE, 112)
        for k in (0.75, 2.25, 3.75):
            hit(drums, t0 + k, SNARE, 40)
        for k in range(16):
            if k == 14:
                hit(drums, t0 + k * 0.25, OPEN_HAT, 76, d=0.25)
            elif k != 15:
                hit(drums, t0 + k * 0.25, HAT, 76 if k % 2 == 0 else 46)
for t, v in [(bar(21), 100), (bar(27), 84), (bar(33), 112), (bar(37), 96)]:
    hit(drums, t, CRASH, v, d=1)
hit(drums, bar(41), SPLASH, 70, d=1)
hit(drums, bar(57), SPLASH, 64, d=1)
# 7/4 into the groove: snare roll over the last three beats
for k in range(12):
    hit(drums, bar(33) - 3 + k * 0.25, SNARE, 60 + k * 4)


# ---- Make room for the melodies. Where a held accompaniment note sits a
# semitone from a melody note of a beat or longer, the accompaniment gives
# way: it stops when the melody arrives, or waits until it has passed.
def make_room(accompaniment, melodies):
    lead_notes = sorted(n for m in melodies for n in m if n[1] >= 0.9)
    for acc in accompaniment:
        kept = []
        for s, d, p, v in acc.notes:
            if p < P("C3"):                    # bass notes stay
                kept.append((s, d, p, v))
                continue
            s0, e = s, s + d
            for ms, md, mp, mv in lead_notes:
                near = (p - mp) % 12 in (1, 11) and abs(p - mp) < 24
                if not near or ms >= e or ms + md <= s:
                    continue
                if ms <= s:
                    s = ms + md
                else:
                    e = ms
            if (s, e) == (s0, s0 + d) or e - s >= 0.2:   # short strokes stay
                kept.append((s, e - s, p, v))
        acc.notes = kept


# The piano's lower octave is a doubling, not a melody of its own.
make_room([pcomp, nylon, organ],
          [[n for n in piano.notes if n[3] >= 75], sax.notes, flamenco.notes])
piano.notes += pcomp.notes

# The bass is written at sounding pitch (low F is F1, 44 Hz). Logic's bass
# instruments sound an octave below the key played, as bass parts are read,
# so the keys go up an octave. Without this the low notes sound at 22 Hz,
# below hearing, and all that comes through is the pluck clicking 22 times
# a second.
bass.notes = [(s, d, p + 12, v) for s, d, p, v in bass.notes]


# ================================================================ feel
def swing(t):
    """Swung eighths inside the blues: the offbeat lands at 0.62."""
    if not BLUES[0] <= t < BLUES[1]:
        return t
    b = math.floor(t)
    f = t - b
    f = f * 1.24 if f < 0.5 else 0.62 + (f - 0.5) * 0.76
    return b + f


def push(t):
    """A small timing push shared by every track at the same sixteenth-note
    position. Notes meant to land together still land together: separate
    offsets per track turned each shared hit into a flam a few ms wide, and
    hundreds of those per minute sound like crackle in the full mix."""
    return random.Random(round(t * 4)).uniform(-0.008, 0.008)


for tr in TRACKS:
    out = []
    jitter = random.Random(tr.name)
    for s, d, p, v in tr.notes:
        e = s + d
        s2, e2 = swing(s), swing(min(e, BLUES[1]) if s < BLUES[1] else e)
        if e > BLUES[1] and s < BLUES[1]:
            e2 = e
        if s in tr.scoops:
            tr.scoops.discard(s)
            tr.scoops.add(s2)
        if s2 > 0.05:
            s2 += push(s2)
        v += jitter.randint(-4, 4)
        out.append((s2, max(0.05, e2 - s2), p, max(1, min(127, v))))
    tr.notes = out

# ---- Section dynamics (CC11 before the track's volume is folded in)
piano.level = [(0, 84), (bar(5), 100), (bar(21), 88), (bar(33), 108),
               (bar(41), 80), (bar(57), 100), (END, 84)]
nylon.level = [(0, 100), (bar(5), 92), (bar(21), 80), (bar(33), 104),
               (bar(41), 88), (END, 96)]
flamenco.level = [(0, 100), (bar(33), 104), (bar(41), 108), (END, 108)]
bass.level = [(0, 100), (bar(21), 108), (bar(33), 110), (bar(41), 100),
              (END, 100)]
sax.level = [(0, 0), (bar(21) - 0.5, 0), (bar(21), 96), (bar(27), 108),
             (bar(31), 112), (bar(33), 0), (END, 0)]
organ.level = [(0, 0), (bar(21) - 0.01, 0), (bar(21), 56), (bar(29), 80),
               (bar(33), 104), (bar(40) + 3, 112), (bar(41), 0), (END, 0)]


# ---------------------------------------------------------------- render
def interp(points, t):
    if t <= points[0][0]:
        return points[0][1]
    for (a, va), (b, vb) in zip(points, points[1:]):
        if a <= t <= b:
            return va + (vb - va) * (t - a) / (b - a) if b > a else vb
    return points[-1][1]


def expression(track, t):
    level = interp(track.level, t) * track.volume / 127
    if not track.swell:
        return level
    for s, d, p, v in track.notes:
        if s <= t < s + d and d >= 1:
            f = (t - s) / d
            return level * (0.78 + 0.22 * math.sin(math.pi * min(1, f / 1.2)) ** 0.7)
    return level * 0.86


def bends(track):
    """Pitch bend (range +/-2 semitones): sax scoops up a semitone."""
    out = []
    for s, d, p, v in sorted(track.notes):
        if s in track.scoops:
            steps = 8
            for k in range(steps + 1):
                f = k / steps
                out.append((s + 0.18 * f, int(-4096 * (1 - f) ** 1.5)))
    return out


def vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.insert(0, (n & 0x7F) | 0x80)
        n >>= 7
    return bytes(out)


def tick(beat):
    return int(round(beat * PPQ))


def chunk(events):
    events.sort(key=lambda e: (e[0], e[1]))
    data, last = b"", 0
    for t, _, payload in events:
        data += vlq(t - last) + payload
        last = t
    data += vlq(0) + b"\xFF\x2F\x00"
    return b"MTrk" + struct.pack(">I", len(data)) + data


def meta(kind, payload):
    return b"\xFF" + bytes([kind]) + vlq(len(payload)) + payload


def conductor():
    ev = [(0, 0, meta(0x03, TITLE.encode())),
          (0, 0, meta(0x59, bytes([0xFF, 0]))),             # F major
          (0, 0, meta(0x51, struct.pack(">I", int(60e6 / BPM))[1:]))]
    last = None
    for n, m in enumerate(METER, 1):
        if m != last:
            ev.append((tick(bar(n)), 0, meta(0x58, bytes([m, 2, 24, 8]))))
            last = m
    for b, name in [(1, "Intro"), (5, "Theme"), (21, "Blues in 7"),
                    (33, "Groove"), (41, "Guitar Solo"), (57, "Theme"),
                    (65, "Loop")]:
        ev.append((tick(bar(b)), 1, meta(0x06, name.encode())))
    return chunk(ev)


def render(track, ch):
    ev = [(0, 0, meta(0x03, track.name.encode()))]
    notes = sorted(track.notes)
    for i, (s, d, p, v) in enumerate(notes):
        end = s + max(d, track.ring)
        for s2, d2, p2, v2 in notes[i + 1:]:
            if p2 == p and s <= s2 < end + 0.01:
                end = s2 - 0.02
                break
        if end - s < 0.08:
            continue        # the same key again at once: one strike, not two
        ev.append((tick(s), 3, bytes([0x90 | ch, p, max(1, min(127, v))])))
        ev.append((tick(end), 2, bytes([0x80 | ch, p, 0])))
    if not track.drums:
        prev, t = None, 0.0
        while t <= END:
            val = int(round(max(0, min(127, expression(track, t)))))
            if val != prev:
                ev.append((tick(t), 1, bytes([0xB0 | ch, 11, val])))
                prev = val
            t += 0.125
        for b, val in bends(track):
            raw = max(0, min(16383, 8192 + val))
            ev.append((tick(b), 1, bytes([0xE0 | ch, raw & 0x7F, raw >> 7])))
    return chunk(ev)


def write(path, tracks):
    with open(path, "wb") as f:
        f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks) + 1, PPQ)
                + conductor() + b"".join(render(tr, ch) for ch, tr in tracks))


def main():
    os.makedirs(os.path.join(MIDI_DIR, "Parts"), exist_ok=True)
    chans, ch = [], 0
    for tr in TRACKS:
        if tr.drums:
            chans.append((9, tr))
        else:
            chans.append((ch, tr))
            ch += 1
    write(OUT, chans)
    for c, tr in chans:
        write(os.path.join(MIDI_DIR, "Parts", "%s - %s.mid" % (TITLE, tr.name)),
              [(c, tr)])
    secs = END * 60 / BPM
    print("wrote", os.path.normpath(OUT), "and", len(TRACKS), "parts")
    print("%d bars, %d beats, %d:%02d" % (len(METER), END, secs // 60, secs % 60))
    for tr in TRACKS:
        lo = min(n[2] for n in tr.notes)
        hi = max(n[2] for n in tr.notes)
        print("  %-16s %4d notes  range %d-%d" % (tr.name, len(tr.notes), lo, hi))


if __name__ == "__main__":
    main()
