#!/usr/bin/env python3
"""Meetings | Cartyx. Music for entering the Boston church.

An original common-meter psalm tune, written in the style of the Bay Psalm
Book (1640), set against the low-cello drone and harp figure of Still Waiting.
D minor, 4/4, 56 BPM, about three and a half minutes, loops seamlessly.

Run:  python3 meetings/scripts/compose.py
Writes meetings/MIDI/Meetings.mid (one track per instrument, GM programs),
with a quiet church organ far in the background.

Times are in beats (quarter notes). C4 = MIDI 60.

Form (bars of 4/4):
  1-4    Intro      Low cello D pedal, open-fifth strings, Still Waiting harp figure
  5-16   Verse 1    Choir sings the psalm tune, quietly
  17-28  Verse 2    Solo cello takes the tune; violin answers in the second half
  29-36  Bridge     Violin quotes the Still Waiting English-horn line and climbs to the peak
  37-48  Verse 3    Violin above, cello below: the two "meet" around the tune
  49-52  Coda       Back to the D pedal and the harp figure, which leads back to bar 1
"""
import math
import os
import struct

PPQ = 480
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "MIDI", "Meetings.mid")

STEP = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
        "F#": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def P(name):
    return STEP[name[:-1]] + 12 * (int(name[-1]) + 1)


# ---------------------------------------------------------------- the tune
# Common meter (8.6.8.6), one note per syllable of
# "The Lord to me a shepherd is, want therefore shall not I..."
# Original melody: long first and last notes per line, stepwise, modal,
# with the leading tone only at the final cadence.
TUNE = [
    # line 1 (8)
    (0, 2, "D4"), (2, 1, "F4"), (3, 1, "E4"), (4, 1, "D4"), (5, 1, "F4"),
    (6, 1, "G4"), (7, 1, "A4"), (8, 4, "A4"),
    # line 2 (6)
    (12, 2, "A4"), (14, 1, "C5"), (15, 1, "Bb4"), (16, 2, "A4"), (18, 2, "G4"),
    (20, 4, "A4"),
    # line 3 (8)
    (24, 2, "F4"), (26, 1, "G4"), (27, 1, "A4"), (28, 1, "Bb4"), (29, 1, "A4"),
    (30, 1, "G4"), (31, 1, "F4"), (32, 4, "G4"),
    # line 4 (6)
    (36, 2, "A4"), (38, 1, "F4"), (39, 1, "E4"), (40, 2, "D4"), (42, 2, "C#4"),
    (44, 4, "D4"),
]

# Harmony, one chord per two beats across the 48-beat verse.
CHORD = {
    "Dm": (2, [2, 5, 9]), "F": (5, [5, 9, 0]), "Bb": (10, [10, 2, 5]),
    "C": (0, [0, 4, 7]), "Asus": (9, [9, 2, 4]), "A": (9, [9, 1, 4]),
    "Gm": (7, [7, 10, 2]), "Eb": (3, [3, 7, 10]),
}
VERSE_CHORDS = [
    "Dm", "F", "Bb", "C", "Dm", "Dm",
    "F", "C", "F", "C", "Asus", "A",
    "Dm", "C", "Bb", "Gm", "Eb", "C",
    "F", "Bb", "Gm", "A", "Dm", "Dm",
]
VERSE_LEN = 48

# Sections (absolute beats)
INTRO, V1, V2, BR, V3, CODA, END = 0, 16, 64, 112, 144, 192, 208

# Bridge harmony: (start, length, chord)
BRIDGE_CHORDS = [
    (112, 4, "Bb"), (116, 4, "F"), (120, 4, "Gm"), (124, 4, "Dm"),
    (128, 4, "Eb"), (132, 4, "Bb"), (136, 2, "Gm"), (138, 2, "C"),
    (140, 2, "Asus"), (142, 2, "A"),
]


def verse_harmony(start):
    return [(start + 2 * i, 2, c) for i, c in enumerate(VERSE_CHORDS)]


HARMONY = ([(INTRO, 16, "Dm")] + verse_harmony(V1) + verse_harmony(V2)
           + BRIDGE_CHORDS + verse_harmony(V3) + [(CODA, 16, "Dm")])


