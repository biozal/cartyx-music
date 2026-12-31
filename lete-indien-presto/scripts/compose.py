#!/usr/bin/env python3
"""L'Été Indien, Presto | Cartyx. Battle music for the first area.

Symphonic metal in D minor, 4/4, 168 BPM: double-kick drums, double-tracked
rhythm guitars, bass, orchestral strings and brass, timpani, a choir and an
operatic soprano.

The idea comes from the storm finale of a Baroque violin concerto: a
relentless stream of repeated sixteenth notes broken by plunging scales.
Here that stream is regrouped 3+3+2 inside each half bar, so the riff
lurches forward instead of rolling evenly, and it moves from the concerto's
3/4 into 4/4 and D minor. Every melody and chord progression is new.
The bridge brings back Still Waiting's low cello and its two melodies.

Run:  python3 lete-indien-presto/scripts/compose.py
Writes MIDI/Ete Indien.mid (all parts) and MIDI/Parts/ (one file per part).
No volume, pan or program changes are written, so Logic's mixer keeps your
settings. Pan Rhythm Guitar L hard left and Rhythm Guitar R hard right.

Times are in beats (quarter notes). C4 = MIDI 60. Drums use the General MIDI
drum map on channel 10.

Form (bars):
  1-4    Intro       String storm on D, timpani roll, choir swell, falling run
  5-12   Riff        The 3+3+2 sixteenth riff with the full band
  13-20  Verse 1     Soprano theme over galloping guitars
  21-28  Chorus 1    Choir and brass
  29-32  Storm       Guitars, lead and strings in plunging unison runs
  33-40  Verse 2     Soprano again, choir beneath, climbing higher at the end
  41-48  Chorus 2    Choir, brass, soprano descant
  49-56  Solo        Guitar solo over the riff
  57-64  Bridge      Half time: Still Waiting's low cello, organ, soprano
  65-72  Chorus 3    Everyone, with organ and soprano descant
  73-76  Outro       The riff once more, falling back into bar 1
For an in-game loop that skips the quiet intro, loop from bar 5 (5.714 s)
to the end.
"""
import math
import os
import random
import struct

PPQ = 480
BPM = 168
HERE = os.path.dirname(os.path.abspath(__file__))
MIDI_DIR = os.path.join(HERE, "..", "MIDI")
OUT = os.path.join(MIDI_DIR, "Ete Indien.mid")

STEP = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
        "F#": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def P(name):
    return STEP[name[:-1]] + 12 * (int(name[-1]) + 1)


def bar(n):
    return (n - 1) * 4


# ---------------------------------------------------------------- form
CHORD = {
    "Dm": (2, [2, 5, 9]), "Bb": (10, [10, 2, 5]), "A": (9, [9, 1, 4]),
    "Gm": (7, [7, 10, 2]), "F": (5, [5, 9, 0]), "C": (0, [0, 4, 7]),
}
RIFF_H = ["Dm", "Dm", "Bb", "A"]
VERSE_H = ["Dm", "Dm", "Bb", "A", "Dm", "Dm", "Gm", "A"]
CHORUS_H = ["Dm", "Bb", "F", "C", "Gm", "Bb", "A", "A"]
STORM_H = ["Dm", "Bb", "Gm", "A"]
BRIDGE_H = ["Dm", "Dm", "Bb", "Bb", "Gm", "Gm", "A", "A"]

SECTIONS = [  # (name, first bar, harmony per bar)
    ("intro", 1, ["Dm"] * 4),
    ("riff", 5, RIFF_H * 2),
    ("verse1", 13, VERSE_H),
    ("chorus1", 21, CHORUS_H),
    ("storm", 29, STORM_H),
    ("verse2", 33, VERSE_H),
    ("chorus2", 41, CHORUS_H),
    ("solo", 49, RIFF_H * 2),
    ("bridge", 57, BRIDGE_H),
    ("chorus3", 65, CHORUS_H),
    ("outro", 73, RIFF_H),
]
END = bar(77)
SEC = {name: first for name, first, h in SECTIONS}
BARS = {}                                  # bar number -> chord
for name, first, harm in SECTIONS:
    for i, c in enumerate(harm):
        BARS[first + i] = c
