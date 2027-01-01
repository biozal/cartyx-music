#!/usr/bin/env python3
"""Nouveaux Départs | Cartyx. "New beginnings": the looping scene for arriving
in Boston and walking its streets.

A gentle waltz in A-flat major for piano, classical guitar, cello and violin,
in the manner of a Brahms piano waltz: a singing tune in thirds and sixths
over a lilting bass, with the guitar rocking under it. The main theme is
original.

The Boston hook is "Chester" by William Billings (Boston, 1770), printed in
The New-England Psalm-Singer and sung as the anthem of the Revolution. It's
public domain. Here it's recast from common time into a waltz, keeping its
notes. The tune was checked against the Cyber Hymnal score on hymnary.org
(incipit 56715 61765 55556).

120 BPM, 3/4. 96 bars, 2:24. Bar 96 leads straight back to bar 1.

Run:  python3 nouveaux-departs/scripts/compose.py
Writes MIDI/Nouveaux Departs.mid (all parts) and MIDI/Parts/ (one file per
part). Neither sets volume, pan or reverb, so Logic's faders stay where you
put them. Balance is carried by CC11 (expression) and velocity instead.

Times are in beats (quarter notes). C4 = MIDI 60. Every part is written at
sounding pitch: piano, guitar, cello and violin patches in Logic play at the
key struck. There's no bass patch (see docs/writing-midi-for-logic.md).

The piano and guitar carry every tune. The cello and violin stay in the
background, holding long soft chord tones.

Form:
  1-4    Intro      Guitar rocks alone, the piano joins
  5-20   Theme      Piano sings the theme over the guitar; cello enters soft
  21-36  Theme      Guitar sings the theme; the piano accompanies
  37-52  Chester    Billings' Chester on the piano, in thirds; guitar oom-pah
  53-68  Interlude  Guitar sings the theme in D-flat; the piano recalls
                    Chester, then the harmony turns back toward A-flat
  69-84  Theme      Piano and guitar sing the theme together
  85-96  Coda       Chester's last line and its opening on the piano, then
                    the intro vamp on the guitar, back to bar 1
"""
import os
import random
import struct

PPQ = 480
BPM = 120
TITLE = "Nouveaux Départs"
FILE_NAME = "Nouveaux Departs"      # file names leave out the accent
HERE = os.path.dirname(os.path.abspath(__file__))
MIDI_DIR = os.path.join(HERE, "..", "MIDI")
OUT = os.path.join(MIDI_DIR, FILE_NAME + ".mid")

STEP = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
        "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10,
        "B": 11}


def P(name):
    return STEP[name[:-1]] + 12 * (int(name[-1]) + 1)


BARS = 96
END = BARS * 3


def bar(n):
    """Start beat of bar n (1-based). bar(97) is the end."""
    return (n - 1) * 3


# ---------------------------------------------------------------- harmony
# Chord: (root pitch class, chord pitch classes).
CHORDS = {
    "Ab": ("Ab", "Ab C Eb"), "Db": ("Db", "Db F Ab"), "Eb7": ("Eb", "Eb G Bb Db"),
    "Fm": ("F", "F Ab C"), "Bbm7": ("Bb", "Bb Db F Ab"), "Eb": ("Eb", "Eb G Bb"),
    "Ab/Eb": ("Eb", "Ab C Eb"), "Bb7": ("Bb", "Bb D F Ab"), "Fm7": ("F", "F Ab C Eb"),
    "Cm": ("C", "C Eb G"), "Gb": ("Gb", "Gb Bb Db"), "Ab7": ("Ab", "Ab C Eb Gb"),
    "Ebm7": ("Eb", "Eb Gb Bb Db"), "Bbm": ("Bb", "Bb Db F"), "C7": ("C", "C E G Bb"),
    "Db/Ab": ("Ab", "Db F Ab"), "Dbmaj7": ("Db", "Db F Ab C"),
}


def pcs(chord):
    return [STEP[n] for n in CHORDS[chord][1].split()]


def root(chord):
    return STEP[CHORDS[chord][0]]