def merge(harmony):
    """Join repeated chords into one longer chord."""
    out = []
    for s, l, c in harmony:
        if out and out[-1][2] == c and out[-1][0] + out[-1][1] == s:
            out[-1] = (out[-1][0], out[-1][1] + l, c)
        else:
            out.append((s, l, c))
    return out


def tones(chord, lo, hi):
    pcs = CHORD[chord][1]
    return [p for p in range(lo, hi + 1) if p % 12 in pcs]


def nearest(cands, target, below=None, gap=0):
    if below is not None:
        cands = [c for c in cands if c <= below - gap] or cands
    return min(cands, key=lambda c: (abs(c - target), c))


def low_root(chord):
    """Root in the low cello's register, C2..B2, as in Still Waiting."""
    return 36 + (CHORD[chord][0] - 0) % 12


# ---------------------------------------------------------------- tracks
class Track:
    def __init__(self, name, program, volume, pan, reverb):
        self.name, self.program = name, program
        self.volume, self.pan, self.reverb = volume, pan, reverb
        self.notes = []       # (start, dur, pitch, vel)
        self.level = []       # (beat, 0-127) section dynamics
        self.swell = True     # shape each note with CC11

    def add(self, start, dur, pitch, vel):
        if isinstance(pitch, str):
            pitch = P(pitch)
        self.notes.append((start, dur, pitch, int(vel)))

    def line(self, notes, offset=0, transpose=0, vel=64):
        for s, d, p in notes:
            self.add(s + offset, d, P(p) + transpose, vel)


low = Track("Low Cello", 42, 100, 68, 42)
choir = Track("Choir", 52, 92, 64, 72)
cello = Track("Solo Cello", 42, 106, 56, 55)
violin = Track("Solo Violin", 40, 100, 74, 58)
strings = Track("Strings", 48, 80, 66, 62)
harp = Track("Concert Harp", 46, 96, 46, 60)
horns = Track("French Horns", 60, 76, 82, 64)
organ = Track("Church Organ", 19, 64, 58, 80)
boys = Track("Boys Choir", 52, 90, 60, 78)
triangle = Track("Triangle", 0, 90, 70, 70)   # MIDI channel 10, GM percussion
TRACKS = [low, choir, cello, violin, strings, harp, horns, organ, boys, triangle]
assert TRACKS.index(triangle) == 9            # channel 10 is the drum channel
choir.swell = strings.swell = harp.swell = horns.swell = organ.swell = False
boys.swell = triangle.swell = False

# ---- Low cello: the Still Waiting drone. Long bows, roots only, D pedal
# through intro and coda and under the opening of each verse.
for s, l, c in merge(HARMONY):
    if s < V1 or s >= CODA:
        # Still Waiting's pedal with a fifth under it now and then
        for t in range(s, s + l, 8):
            low.add(t, 6, "D2", 58)
            low.add(t + 6, 2, "A2" if t % 16 == 0 else "D2", 44)
    else:
        low.add(s, l, low_root(c), 52 if s < BR else 62)

# ---- Choir. Verse 1: SATB with the tune in the soprano.
def satb(start, sop_line, vel):
    for s, d, p in sop_line:
        choir.add(start + s, d - 0.03, p, vel)
    prev_a, prev_t = P("A3"), P("F3")
    first = sop_line[0][0]
    for s, l, c in merge([h for h in verse_harmony(0) if h[0] >= first]):
        sop = max(P(p) for ss, dd, p in sop_line if ss <= s < ss + dd or ss == s) \
            if any(ss <= s < ss + dd for ss, dd, p in sop_line) else P("D4")
        a = nearest(tones(c, P("G3"), P("D5")), prev_a, below=sop, gap=2)
        t = nearest(tones(c, P("C3"), P("G4")), prev_t, below=a, gap=3)
        b = CHORD[c][0] + 48 if CHORD[c][0] + 48 <= P("G3") else CHORD[c][0] + 36
        for p in (a, t, b):
            choir.add(start + s, l - 0.03, p, vel - 8)
        prev_a, prev_t = a, t


satb(V1, TUNE, 58)