assert sorted(BARS) == list(range(1, 77))


def section_bars(name):
    for n, first, harm in SECTIONS:
        if n == name:
            return [(first + i, c) for i, c in enumerate(harm)]
    raise KeyError(name)


def root_in(chord, lo, hi):
    pc = CHORD[chord][0]
    return next(p for p in range(lo, hi + 1) if p % 12 == pc)


def tones(chord, lo, hi):
    return [p for p in range(lo, hi + 1) if p % 12 in CHORD[chord][1]]


def nearest(cands, target):
    return min(cands, key=lambda c: (abs(c - target), c))


def voice(chord, prev, lo, hi):
    out = []
    for v in prev:
        cand = [p for p in tones(chord, lo, hi) if p not in out]
        out.append(nearest(cand, v))
    return sorted(out)


NATURAL = [2, 4, 5, 7, 9, 10, 0]           # D natural minor
HARMONIC = [2, 4, 5, 7, 9, 10, 1]          # D harmonic minor


def scale_run(start, count, step=-1, scale=NATURAL):
    """Scale notes from start (a scale tone), moving step degrees each note."""
    pitches = [p for p in range(24, 108) if p % 12 in scale]
    i = pitches.index(start)
    return [pitches[i + step * k] for k in range(count)]


# ---------------------------------------------------------------- tracks
class Track:
    def __init__(self, name, swell=False):
        self.name, self.swell = name, swell
        self.notes = []
        self.arts = []                      # rhythm guitars: one per note
        self.slides = set()
        self.vibrato = False
        self.level = [(0, 100), (END, 100)]

    def add(self, start, dur, pitch, vel):
        if isinstance(pitch, str):
            pitch = P(pitch)
        self.notes.append((start, dur, pitch, max(1, min(127, int(vel)))))

    def line(self, notes, offset=0, vel=80, transpose=0):
        for n in notes:
            s, d, p = n[:3]
            self.add(s + offset, d, P(p) + transpose, vel)
            if len(n) > 3 and n[3] == "slide":
                self.slides.add(s + offset)


gtr_l = Track("Rhythm Guitar L")
gtr_r = Track("Rhythm Guitar R")
lead = Track("Lead Guitar", swell=True)
bass = Track("Bass")
strings = Track("Strings")
brass = Track("Brass")
choir = Track("Choir")
soprano = Track("Soprano", swell=True)
timpani = Track("Timpani")
drums = Track("Drums")
organ = Track("Organ")
low = Track("Low Cello", swell=True)
TRACKS = [gtr_l, gtr_r, lead, bass, strings, brass, choir, soprano, timpani,
          drums, organ, low]
assert TRACKS.index(drums) == 9            # MIDI channel 10
lead.vibrato = True

# GM drum notes
KICK, SNARE, HAT, RIDE, CRASH, CHINA = 36, 38, 42, 51, 49, 52
TOMS = [50, 48, 47, 45]

S16 = 0.25
ACCENTS = (0, 3, 6, 8, 11, 14)             # 3+3+2, 3+3+2 in sixteenths


def power(chord, low_root=True):
    r = root_in(chord, P("D2"), P("C#3")) if low_root else root_in(chord, P("A2"), P("G#3"))
    return [r, r + 7, r + 12]


# ---- guitars (written once, then copied L and R with their own feel)
guitar = []                                 # (start, dur, pitch, vel, art)


def g(start, dur, pitches, vel, art="sus"):
    """art is "sus" (let ring) or "mute" (palm-muted chug)."""
    for p in pitches:
        guitar.append((start, dur, p, vel, art))


def riff_bar(n, chord, last_in_cycle):
    t0 = bar(n)
    accent_chords = [chord] * 6
    if last_in_cycle:                       # A, A, A, then Bb, C, C# lead home
        accent_chords = ["A", "A", "A", "A", "Bb", "C"]
    k = 0
    for pos in range(16):
        t = t0 + pos * S16
        if pos in ACCENTS:
            c = accent_chords[k]
            k += 1
            g(t, 0.23, power(c), 112)
        else:
            g(t, 0.17, [root_in(chord, P("D2"), P("C#3"))], 76, "mute")