# One entry per bar: a chord name, or a tuple of three (one per beat).
# Bar 8 is a cadential six-four: the tune's C leans over A-flat on Eb in the
# bass, then falls to B-flat as the chord becomes Eb7.
THEME_CHORDS = ["Ab", "Ab", "Db", "Eb7", "Eb7", "Fm", "Bbm7",
                ("Ab/Eb", "Ab/Eb", "Eb7"),
                "Ab", "Ab", "Fm", "Db", "Ab/Eb", "Eb7", "Eb7", "Ab"]


def chester_chords(I, IV, V, ii):
    """Chester's harmony, one entry per waltz bar, from its hymn setting."""
    return [(I, I, V), I, (IV, IV, V), V,
            I, I, ii, V,
            I, (I, I, V), (I, I, V), I,
            (I, I, IV), (IV, V, V), (IV, IV, V), I]


HARMONY = {}


def set_harmony(first_bar, chords):
    for i, c in enumerate(chords):
        HARMONY[first_bar + i] = c if isinstance(c, tuple) else (c, c, c)


set_harmony(1, ["Ab", "Db/Ab", "Ab", "Eb7"])
set_harmony(5, THEME_CHORDS)
set_harmony(21, THEME_CHORDS)
set_harmony(37, chester_chords("Eb", "Ab", "Bb7", "Fm7"))
set_harmony(53, ["Db", "Db", "Gb", "Ab7", "Ab7", "Bbm", "Ebm7",
                  ("Db/Ab", "Db/Ab", "Ab7")])
set_harmony(61, chester_chords("Db", "Gb", "Ab7", "Ebm7")[:4])
set_harmony(65, ["Bbm7", "Bbm7", "Eb7", "Eb7"])
set_harmony(69, THEME_CHORDS)
set_harmony(85, chester_chords("Ab", "Db", "Eb7", "Bbm7")[12:])
set_harmony(89, chester_chords("Ab", "Db", "Eb7", "Bbm7")[:4])
set_harmony(93, ["Ab", "Db/Ab", "Ab", "Eb7"])
assert sorted(HARMONY) == list(range(1, BARS + 1))