# Verse 2 and the bridge: wordless pads, voiced close and smooth.
def pads(harmony, vel, top=("A4", "E5"), with_sop=True):
    prev = [P("D3"), P("A3"), P("F4"), P("A4")]
    for s, l, c in merge(harmony):
        b = CHORD[c][0] + 48 if CHORD[c][0] + 48 <= P("G3") else CHORD[c][0] + 36
        t = nearest(tones(c, P("C3"), P("G4")), prev[1])
        a = nearest(tones(c, P("G3"), P("D5")), prev[2])
        if a <= t:
            a = nearest(tones(c, t + 3, P("D5")), prev[2])
        voices = [b, t, a]
        if with_sop:
            sp = nearest(tones(c, P(top[0]), P(top[1])), prev[3])
            if sp <= a:
                sp = nearest(tones(c, a + 3, P(top[1]) + 2), prev[3])
            voices.append(sp)
        for p in voices:
            choir.add(s, l - 0.05, p, vel)
        prev = voices + [prev[3]] * (4 - len(voices))


choir.add(8, 8, "D3", 38)            # a hum enters at the end of the intro
choir.add(8, 8, "A3", 36)
pads(verse_harmony(V2), 46, with_sop=False)
pads(BRIDGE_CHORDS, 64)
pads(verse_harmony(V3)[:18], 42, with_sop=False)
# The full choir rejoins for the last line of the tune in verse 3.
satb(V3, [n for n in TUNE if n[0] >= 36], 50)
# Coda: open D with the ninth and no third, left hanging like Still Waiting.
for p in ("D3", "A3", "E4", "A4"):
    choir.add(CODA, 14, p, 40)

# ---- Solo cello, verse 2: the tune an octave down, freer, with sighs.
CELLO_V2 = [
    (0.5, 1.5, "D3"), (2, 1.5, "F3"), (3.5, 0.5, "E3"), (4, 1, "D3"),
    (5, 0.5, "F3"), (5.5, 0.5, "G3"), (6, 1, "A3"), (7, 1, "Bb3"),
    (8, 3, "A3"), (11, 1, "G3"),
    (12, 2, "A3"), (14, 1, "C4"), (15, 1, "D4"), (16, 2, "C4"),
    (18, 1, "Bb3"), (19, 1, "G3"), (20, 4, "A3"),
    (24, 1.5, "F3"), (25.5, 0.5, "E3"), (26, 1, "G3"), (27, 1, "A3"),
    (28, 1.5, "Bb3"), (29.5, 0.5, "A3"), (30, 1, "G3"), (31, 1, "F3"),
    (32, 3, "G3"), (35, 1, "E3"),
    (36, 2, "A3"), (38, 1, "F3"), (39, 1, "E3"), (40, 2, "D3"),
    (42, 1.5, "C#3"), (43.5, 0.5, "E3"), (44, 4, "D3"),
]
cello.line(CELLO_V2, offset=V2, vel=70)

# Bridge: the cello holds a slow inner line under the violin.
CELLO_BR = [
    (112, 4, "F3"), (116, 4, "A3"), (120, 4, "Bb3"), (124, 4, "A3"),
    (128, 4, "G3"), (132, 4, "F3"), (136, 2, "G3"), (138, 2, "E3"),
    (140, 2, "D3"), (142, 2, "C#3"),
]
cello.line(CELLO_BR, vel=66)

# Verse 3: cello counterline below the violin's tune, ending on the third.
CELLO_V3 = [
    (0, 4, "A3"), (4, 2, "Bb3"), (6, 2, "C4"), (8, 4, "A3"),
    (12, 2, "C4"), (14, 2, "E3"), (16, 2, "F3"), (18, 2, "E3"),
    (20, 2, "D3"), (22, 2, "C#3"),
    (24, 2, "D3"), (26, 2, "E3"), (28, 2, "F3"), (30, 2, "Bb3"),
    (32, 4, "Bb3"),
    (36, 2, "A3"), (38, 2, "F3"), (40, 2, "G3"), (42, 2, "E3"), (44, 4, "F3"),
]
cello.line(CELLO_V3, offset=V3, vel=62)