def gallop_bar(n, chord):
    t0 = bar(n)
    g(t0, 0.95, power(chord), 108)
    r = root_in(chord, P("D2"), P("C#3"))
    for beat in (1, 2, 3):
        for off, v in ((0, 84), (0.5, 74), (0.75, 74)):
            g(t0 + beat + off, 0.2, [r], v, "mute")


def chorus_bar(n, chord):
    t0 = bar(n)
    for e in range(8):
        g(t0 + e * 0.5, 0.45, power(chord), 108 if e % 2 == 0 else 98)


def open_chords_bar(n, chord, last_in_cycle):
    """Plain ringing chords, voiced from the A string so they stay clear:
    two half notes a bar, and A, Bb, C leading home at the end of a cycle."""
    t0 = bar(n)
    if last_in_cycle:
        hits = [(0, 2, "A"), (2, 1, "Bb"), (3, 1, "C")]
    else:
        hits = [(0, 2, chord), (2, 2, chord)]
    for beat, length, c in hits:
        g(t0 + beat, length - 0.05, power(c, low_root=False), 104)


SIMPLE_BARS = range(3, 14)                  # bars 3-13: chords only


for name, first, harm in SECTIONS:
    for i, c in enumerate(harm):
        n = first + i
        if n in SIMPLE_BARS:
            if name == "riff":
                open_chords_bar(n, c, i % 4 == 3)
            elif n == SEC["verse1"]:        # verse 1 opens on one ringing chord
                g(bar(n), 3.95, power(c, low_root=False), 104)
        elif name in ("riff", "solo", "outro"):
            riff_bar(n, c, i % 4 == 3)
        elif name in ("verse1", "verse2"):
            gallop_bar(n, c)
        elif name.startswith("chorus"):
            chorus_bar(n, c)
# Intro: a D5 power chord rings out over bars 3-4
g(bar(3), 7.9, power("Dm", low_root=False), 96)
# Bridge: palm-muted A chugs build through bars 63-64
for k in range(32):
    g(bar(63) + k * S16, 0.17, [P("A2")], 50 + k * 2, "mute")

# ---- the storm runs (bars 29-32): strings on top, lead an octave down,
# rhythm guitars two octaves down. Natural minor, harmonic over the A chord.
STORM_RUNS = [
    (29, "D6", "A5", NATURAL), (30, "D6", "Bb5", NATURAL),
    (31, "Bb5", "G5", NATURAL), (32, "A5", None, HARMONIC),
]
storm_notes = []
for n, first, second, sc in STORM_RUNS:
    t0 = bar(n)
    if second:
        for k, p in enumerate(scale_run(P(first), 8, -1, sc)):
            storm_notes.append((t0 + k * S16, p))
        for k, p in enumerate(scale_run(P(second), 8, -1, sc)):
            storm_notes.append((t0 + 2 + k * S16, p))
    else:                                    # falls, then climbs back to A
        down = scale_run(P(first), 8, -1, sc)
        up = scale_run(down[-1], 8, 1, sc)
        for k, p in enumerate(down + up):
            storm_notes.append((t0 + k * S16, p))
for t, p in storm_notes:
    strings.add(t, 0.23, p, 96)
    lead.add(t, 0.23, p - 12, 92)
    g(t, 0.22, [p - 24], 104)

# Copy the guitar part to two players with slightly different timing and
# attack, the way two real takes differ. That is what makes it sound wide.
for track, seed in ((gtr_l, 11), (gtr_r, 29)):
    rnd = random.Random(seed)
    for s, d, p, v, art in guitar:
        jitter = rnd.uniform(-0.018, 0.018)
        track.add(max(0, s + jitter), d, p, v + rnd.randint(-5, 5))
        track.arts.append(art)