def chord_at(t):
    n = int(t // 3) + 1
    return HARMONY[n][int(t % 3)]


SECTIONS = [(1, "Intro"), (5, "Theme"), (21, "Theme: Guitar"), (37, "Chester"),
            (53, "Interlude"), (69, "Theme: Together"), (85, "Coda"),
            (97, "Loop")]


# ---------------------------------------------------------------- melodies
# (beat offset, duration, pitch). The theme starts on bar 1 of its section.
THEME = [
    (0, 2, "C5"), (2, 1, "Db5"),
    (3, 1.5, "Eb5"), (4.5, .5, "F5"), (5, 1, "Eb5"),
    (6, 2, "Db5"), (8, 1, "C5"),
    (9, 3, "Bb4"),
    (12, 2, "Db5"), (14, 1, "Eb5"),
    (15, 1.5, "F5"), (16.5, .5, "G5"), (17, 1, "F5"),
    (18, 1, "Eb5"), (19, 1, "F5"), (20, 1, "Db5"),
    (21, 2, "C5"), (23, 1, "Bb4"),
    (24, 2, "C5"), (26, 1, "Db5"),
    (27, 1.5, "Eb5"), (28.5, .5, "F5"), (29, 1, "Eb5"),
    (30, 2, "Ab5"), (32, 1, "G5"),
    (33, 3, "F5"),
    (36, 1, "Eb5"), (37, 1, "Db5"), (38, 1, "C5"),
    (39, 1.5, "Db5"), (40.5, .5, "C5"), (41, 1, "Bb4"),
    (42, 1.5, "Bb4"), (43.5, .5, "Ab4"), (44, 1, "G4"),
    (45, 3, "Ab4"),
]
PICKUP = (-1, 1, "Eb5")     # beat 3 of the bar before the theme

# Chester (William Billings, 1770) in scale degrees, recast as a waltz: one
# 3/4 bar for each bar of the hymn. Degree 1 is the tonic, 8 the octave
# above, 0 the leading note below. (beat offset, duration, degree)
CHESTER = [
    (0, 1.5, 5), (1.5, .5, 6), (2, 1, 7),           # Let ty-rants
    (3, 2, 8), (5, 1, 5),                           # shake their
    (6, 1, 6), (7, 1, 8), (8, .5, 7), (8.5, .5, 6),  # i-ron
    (9, 3, 5),                                      # rod
    (12, 1.5, 5), (13.5, .5, 5), (14, 1, 5),        # And slav-'ry
    (15, .5, 5), (15.5, .5, 6), (16, .5, 5), (16.5, .5, 4), (17, 1, 3),
    (18, 1, 4), (19, .5, 3), (19.5, .5, 2), (20, 1, 1),
    (21, 3, 2),                                     # chains
    (24, 1.5, 5), (25.5, .5, 6), (26, 1, 6),        # We fear them
    (27, 1.5, 5), (28.5, .5, 6), (29, 1, 7),        # not, we trust
    (30, 1, 8), (31, .5, 5), (31.5, .5, 6), (32, 1, 7),
    (33, 3, 8),                                     # God
    (36, 1.5, 8), (37.5, .5, 7), (38, .5, 6), (38.5, .5, 5),  # New Eng-land's
    (39, .25, 6), (39.25, .25, 5), (39.5, .25, 4), (39.75, .25, 3),
    (40, 1, 2), (41, 1, 5),
    (42, 1, 1), (43, 1, 4), (44, .5, 3), (44.5, .5, 2),   # for-ev-er
    (45, 3, 1),                                     # reigns
]

MAJOR = [0, 2, 4, 5, 7, 9, 11]


def degree_pitch(tonic, deg):
    """Scale degree of a major key to a pitch; tonic is the pitch of degree 1."""
    octave, i = divmod(deg - 1, 7)
    return tonic + 12 * octave + MAJOR[i]


def chester(tonic, first=0, last=16):
    """Chester's notes for bars first..last-1 of the tune, as (beat, dur, pitch)
    with beats counted from the start of bar `first`."""
    out = []
    for s, d, deg in CHESTER:
        if first * 3 <= s < last * 3:
            out.append((s - first * 3, d, degree_pitch(tonic, deg)))
    return out


AB_SCALE = [(STEP["Ab"] + i) % 12 for i in MAJOR]
DB_SCALE = [(STEP["Db"] + i) % 12 for i in MAJOR]


def third_below(p, scale=AB_SCALE):
    """The diatonic note a third below p."""
    q = p - 3
    while q % 12 not in scale:
        q -= 1
    return q if p - q in (3, 4) else p - 3


def under(p, t):
    """The harmony note for p at beat t: the highest tone of the chord there
    that lies a third to a sixth below p, so the doubling always fits the
    chord. Falls back to the diatonic third."""
    ch = pcs(chord_at(t % END))
    for q in range(p - 3, p - 10, -1):
        if q % 12 in ch:
            return q
    return third_below(p)


def transpose(line, semis):
    return [(s, d, p + semis) for s, d, p in line]


def pitched(line):
    return [(s, d, P(p) if isinstance(p, str) else p) for s, d, p in line]


# ---------------------------------------------------------------- tracks
class Track:
    def __init__(self, name, volume, ring=0.0, swell=False):
        self.name, self.volume, self.ring, self.swell = name, volume, ring, swell
        self.notes = []
        self.level = [(0, 100), (END, 100)]

    def add(self, start, dur, pitch, vel):
        if isinstance(pitch, str):
            pitch = P(pitch)
        dur = min(dur, END - start)
        self.notes.append((start, dur, pitch, int(vel)))

    def line(self, notes, offset, vel, accent=True):
        for s, d, p in pitched(notes):
            v = vel + (6 if accent and d >= 2 else 0)
            self.add(offset + s, d, p, v)


violin = Track("Violin", 100, swell=True)
cello = Track("Cello", 100, swell=True)
piano = Track("Piano", 100, ring=0.2)
guitar = Track("Classical Guitar", 104, ring=0.4)
TRACKS = [piano, guitar, cello, violin]


def voicing(chord, lo, hi):
    return [p for p in range(lo, hi + 1) if p % 12 in pcs(chord)]


def bass_note(chord, lo):
    r = root(chord)
    return lo + (r - lo) % 12


# ---------------------------------------------------------------- helpers
def guitar_rock(first, last, vel):
    """Fingerstyle waltz: the thumb takes the bass on 1, the fingers rock
    through the chord in eighths above it."""
    for n in range(first, last):
        t0 = bar(n)
        c1, c2, c3 = HARMONY[n]
        b = bass_note(c1, P("E2"))
        guitar.add(t0, 3 if c3 == c1 else 2, b, vel + 6)
        up = [p for p in voicing(c1, P("G3"), P("G4"))][:3]
        up3 = [p for p in voicing(c3, P("G3"), P("G4"))][:3]
        pattern = [(1, up[0]), (1.5, up[1]), (2, up3[2]), (2.5, up3[1])]
        for off, p in pattern:
            guitar.add(t0 + off, min(1.0, 3 - off), p, vel - 8)
        if c3 != c1:          # a new chord on beat 3 gets its own bass
            guitar.add(t0 + 2, 1, bass_note(c3, P("E2")) + 12, vel - 6)


def guitar_oompah(first, last, vel):
    """Bass on 1, a soft three-note chord on 2 and 3, as in a street waltz."""
    for n in range(first, last):
        t0 = bar(n)
        c1, c2, c3 = HARMONY[n]
        guitar.add(t0, 2, bass_note(c1, P("E2")), vel + 4)
        for beat, c in ((1, c2), (2, c3)):
            ch = voicing(c, P("Ab3"), P("F4"))[:3]
            for i, p in enumerate(ch):
                guitar.add(t0 + beat + i * 0.015, 0.9, p, vel - 10)


def guitar_melody(line, offset, vel, thirds=True):
    """The guitar sings the tune, with a third or sixth under its long notes."""
    for s, d, p in pitched(line):
        v = vel + (6 if d >= 2 else 0)
        guitar.add(offset + s, d, p, v)
        if thirds and d >= 2:
            guitar.add(offset + s + 0.02, d, under(p, offset + s), v - 16)


def piano_waltz(first, last, vel, bass=True, lo="Ab3", hi="Ab4"):
    """Left hand: bass octave on 1, chords on 2 and 3 in the middle."""
    for n in range(first, last):
        t0 = bar(n)
        c1, c2, c3 = HARMONY[n]
        if bass:
            b = bass_note(c1, P("Ab1"))
            d = 2.5 if c3 == c1 else 2
            piano.add(t0, d, b, vel + 4)
            piano.add(t0, d, b + 12, vel - 4)
        for beat, c in ((1, c2), (2, c3)):
            for p in voicing(c, P(lo), P(hi))[:3]:
                piano.add(t0 + beat, 0.8, p, vel - 12)


def piano_melody(line, offset, vel):
    piano.line(line, offset, vel)


def piano_thirds(line, offset, vel, shortest=0.0):
    """Right hand plays under the tune in thirds and sixths, as Brahms does."""
    for s, d, p in pitched(line):
        if d >= shortest:
            piano.add(offset + s, d, under(p, offset + s), vel)


def pad(track, first, last, lo, hi, vel, fade=0, bass=False):
    """Background strings: one long, soft chord tone per chord, moving to the
    nearest tone of the next chord. Repeated tones are tied, not re-bowed."""
    held = []                      # [start, dur, pitch, vel]
    prev = None
    for n in range(first, last):
        c1, c2, c3 = HARMONY[n]
        parts = [(0, 3, c1)] if c3 == c1 else [(0, 2, c1), (2, 1, c3)]
        for off, d, c in parts:
            if bass:
                tone = bass_note(c, P(lo))
            else:
                target = prev if prev is not None else (P(lo) + P(hi)) / 2
                tone = min(voicing(c, P(lo), P(hi)),
                           key=lambda q: (abs(q - target), q))
            t = bar(n) + off
            if held and held[-1][2] == tone and abs(held[-1][0] + held[-1][1] - t) < 1e-6:
                held[-1][1] += d
            else:
                held.append([t, d, tone, vel - fade * (n - first)])
            prev = tone
    for s, d, p, v in held:
        track.add(s, d, p, v)


# ---------------------------------------------------------------- guitar
# The guitar rocks under the piano's tunes and sings its own: the theme in
# bars 21-36, the theme in D-flat in bars 53-60, and the theme with the piano
# in bars 69-84.
guitar_rock(1, 5, 56)
guitar_rock(5, 21, 50)
guitar.add(bar(21) - 1, 1, "Eb5", 72)                  # pickup
guitar_melody(THEME, bar(21), 78)
guitar_oompah(37, 53, 50)
DB_THEME = [n for n in transpose(pitched(THEME), 5 - 12) if n[0] < 24]
guitar.add(bar(53) - 1, 1, P("Ab4"), 70)               # pickup
guitar_melody(DB_THEME, bar(53), 78)
guitar_rock(61, 69, 50)
guitar.add(bar(69) - 1, 1, "Eb5", 70)
guitar_melody(THEME, bar(69), 74, thirds=False)        # with the piano
guitar_oompah(85, 89, 54)
guitar_rock(89, 97, 56)


# ---------------------------------------------------------------- piano
# Intro: the piano joins the guitar with soft chords.
piano_waltz(3, 5, 50, bass=False)
# First theme: the piano sings it, thirds under its second phrase.
piano.add(bar(5) - 1, 1, "Eb5", 70)
piano_melody(THEME, bar(5), 76)
piano_thirds([n for n in THEME if n[0] >= 24], bar(5), 58)
piano_waltz(5, 21, 46)
# The guitar's theme: the piano accompanies.
piano_waltz(21, 37, 48)
# Chester: the piano plays Billings' tune as a hymn, in thirds.
CH = chester(P("Eb5"))
piano_melody(CH, bar(37), 76)
piano_thirds(CH, bar(37), 56, shortest=1)
piano_waltz(37, 53, 46)
# Interlude: low chords under the guitar's D-flat theme, then Chester's
# opening in D-flat and a rising arpeggio back to A-flat.
piano_waltz(53, 61, 44, lo="Eb3", hi="Eb4")
piano_melody(chester(P("Db5"), 0, 4), bar(61), 72)
piano_waltz(61, 67, 46)
for i, p in enumerate(["Eb4", "G4", "Bb4", "Db5", "Eb5", "G5"]):
    piano.add(bar(67) + i * 0.5, 3 - i * 0.5, p, 56 + i * 2)
for i, p in enumerate(["Bb5", "G5", "Eb5", "Db5", "Bb4", "G4"]):
    piano.add(bar(68) + i * 0.5, 0.5, p, 62 - i * 3)
piano.add(bar(67), 2.5, bass_note("Eb7", P("Ab1")), 52)
piano.add(bar(68), 2.5, bass_note("Eb7", P("Ab1")) + 12, 48)
# Full theme: piano and guitar sing it together, the piano adding thirds.
piano.add(bar(69) - 1, 1, "Eb5", 72)
piano_melody(THEME, bar(69), 80)
piano_thirds(THEME, bar(69), 58, shortest=1)
piano_waltz(69, 85, 50)
# Coda: Chester's last line, then its opening softly; then the piano
# thins out so the last bars are the guitar alone, as the song began.
piano_melody(chester(P("Ab4"), 12, 16), bar(85), 72)
piano_waltz(85, 89, 48)
piano.line(chester(P("Ab4"), 0, 4), bar(89), 58, accent=False)
piano_waltz(89, 93, 44)
piano_waltz(93, 95, 42, bass=False)


# ---------------------------------------------------------------- strings
# Background only: long, soft chord tones, never the tune. The cello holds
# roots; the violin holds a middle chord tone below the melody.
pad(cello, 5, 85, "C2", "C3", 44, bass=True)
pad(cello, 85, 95, "C2", "C3", 44, fade=1, bass=True)
pad(violin, 13, 53, "Eb4", "Db5", 42)
pad(violin, 61, 89, "Eb4", "Db5", 42)


# ---------------------------------------------------------------- feel
def push(t):
    """A small timing push shared by every part at the same sixteenth, so
    notes meant to land together still do (see docs/writing-midi-for-logic.md)."""
    return random.Random(round(t * 4)).uniform(-0.01, 0.01)


def lilt(t):
    """Waltz lilt: beat 2 comes a touch early, beat 3 a touch late."""
    f = t % 3
    if abs(f - 1) < 0.01:
        return -0.03
    if abs(f - 2) < 0.01:
        return 0.02
    return 0.0


for tr in TRACKS:
    vel = random.Random(tr.name)
    out = []
    for s, d, p, v in tr.notes:
        s2 = s + lilt(s) + (push(s) if s > 0.05 else 0)
        s2 = max(0.0, s2)
        d = min(d, END - s2)        # nothing hangs over the loop point
        out.append((s2, d, p, max(1, min(127, v + vel.randint(-3, 3)))))
    tr.notes = out


# Section dynamics: CC11 level before each track's volume is folded in.
# The piano and guitar lead; the strings stay well behind them.
violin.level = [(0, 0), (bar(13) - 0.01, 0), (bar(13), 64), (bar(69), 70),
                (bar(85), 64), (bar(89), 0), (END, 0)]
cello.level = [(0, 0), (bar(5) - 0.01, 0), (bar(5), 66), (bar(69), 72),
               (bar(85), 64), (bar(95), 40), (bar(95) + 0.01, 0), (END, 0)]
piano.level = [(0, 92), (bar(5), 106), (bar(21), 92), (bar(37), 106),
               (bar(53), 90), (bar(61), 104), (bar(69), 112), (bar(89), 98),
               (END, 92)]
# The guitar ends at the level it starts at, so the loop point is invisible.
guitar.level = [(0, 104), (bar(5), 96), (bar(21), 116), (bar(37), 96),
                (bar(53), 116), (bar(61), 98), (bar(69), 112), (bar(89), 106),
                (bar(93), 104), (END, 104)]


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
        if s <= t < s + d and d >= 1.5:
            f = (t - s) / d          # a bowed swell: in, bloom, ease off
            shape = 0.82 + 0.18 * (4 * f * (1 - f)) ** 0.8
            return level * shape
    return level * 0.9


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
          (0, 0, meta(0x59, bytes([0xFC, 0]))),             # A-flat major
          (0, 0, meta(0x58, bytes([3, 2, 24, 8]))),         # 3/4
          (0, 0, meta(0x51, struct.pack(">I", int(60e6 / BPM))[1:]))]
    for b, name in SECTIONS:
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
            continue
        ev.append((tick(s), 3, bytes([0x90 | ch, p, max(1, min(127, v))])))
        ev.append((tick(end), 2, bytes([0x80 | ch, p, 0])))
    prev, t = None, 0.0
    while t <= END:
        val = int(round(max(0, min(127, expression(track, t)))))
        if val != prev:
            ev.append((tick(t), 1, bytes([0xB0 | ch, 11, val])))
            prev = val
        t += 0.125
    return chunk(ev)


def write(path, tracks):
    with open(path, "wb") as f:
        f.write(b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks) + 1, PPQ)
                + conductor() + b"".join(render(tr, ch) for ch, tr in tracks))


def main():
    os.makedirs(os.path.join(MIDI_DIR, "Parts"), exist_ok=True)
    chans = list(enumerate(TRACKS))
    write(OUT, chans)
    for c, tr in chans:
        write(os.path.join(MIDI_DIR, "Parts", "%s - %s.mid" % (FILE_NAME, tr.name)),
              [(c, tr)])
    secs = END * 60 / BPM
    print("wrote", os.path.normpath(OUT), "and", len(TRACKS), "parts")
    print("%d bars, %d beats, %d:%02d" % (BARS, END, secs // 60, secs % 60))
    for tr in TRACKS:
        lo = min(n[2] for n in tr.notes)
        hi = max(n[2] for n in tr.notes)
        print("  %-16s %4d notes  range %d-%d" % (tr.name, len(tr.notes), lo, hi))


if __name__ == "__main__":
    main()