# ---- Solo violin. Verse 2, second half: a high answer to the cello.
VIOLIN_V2 = [
    (24, 2, "F5"), (26, 2, "E5"), (28, 2, "D5"), (30, 2, "D5"),
    (32, 3, "Eb5"), (35, 1, "E5"), (36, 2, "F5"), (38, 2, "D5"),
    (40, 2, "Bb4"), (42, 2, "A4"), (44, 4, "A4"),
]
violin.line(VIOLIN_V2, offset=V2, vel=56)

# Bridge: climbs, quotes Still Waiting's English horn (A Bb A G F E F),
# peaks on Bb5 and falls to the dominant.
VIOLIN_BR = [
    (112, 1.5, "D5"), (113.5, 0.5, "C5"), (114, 2, "D5"),
    (116, 1, "F5"), (117, 1, "E5"), (118, 2, "C5"),
    (120, 3, "D5"), (123, 1, "F5"),
    (124, 1, "A5"), (125, 0.5, "Bb5"), (125.5, 0.5, "A5"), (126, 0.5, "G5"),
    (126.5, 0.5, "F5"), (127, 0.5, "E5"), (127.5, 0.5, "F5"),
    (128, 2, "G5"), (130, 1, "F5"), (131, 1, "Eb5"),
    (132, 2, "Bb5"), (134, 1, "A5"), (135, 1, "F5"),
    (136, 2, "G5"), (138, 1, "F5"), (139, 1, "E5"),
    (140, 2, "E5"), (142, 2, "C#5"),
]
violin.line(VIOLIN_BR, vel=72)

# Triangle: one open-triangle strike on beat 3 of each bar, from bar 1
# through bar 16 (intro and verse 1), then the four bars of the coda.
# GM note 81 is Open Triangle.
TRIANGLE_BEAT = 3                     # 1-4; change to 4 to strike on beat 4
TRIANGLE_NOTE = 81
# Builds through the intro, sits under the choir, eases off by bar 16.
TRIANGLE_OPENING = (64, 70, 72, 74) + (66,) * 8 + (62, 60, 58, 56)
for bar, vel in enumerate(TRIANGLE_OPENING):
    triangle.add(INTRO + 4 * bar + TRIANGLE_BEAT - 1, 1, TRIANGLE_NOTE, vel)
for bar, vel in zip(range(4), (70, 64, 56, 48)):   # dies away into the loop
    triangle.add(CODA + 4 * bar + TRIANGLE_BEAT - 1, 1, TRIANGLE_NOTE, vel)

# Boys choir: the violin's bridge line, sung in unison with it on "aah".
# Notes join legato inside a breath; a short gap opens before each new phrase.
BREATHS = (116, 120, 124, 128, 132, 136, 140)
for i, (s, d, p) in enumerate(VIOLIN_BR):
    end = s + d
    nxt = VIOLIN_BR[i + 1][0] if i + 1 < len(VIOLIN_BR) else None
    if nxt in BREATHS:
        end = nxt - 0.2
    elif nxt is not None:
        end = nxt + 0.04
    boys.add(s, end - s, p, 62)

# Verse 3: the tune itself, an octave up, slightly delayed at line starts.
VIOLIN_V3 = []
for s, d, p in TUNE:
    if s in (12, 36):           # lean into the line openings
        VIOLIN_V3.append((s + 0.25, d - 0.25, p))
    else:
        VIOLIN_V3.append((s, d, p))
violin.line(VIOLIN_V3, offset=V3, transpose=12, vel=60)

# ---- Strings: sustained chords. Thin in verse 1 and 3, full in the bridge.
def string_pad(harmony, vel, lo="D3", hi="A4", voices=3):
    prev = [P("D3"), P("A3"), P("F4"), P("A4")][:voices]
    for s, l, c in merge(harmony):
        ch = []
        for v in prev:
            cand = [p for p in tones(c, P(lo), P(hi)) if p not in ch]
            ch.append(nearest(cand, v))
        for p in ch:
            strings.add(s, l - 0.05, p, vel)
        prev = sorted(ch)


# Intro and coda: open fifths, as in Still Waiting
for t in (INTRO, CODA):
    strings.add(t, 15.9, "D3", 36)
    strings.add(t + 0.2, 15.7, "A3", 32)