# ---- bass (drop D): follows the kick and the roots
for name, first, harm in SECTIONS:
    for i, c in enumerate(harm):
        n, t0 = first + i, bar(first + i)
        r = root_in(c, P("D1"), P("C#2"))
        if name in ("riff", "solo", "outro", "storm"):
            for pos in range(16):
                bass.add(t0 + pos * S16, 0.2, r, 100 if pos in ACCENTS else 84)
        elif name in ("verse1", "verse2"):
            bass.add(t0, 0.9, r, 100)
            for beat in (1, 2, 3):
                for off in (0, 0.5, 0.75):
                    bass.add(t0 + beat + off, 0.2, r, 86)
        elif name.startswith("chorus"):
            for e in range(8):
                bass.add(t0 + e * 0.5, 0.45, r, 96)
        elif name == "bridge" and n >= 61:
            bass.add(t0, 3.9, r, 80)
bass.add(bar(4), 3.9, "D2", 70)             # under the intro's last bar

# ---- drums
def hit(t, note, vel):
    drums.add(t, 0.1, note, vel)


def fill(n, start_beat=2):
    t0 = bar(n) + start_beat
    count = int((4 - start_beat) / S16)
    for k in range(count):
        hit(t0 + k * S16, TOMS[min(3, k * 4 // count)], 96 + k)
        hit(t0 + k * S16, KICK, 90)


for name, first, harm in SECTIONS:
    for i, c in enumerate(harm):
        n, t0 = first + i, bar(first + i)
        last = i == len(harm) - 1
        if name in ("riff", "solo", "outro", "storm") or name.startswith("chorus"):
            for pos in range(16):
                hit(t0 + pos * S16, KICK, 104 if pos % 2 == 0 else 92)
            hit(t0 + 1, SNARE, 112)
            hit(t0 + 3, SNARE, 112)
            if name.startswith("chorus"):
                for e in range(8):
                    hit(t0 + e * 0.5, RIDE, 86)
                hit(t0, CRASH, 116)
            else:
                for k, pos in enumerate(ACCENTS):   # cymbals mark the 3+3+2
                    hit(t0 + pos * S16, CHINA if k % 3 == 0 else CRASH, 108)
        elif name in ("verse1", "verse2"):
            for beat in range(4):
                for off in (0, 0.5, 0.75):
                    hit(t0 + beat + off, KICK, 96)
                hit(t0 + beat, HAT, 84)
                hit(t0 + beat + 0.5, HAT, 70)
            hit(t0 + 1, SNARE, 110)
            hit(t0 + 3, SNARE, 110)
            if i % 4 == 0:
                hit(t0, CRASH, 112)
        elif name == "bridge":
            if n in (61, 62):                       # half time
                hit(t0, KICK, 96)
                hit(t0 + 2, SNARE, 104)
                for q in range(4):
                    hit(t0 + q, RIDE, 76)
            elif n in (63, 64):                     # snare roll builds
                for k in range(16):
                    hit(t0 + k * S16, SNARE, 60 + (n - 63) * 28 + k * 2)
                if n == 64:
                    for k in range(16):
                        hit(t0 + k * S16, KICK, 90)
        if last and name not in ("bridge", "intro", "outro", "storm"):
            fill(n)
# Intro: cymbal swell into bar 5
for k in range(16):
    hit(bar(4) + k * S16, RIDE, 40 + k * 4)
hit(bar(5), CRASH, 124)
hit(bar(5), CHINA, 110)

# ---- strings
prev = [P("D4"), P("F4"), P("A4")]
for name, first, harm in SECTIONS:
    for i, c in enumerate(harm):
        n, t0 = first + i, bar(first + i)
        r = root_in(c, P("D4"), P("C#5"))
        if name == "intro":
            if n < 4:                          # the storm: repeated sixteenths
                for pos in range(16):
                    for p in (r - 12, r, r + 12):
                        strings.add(t0 + pos * S16, 0.23, p, 52 + n * 10 + (12 if pos in ACCENTS else 0))
            else:                              # falling harmonic-minor run
                for k, p in enumerate(scale_run(P("D6"), 15, -1, HARMONIC) + [P("C#4")]):
                    strings.add(t0 + k * S16, 0.23, p, 100)
        elif name in ("riff", "solo", "outro"):
            if i % 4 == 3:                     # a falling run ends each cycle
                for k, p in enumerate(scale_run(P("A5"), 16, -1, HARMONIC)):
                    strings.add(t0 + k * S16, 0.23, p, 98)
            else:
                for pos in range(16):
                    v = 100 if pos in ACCENTS else 72
                    strings.add(t0 + pos * S16, 0.23, r, v)
                    strings.add(t0 + pos * S16, 0.23, r + 12, v)
        elif name in ("verse1", "verse2") or name.startswith("chorus") or name == "bridge":
            hi = P("G4") if name == "bridge" else P("A5")   # under the soprano
            v = voice(c, prev, P("D3") if name == "bridge" else P("D4"), hi)
            prev = v
            loud = 62 if name.startswith("verse") else 78 if name != "bridge" else 50
            if name == "bridge" and n < 61:
                continue
            for p in v:
                strings.add(t0, 3.95, p, loud)
            if name.startswith("chorus"):       # storm tremolo on the root
                for pos in range(16):
                    strings.add(t0 + pos * S16, 0.23, root_in(c, P("D5"), P("C#6")), 64)

# ---- brass: stabs on the riff's accents, chords in the chorus
prev = [P("F3"), P("A3"), P("D4")]
for name, first, harm in SECTIONS:
    for i, c in enumerate(harm):
        n, t0 = first + i, bar(first + i)
        v = voice(c, prev, P("F3"), P("F4"))
        prev = v
        if name in ("riff", "outro") and i % 2 == 0:
            for pos in (0, 3, 6):
                for p in v:
                    brass.add(t0 + pos * S16, 0.22, p, 112)
        elif name.startswith("chorus"):
            for half in (0, 2):
                for p in v:
                    brass.add(t0 + half, 1.9, p, 96)
        elif name == "storm":
            for p in v:
                brass.add(t0, 0.5, p, 110)

# ---- choir: melody on top, voiced below
CHORUS_TUNE = [
    (0, 1.5, "D5"), (1.5, 0.5, "C5"), (2, 2, "F5"),
    (4, 2, "F5"), (6, 2, "D5"),
    (8, 1.5, "C5"), (9.5, 0.5, "D5"), (10, 1, "C5"), (11, 1, "A4"),
    (12, 2, "G4"), (14, 2, "C5"),
    (16, 1.5, "Bb4"), (17.5, 0.5, "C5"), (18, 2, "D5"),
    (20, 2, "F5"), (22, 2, "D5"),
    (24, 2, "E5"), (26, 2, "C#5"),
    (28, 4, "A4"),
]


def choir_section(first, vel):
    choir.line(CHORUS_TUNE, offset=bar(first), vel=vel)
    for i, c in enumerate(CHORUS_H):
        t0 = bar(first + i)
        top = min(P(p) for s, d, p in CHORUS_TUNE if 4 * i <= s < 4 * i + 4)
        a = max([p for p in tones(c, P("G3"), P("C5")) if p <= top - 3] or [P("A3")])
        t = max([p for p in tones(c, P("C3"), P("G4")) if p <= a - 3] or [P("D3")])
        b = root_in(c, P("D2"), P("C#3"))
        for p in (a, t, b):
            choir.add(t0, 3.95, p, vel - 8)


for name in ("chorus1", "chorus2", "chorus3"):
    choir_section(SEC[name], 96 if name != "chorus3" else 106)
# Intro swell, verse 2 pads, bridge oohs
for p in ("D3", "A3", "D4", "F4"):
    choir.add(bar(1), 15.9, p, 70)
prev = [P("D3"), P("A3"), P("D4"), P("F4")]
for name in ("verse2", "bridge"):
    for n, c in section_bars(name):
        hi = P("A4") if name == "verse2" else P("F4")   # under the soprano
        v = voice(c, prev, P("C3"), hi)
        prev = v
        for p in v:
            choir.add(bar(n), 3.95, p, 62 if name == "verse2" else 54)

# ---- soprano: operatic theme in the verses, descant in choruses 2 and 3
VERSE_TUNE = [
    (0, 2, "A4"), (2, 2, "D5"),
    (4, 3, "F5"), (7, 1, "E5"),
    (8, 2, "D5"), (10, 2, "Bb4"),
    (12, 4, "A4"),
    (16, 1, "A4"), (17, 1, "D5"), (18, 1, "F5"), (19, 1, "A5"),
    (20, 2, "G5"), (22, 1, "F5"), (23, 1, "E5"),
    (24, 2, "D5"), (26, 2, "Bb4"),
    (28, 2, "C#5"), (30, 2, "A4"),
]
VERSE2_ENDING = [(24, 2, "Bb5"), (26, 1, "A5"), (27, 1, "G5"), (28, 4, "A5")]
DESCANT = [
    (0, 2, "F5"), (2, 2, "A5"), (4, 4, "Bb5"), (8, 4, "A5"),
    (12, 2, "G5"), (14, 2, "E5"), (16, 2, "G5"), (18, 2, "Bb5"),
    (20, 4, "F5"), (24, 2, "E5"), (26, 2, "A5"), (28, 4, "A5"),
]
soprano.line(VERSE_TUNE, offset=bar(SEC["verse1"]), vel=92)
soprano.line([n for n in VERSE_TUNE if n[0] < 24] + VERSE2_ENDING,
             offset=bar(SEC["verse2"]), vel=96)
soprano.line(DESCANT, offset=bar(SEC["chorus2"]), vel=96)
soprano.line(DESCANT, offset=bar(SEC["chorus3"]), vel=104)

# ---- bridge: Still Waiting returns in half time
for n in (57, 59, 61):
    low.add(bar(n), 7.9, "D2", 66)
low.add(bar(63), 7.9, "A2", 70)
STILL_WAITING = [                 # its solo-cello opening, then its English horn
    (0, 2, "A4"), (2, 1, "Bb4"), (3, 1, "A4"), (4, 2, "F4"), (6, 6, "G4"),
    (12, 2, "A4"), (14, 2, "Bb4"),
    (16, 1, "A4"), (17, 1, "G4"), (18, 1, "F4"), (19, 1, "E4"),
    (20, 2, "F4"), (22, 2, "E4"),
    (24, 8, "E4"),
]
soprano.line(STILL_WAITING, offset=bar(SEC["bridge"]), vel=78)
prev = [P("D3"), P("F3"), P("A3"), P("D4")]
for n, c in section_bars("bridge") + section_bars("chorus3"):
    v = voice(c, prev, P("C3"), P("D5"))
    prev = v
    for p in v:
        organ.add(bar(n), 3.95, p, 70 if n < 65 else 80)

# ---- lead guitar solo (bars 49-56) over the riff harmony
SOLO = []
t = 0
for p in ["A4", "D5", "F5", "A5", "D6", "A5", "F5", "D5"] * 2:      # Dm sweep
    SOLO.append((t, 0.24, p)); t += S16
for p in ["D5", "E5", "F5", "G5", "A5", "Bb5", "C#6"]:              # climb
    SOLO.append((t, 0.24, p)); t += S16
SOLO.append((t, 2.25, "D6", "slide")); t += 2.25
for p in ["F4", "Bb4", "D5", "F5", "Bb5", "F5", "D5", "Bb4"] * 2:   # Bb sweep
    SOLO.append((t, 0.24, p)); t += S16
for p in ["A5", "G5", "F5", "E5", "D5", "C#5", "D5", "E5"]:
    SOLO.append((t, 0.24, p)); t += S16
SOLO.append((t, 2, "E5", "slide")); t += 2
for p, n in (("A5", 8), ("D6", 8)):                                 # tremolo
    for k in range(n):
        SOLO.append((t, 0.24, p)); t += S16
SOLO += [(t, 2, "C6", "slide"), (t + 2, 2, "A5")]; t += 4
for p, n in (("Bb5", 8), ("D6", 8)):
    for k in range(n):
        SOLO.append((t, 0.24, p)); t += S16
SOLO += [(t, 2, "C#6", "slide"), (t + 2, 2, "A5")]; t += 4
assert t == 32
lead.line(SOLO, offset=bar(SEC["solo"]), vel=104)

# ---- timpani
for name, first, harm in SECTIONS:
    for i, c in enumerate(harm):
        n, t0 = first + i, bar(first + i)
        r = root_in(c, P("D2"), P("C#3"))
        if name in ("riff", "outro", "solo") or name.startswith("chorus"):
            timpani.add(t0, 0.9, r, 110)
            timpani.add(t0 + 2, 0.9, r, 96)
        elif name in ("verse1", "verse2") and i % 4 == 0:
            timpani.add(t0, 1.5, r, 96)
for k in range(48):                                  # intro roll on D
    timpani.add(bar(1) + 4 + k * S16, 0.24, "D2", 50 + k)
for k in range(32):                                  # bridge roll on A
    timpani.add(bar(63) + k * S16, 0.24, "A2", 50 + k * 2)

# ---- section dynamics (CC11)
QUIET = 0
gtr_level = [(0, 0), (bar(3) - 0.01, 0), (bar(3), 70), (bar(5), 118),
             (bar(57) - 0.01, 118), (bar(57), 0), (bar(63) - 0.01, 0),
             (bar(63), 80), (bar(65), 118), (END, 118)]
gtr_l.level = gtr_r.level = gtr_level
lead.level = [(0, 0), (bar(29), 112), (bar(33) - 0.01, 112), (bar(33), 0),
              (bar(49) - 0.01, 0), (bar(49), 116), (bar(57), 0), (END, 0)]
bass.level = [(0, 0), (bar(4), 80), (bar(5), 112), (END, 112)]
strings.level = [(0, 60), (bar(4), 108), (bar(5), 104), (bar(13), 86),
                 (bar(21), 100), (bar(57), 70), (bar(63), 100), (END, 104)]
brass.level = [(0, 108), (END, 108)]
choir.level = [(0, 30), (bar(4), 96), (bar(5), 70), (bar(21), 110),
               (bar(29), 80), (bar(41), 112), (bar(57), 76), (bar(65), 120),
               (END, 110)]
soprano.level = [(0, 0), (bar(13), 104), (bar(21), 100), (bar(57), 88),
                 (bar(65), 116), (END, 110)]
timpani.level = [(0, 100), (END, 100)]
drums.level = [(0, 110), (END, 110)]
organ.level = [(0, 0), (bar(57), 70), (bar(65), 96), (bar(73), 0), (END, 0)]
low.level = [(0, 0), (bar(57), 96), (bar(65), 0), (END, 0)]


# ---------------------------------------------------------------- render
def interp(points, t):
    if t <= points[0][0]:
        return points[0][1]
    for (a, va), (b, vb) in zip(points, points[1:]):
        if a <= t <= b:
            return va + (vb - va) * (t - a) / (b - a) if b > a else vb
    return points[-1][1]


def expression(track, t):
    level = interp(track.level, t)
    if not track.swell:
        return level
    for s, d, p, v in track.notes:
        if s <= t < s + d and d >= 1:
            f = (t - s) / d
            return level * (0.8 + 0.2 * math.sin(math.pi * min(1, f / 1.2)) ** 0.7)
    return level * 0.9


def bends(track):
    out = []
    for s, d, p, v in sorted(track.notes):
        if s in track.slides:                     # bend up a whole step
            for k in range(13):
                f = k / 12
                out.append((s + 0.35 * f, int(-8191 * (1 - f) ** 1.4)))
        if track.vibrato and d >= 1.5:
            t = s + 0.45
            while t < s + d - 0.1:
                ramp = min(1, (t - s - 0.45) / 0.4)
                out.append((t, int(700 * ramp * math.sin(2 * math.pi * 2.2 * (t - s)))))
                t += 1 / 24
            out.append((s + d - 0.05, 0))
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
    ev = [(0, 0, meta(0x03, "L'Été Indien, Presto".encode())),
          (0, 0, meta(0x58, bytes([4, 2, 24, 8]))),
          (0, 0, meta(0x59, bytes([0xFF, 1]))),
          (0, 0, meta(0x51, struct.pack(">I", int(60e6 / BPM))[1:]))]
    for name, first, harm in SECTIONS:
        ev.append((tick(bar(first)), 1, meta(0x06, name.title().encode())))
    ev.append((tick(END), 1, meta(0x06, b"Loop")))
    return chunk(ev)


def render(track, ch):
    ev = [(0, 0, meta(0x03, track.name.encode()))]
    notes = sorted(track.notes)
    for i, (s, d, p, v) in enumerate(notes):
        end = s + d
        for s2, d2, p2, v2 in notes[i + 1:]:
            if s2 > end + 0.01:
                break
            if p2 == p and s < s2:
                end = min(end, s2 - 0.01)
                break
        ev.append((tick(s), 3, bytes([0x90 | ch, p, v])))
        ev.append((tick(max(s + 0.02, end)), 2, bytes([0x80 | ch, p, 0])))
    if track is not drums:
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


# ---------------------------------------------------------------- Shreddage
# Versions of the three guitar parts for Shreddage 3.5 Stratus FREE (Kontakt).
# Stratus is a standard-tuned guitar (lowest note E2), so the rhythm parts are
# written a whole step up and the Kontakt instrument Tune is set to -2: the
# guitar plays in D standard and sounds at the original pitch. Articulations
# use the latching keyswitches from the library's default map.
KS = {"sus": P("C1"), "mute": P("C#1")}     # Kontakt calls these C0 and C#0
TUNE_UP = 2                                 # with Kontakt Tune at -2 st
STRAT_HI = P("E5")                          # high E string, 12th fret


def shreddage_rhythm(src):
    out = Track(src.name + " (Shreddage)")
    out.level = src.level
    current = None
    for (s, d, p, v), art in sorted(zip(src.notes, src.arts)):
        if art != current:
            out.add(max(0, s - 0.03), 0.05, KS[art], 100)
            current = art
        out.add(s, d, p + TUNE_UP, v)
    return out


def shreddage_lead(src):
    out = Track(src.name + " (Shreddage)", swell=src.swell)
    out.level, out.vibrato = src.level, src.vibrato
    solo0, solo1 = bar(SEC["solo"]), bar(SEC["bridge"])
    # The solo climbs past the 12th fret, so the whole solo drops an octave.
    drop = 12 if any(p > STRAT_HI for s, d, p, v in src.notes
                     if solo0 <= s < solo1) else 0
    out.add(0, 0.05, KS["sus"], 100)
    for s, d, p, v in src.notes:
        out.add(s, d, p - (drop if solo0 <= s < solo1 else 0), v)
    out.slides = set(src.slides)
    return out


def write_shreddage():
    folder = os.path.join(MIDI_DIR, "Parts", "Shreddage")
    os.makedirs(folder, exist_ok=True)
    parts = [(0, shreddage_rhythm(gtr_l)), (1, shreddage_rhythm(gtr_r)),
             (2, shreddage_lead(lead))]
    for ch, tr in parts:
        write(os.path.join(folder, "Ete Indien - %s.mid" % tr.name), [(ch, tr)])
        played = [n[2] for n in tr.notes if n[2] not in KS.values()]
        assert P("E2") <= min(played) and max(played) <= STRAT_HI, tr.name
        print("  %-28s range %d-%d" % (tr.name, min(played), max(played)))


def main():
    os.makedirs(os.path.join(MIDI_DIR, "Parts"), exist_ok=True)
    write_shreddage()
    chans = list(enumerate(TRACKS))
    write(OUT, chans)
    for ch, tr in chans:
        write(os.path.join(MIDI_DIR, "Parts", "Ete Indien - %s.mid" % tr.name),
              [(ch, tr)])
    secs = END * 60 / BPM
    print("wrote", os.path.normpath(OUT), "and", len(TRACKS), "parts")
    print("%d bars, %d:%02d" % (END // 4, secs // 60, secs % 60))
    for tr in TRACKS:
        lo = min(n[2] for n in tr.notes)
        hi = max(n[2] for n in tr.notes)
        print("  %-16s %4d notes  range %d-%d" % (tr.name, len(tr.notes), lo, hi))


if __name__ == "__main__":
    main()