strings.add(INTRO + 4, 11.8, "D4", 32)
string_pad(verse_harmony(V1), 36, voices=2)
string_pad(verse_harmony(V2), 44, voices=3)
string_pad(BRIDGE_CHORDS, 56, lo="D3", hi="D5", voices=4)
string_pad(verse_harmony(V3), 38, voices=2)

# ---- Harp: the Still Waiting figure (E4, A3, D3 falling) at the seams.
def harp_figure(t, vel, top="E4", mid="A3", bottom="D3"):
    harp.add(t + 0.12, 2.3, top, vel)
    harp.add(t + 1.14, 2.4, mid, vel + 4)
    harp.add(t + 2.13, 1.8, bottom, vel - 8)


for t, v in [(0, 64), (8, 58), (CODA, 56), (CODA + 8, 46)]:
    harp_figure(t, v)
# Phrase ends in verses 1 and 3, spelled to fit each cadence chord.
for rel, notes in [(8, ("D4", "A3", "D3")), (20, ("E4", "A3", "E3")),
                   (32, ("G4", "Bb3", "G3")), (44, ("D4", "A3", "D3"))]:
    harp_figure(V1 + rel, 44, *notes)
    harp_figure(V3 + rel, 40, *notes)

# ---- Horns: only at the height of the bridge.
for s, l, ps in [(128, 4, ("G3", "Bb3")), (132, 4, ("F3", "D4")),
                 (136, 2, ("G3", "D4")), (138, 2, ("G3", "E4")),
                 (140, 2, ("A3", "D4")), (142, 2, ("A3", "C#4"))]:
    for p in ps:
        horns.add(s, l - 0.05, p, 54)

# ---- Church organ: very quiet hymn chords far back in the room, kept below
# the tune and above the low cello so it never muddies the drone.
def organ_pad(harmony, vel, voices=3, lo="A2", hi="D4"):
    prev = [P("D3"), P("A3"), P("D4"), P("F4")][:voices]
    for s, l, c in merge(harmony):
        ch = []
        for v in prev:
            cand = [p for p in tones(c, P(lo), P(hi)) if p not in ch]
            ch.append(nearest(cand, v))
        for p in ch:
            organ.add(s, l - 0.08, p, vel)
        prev = sorted(ch)


organ_pad(verse_harmony(V1), 44)
organ_pad(verse_harmony(V2), 40)
organ_pad(BRIDGE_CHORDS, 48, voices=4, hi="A4")
organ_pad(verse_harmony(V3), 42)
for p in ("D3", "A3", "D4"):           # coda: an open fifth that fades away
    organ.add(CODA, 13.5, p, 38)

# ---- Section dynamics (CC11 targets, linearly joined)
low.level = [(0, 70), (16, 66), (64, 72), (112, 84), (132, 98), (144, 74),
             (188, 62), (192, 70), (206, 60), (208, 70)]
choir.level = [(0, 0), (8, 40), (16, 70), (60, 74), (64, 62), (112, 74),
               (132, 108), (144, 64), (180, 76), (192, 66), (206, 30), (208, 0)]
cello.level = [(0, 0), (64, 82), (100, 96), (112, 76), (132, 92), (144, 80),
               (192, 60), (208, 0)]
violin.level = [(0, 0), (88, 70), (112, 78), (132, 112), (144, 84), (180, 90),
                (192, 64), (208, 0)]
strings.level = [(0, 52), (16, 58), (64, 70), (112, 80), (132, 104),
                 (144, 62), (192, 52), (206, 34), (208, 52)]
harp.level = [(0, 110), (208, 110)]
horns.level = [(0, 0), (126, 20), (132, 92), (140, 70), (144, 0), (208, 0)]
triangle.level = [(0, 110), (208, 110)]
boys.level = [(0, 0), (111.5, 0), (112.5, 66), (124, 80), (132, 100),
              (140, 86), (144, 60), (144.5, 0), (208, 0)]
organ.level = [(0, 0), (14, 0), (18, 46), (60, 50), (64, 40), (112, 46),
               (132, 60), (144, 44), (180, 50), (192, 40), (205, 0), (208, 0)]

# Tempo: a gentle ritardando into the coda.
TEMPO = [(0, 56), (186, 54), (188, 52), (190, 50), (192, 52)]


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
    # Bow shape: lean in, swell to 60% of the note, ease off at the end.
    for s, d, p, v in track.notes:
        if s <= t < s + d and d >= 1:
            f = (t - s) / d
            shape = math.sin(math.pi * min(1, f / 1.2)) ** 0.7
            return level * (0.72 + 0.28 * shape)
    return level * 0.8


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
    ev = [(0, 0, meta(0x03, b"Meetings")),
          (0, 0, meta(0x58, bytes([4, 2, 24, 8]))),
          (0, 0, meta(0x59, bytes([0xFF, 1])))]          # D minor
    for b, bpm in TEMPO:
        ev.append((tick(b), 1, meta(0x51, struct.pack(">I", int(60e6 / bpm))[1:])))
    ev.append((tick(END), 2, meta(0x06, b"Loop")))
    for b, name in [(INTRO, "Intro"), (V1, "Verse 1 - Choir"),
                    (V2, "Verse 2 - Cello"), (BR, "Bridge"),
                    (V3, "Verse 3 - Violin and Cello"), (CODA, "Coda")]:
        ev.append((tick(b), 1, meta(0x06, name.encode())))
    return chunk(ev)


def render(track, ch, mixer=True):
    # mixer=False leaves out program, volume, pan and reverb. In Logic,
    # CC7 and CC10 in a region move the channel fader and pan knob on every
    # play, overriding what the user sets, so the drag-in parts skip them.
    ev = [(0, 0, meta(0x03, track.name.encode()))]
    if mixer:
        ev += [(0, 1, bytes([0xC0 | ch, track.program])),
               (0, 1, bytes([0xB0 | ch, 7, track.volume])),
               (0, 1, bytes([0xB0 | ch, 10, track.pan])),
               (0, 1, bytes([0xB0 | ch, 91, track.reverb]))]
    # Release a repeated pitch just before it is struck again.
    notes = sorted(track.notes)
    for i, (s, d, p, v) in enumerate(notes):
        end = s + d
        for s2, d2, p2, v2 in notes[i + 1:]:
            if p2 == p and s2 < end + 0.01 and s2 > s:
                end = s2 - 0.02
                break
        ev.append((tick(s), 3, bytes([0x90 | ch, p, max(1, min(127, v))])))
        ev.append((tick(end), 2, bytes([0x80 | ch, p, 0])))
    prev = None
    t = 0.0
    while t <= END:
        val = int(round(max(0, min(127, expression(track, t)))))
        if val != prev:
            ev.append((tick(t), 1, bytes([0xB0 | ch, 11, val])))
            prev = val
        t += 0.125
    return chunk(ev)


def main():
    body = conductor() + b"".join(render(tr, i) for i, tr in enumerate(TRACKS))
    header = b"MThd" + struct.pack(">IHHH", 6, 1, len(TRACKS) + 1, PPQ)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(header + body)
    secs = sum((min(nb, END) - b) * 60 / bpm
               for (b, bpm), (nb, _) in zip(TEMPO, TEMPO[1:] + [(END, 0)]))
    print("wrote", os.path.normpath(OUT))
    # One file per part, on the same tempo map, to drag into an existing
    # Logic project at bar 1 without replacing the sounds already chosen there.
    parts = os.path.join(os.path.dirname(OUT), "Parts")
    os.makedirs(parts, exist_ok=True)
    for i, tr in enumerate(TRACKS):
        path = os.path.join(parts, "Meetings - %s.mid" % tr.name)
        with open(path, "wb") as f:
            f.write(b"MThd" + struct.pack(">IHHH", 6, 1, 2, PPQ)
                    + conductor() + render(tr, i, mixer=False))
    print("wrote", len(TRACKS), "single-part files to", os.path.normpath(parts))
    print("%d bars, %d:%02d" % (END // 4, secs // 60, secs % 60))
    for tr in TRACKS:
        lo = min(n[2] for n in tr.notes)
        hi = max(n[2] for n in tr.notes)
        print("  %-13s %3d notes  range %d-%d" % (tr.name, len(tr.notes), lo, hi))


if __name__ == "__main__":
    main()
