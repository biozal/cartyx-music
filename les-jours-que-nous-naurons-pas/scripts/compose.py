#!/usr/bin/env python3
"""Les Jours que nous n'aurons pas | Cartyx. A looping scene.

Slow and sad, in D minor. A still, modal lament in the manner of a slow
symphonic movement: the piano enters alone, then a solo soprano sings over
sustained strings. Still Waiting's low cello drone, harp figure, solo-cello
opening and English-horn line are woven through it. The climax has a tolling
bell and a soaring lead line with slides, in the spirit of a classic rock
anthem. All melodies here are original except the Still Waiting quotes.

4/4, 52 BPM, 48 bars (about 3:41). Bar 48 leads straight back to bar 1.

Run:  python3 les-jours-que-nous-naurons-pas/scripts/compose.py
Writes MIDI/Les Jours.mid (all parts) and MIDI/Parts/ (one file per part).
Neither file sets volume, pan or reverb, so Logic's faders stay where you put
them. Balance is carried by CC11 (expression) and velocity instead.

Times are in beats (quarter notes). C4 = MIDI 60.

Form:
  1-4    Intro       Low cello D drone, open-fifth strings, bell, Still Waiting harp
  5-8    Piano       The piano comes in; the strings fade and the bell tolls
  9-12   Build       A warm pad enters and swells into bar 13
  13-24  Soprano     She sings the theme; strings enter beneath her
  25-32  Still Waiting  Solo cello quotes Still Waiting; she sings its English-horn line
  33-40  Climax      Lead line soars with slides, bell tolls, full strings
  41-48  Outro       Her first phrase once more, then piano and drone alone, to bar 1
"""
import math
import os
import struct

PPQ = 480
BPM = 52
HERE = os.path.dirname(os.path.abspath(__file__))
MIDI_DIR = os.path.join(HERE, "..", "MIDI")
OUT = os.path.join(MIDI_DIR, "Les Jours.mid")

STEP = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
        "F#": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def P(name):
    return STEP[name[:-1]] + 12 * (int(name[-1]) + 1)


def bar(n):
    """Start beat of bar n (1-based)."""
    return (n - 1) * 4


# ---------------------------------------------------------------- harmony
# chord: (bass pitch class, upper-voice pitch classes)
CHORD = {
    "Dm": (2, [2, 5, 9]), "Dm/C": (0, [2, 5, 9]), "Bbmaj7": (10, [10, 2, 5, 9]),
    "Asus": (9, [9, 2, 4]), "A": (9, [9, 1, 4]), "Gm": (7, [7, 10, 2]),
    "Dm/F": (5, [2, 5, 9]), "Eb": (3, [3, 7, 10]), "Bb": (10, [10, 2, 5]),
    "F/A": (9, [5, 9, 0]), "Bb/D": (2, [10, 2, 5]), "C": (0, [0, 4, 7]),
}
# One list per bar; a bar with two chords splits 2 + 2 beats.
LAMENT = [["Dm"], ["Dm/C"], ["Bbmaj7"], ["Asus", "A"]]       # bass D C Bb A
TURN = [["Gm"], ["Dm/F"], ["Eb"], ["Asus", "A"]]
SW_TURN = [["Gm"], ["Dm/F"], ["Dm"], ["Asus", "A"]]
CLIMAX = [["Bb"], ["F/A"], ["Gm"], ["Dm"], ["Eb"], ["Bb/D"], ["C"], ["Asus", "A"]]
HOME = [["Dm"], ["Dm/C"], ["Bbmaj7"], ["Dm"]]
FORM = ([["Dm"]] * 4 + LAMENT * 2 + LAMENT + TURN + LAMENT
        + LAMENT + SW_TURN + CLIMAX + LAMENT + HOME)
END = len(FORM) * 4
assert END == bar(49)

HARMONY = []
for i, chords in enumerate(FORM):
    size = 4 / len(chords)
    for j, c in enumerate(chords):
        HARMONY.append((bar(i + 1) + j * size, size, c))


def chords_between(a, b):
    return [h for h in HARMONY if a <= h[0] < b]


def merge(harmony):
    out = []
    for s, l, c in harmony:
        if out and out[-1][2] == c and out[-1][0] + out[-1][1] == s:
            out[-1] = (out[-1][0], out[-1][1] + l, c)
        else:
            out.append((s, l, c))
    return out


def tones(chord, lo, hi, triad=False):
    pcs = CHORD[chord][1][:3] if triad else CHORD[chord][1]
    return [p for p in range(lo, hi + 1) if p % 12 in pcs]


def nearest(cands, target):
    return min(cands, key=lambda c: (abs(c - target), c))


def voice(chord, prev, lo, hi, triad=False):
    out = []
    for v in prev:
        cand = [p for p in tones(chord, lo, hi, triad) if p not in out]
        out.append(nearest(cand, v))
    return sorted(out)


# ---------------------------------------------------------------- tracks
class Track:
    def __init__(self, name, program, volume, swell=False):
        self.name, self.program, self.volume = name, program, volume
        self.swell = swell
        self.notes = []          # (start, dur, pitch, vel)
        self.slides = set()      # note starts that slide up into pitch
        self.vibrato = False
        self.level = [(0, 100), (END, 100)]

    def add(self, start, dur, pitch, vel):
        if isinstance(pitch, str):
            pitch = P(pitch)
        self.notes.append((start, dur, pitch, int(vel)))

    def line(self, notes, offset=0, vel=64):
        for n in notes:
            s, d, p = n[:3]
            self.add(s + offset, d, p, vel)
            if len(n) > 3 and n[3] == "slide":
                self.slides.add(s + offset)


low = Track("Low Cello", 42, 100, swell=True)
piano = Track("Piano", 0, 92)
soprano = Track("Soprano", 53, 104, swell=True)
cello = Track("Solo Cello", 42, 100, swell=True)
strings = Track("Strings", 48, 84)
lead = Track("Lead Guitar", 27, 100, swell=True)
bell = Track("Tubular Bell", 14, 80)
harp = Track("Concert Harp", 46, 92)
pad = Track("Warm Pad", 89, 88)
TRACKS = [low, piano, soprano, cello, strings, lead, bell, harp, pad]
lead.vibrato = True

# ---- Low cello: Still Waiting's drone. D pedal under the lament (its bass
# moves in the piano), real roots where the harmony leaves D.
PEDAL = {2, 0, 10}               # D, C, Bb basses stay on the D pedal
for s, l, c in HARMONY:
    if s < bar(5) or s >= bar(45):
        continue
    root = CHORD[c][0]
    p = P("D2") if root in PEDAL and c not in ("C",) else 36 + root
    if low.notes and low.notes[-1][2] == p and \
            low.notes[-1][0] + low.notes[-1][1] == s and low.notes[-1][1] < 8:
        st, d, pp, v = low.notes.pop()
        low.add(st, d + l, p, v)
    else:
        low.add(s, l, p, 56)
for t in (bar(1), bar(3), bar(45), bar(47)):      # intro and ending: long bows
    low.add(t, 6, "D2", 60)
    low.add(t + 6, 2, "A2" if t in (bar(1), bar(45)) else "D2", 46)

# ---- Piano: enters alone at bar 5. Left hand holds the bass in octaves,
# right hand a slow quarter-note pulse: low, high, middle, high.
prev = [P("A3"), P("D4"), P("F4")]
for s, l, c in HARMONY:
    if s < bar(5):
        continue
    bass = 33 + (CHORD[c][0] - 33) % 12           # A1..G#2
    loud = 60 if s < bar(33) else 70
    if s >= bar(45):
        loud = 50
    if s < bar(47):
        piano.add(s, l - 0.05, bass, loud - 6)
        piano.add(s, l - 0.05, bass + 12, loud - 10)
    v = voice(c, prev, P("A3"), P("A4"), triad=True)
    prev = v
    pattern = [v[0], v[2], v[1], v[2]][:int(l)]
    for k, p in enumerate(pattern):
        accent = 4 if k == 0 else 0
        piano.add(s + k, min(1.5, l - k - 0.05), p, loud - 8 + accent)
    if s >= bar(33):                               # climax: chords on beat 1
        for p in voice(c, [P("D5"), P("F5"), P("A5")], P("A4"), P("A5"), True):
            piano.add(s, 2, p, 62)

# ---- Soprano. The theme: narrow, stepwise, long notes, sung on "ah".
THEME = [
    # over the lament: Dm | Dm/C | Bbmaj7 | Asus-A
    (0, 2, "A4"), (2, 1, "G4"), (3, 1, "A4"),
    (4, 3, "F4"), (7, 1, "E4"),
    (8, 2, "D4"), (10, 1, "C4"), (11, 1, "D4"),
    (12, 4, "E4"),
    # over the turn: Gm | Dm/F | Eb | Asus-A
    (16, 2, "Bb4"), (18, 1, "A4"), (19, 1, "G4"),
    (20, 3, "A4"), (23, 1, "F4"),
    (24, 2, "G4"), (26, 1, "Bb4"), (27, 1, "G4"),
    (28, 4, "A4"),
    # the lament again, higher, falling home to the leading tone
    (32, 2, "D5"), (34, 1, "C5"), (35, 1, "A4"),
    (36, 2, "C5"), (38, 1, "A4"), (39, 1, "G4"),
    (40, 2, "F4"), (42, 1, "A4"), (43, 1, "G4"),
    (44, 2, "E4"), (46, 2, "C#4"),
]
soprano.line(THEME, offset=bar(13), vel=66)
# Still Waiting's English-horn line, now sung (bars 29-32)
SW_HORN = [
    (0, 1.5, "A4"), (1.5, 0.5, "Bb4"), (2, 1, "A4"), (3, 1, "G4"),
    (4, 1.5, "F4"), (5.5, 0.5, "E4"), (6, 1, "F4"), (7, 1, "E4"),
    (8, 4, "D4"), (12, 4, "E4"),
]
soprano.line(SW_HORN, offset=bar(29), vel=64)
# Climax: long held notes above the strings
soprano.line([(0, 8, "F5"), (8, 8, "D5"), (16, 4, "Eb5"), (20, 4, "D5"),
              (24, 4, "E5"), (28, 2, "D5"), (30, 2, "C#5")],
             offset=bar(33), vel=72)
# Outro: her first phrase once more, softly
soprano.line(THEME[:9], offset=bar(41), vel=56)

# ---- Solo cello: Still Waiting's opening, then a slow line beneath her.
CELLO_SW = [
    (0, 1, "A3"), (1, 0.5, "Bb3"), (1.5, 0.5, "A3"), (2, 1, "F3"),
    (3, 3, "G3"), (6, 2, "A3"),
    (8, 1, "F3"), (9, 1, "G3"), (10, 2, "A3"), (12, 4, "E3"),
    (16, 4, "G3"), (20, 4, "A3"), (24, 4, "F3"), (28, 2, "E3"), (30, 2, "C#3"),
]
cello.line(CELLO_SW, offset=bar(25), vel=70)
# Climax: a falling lament line under everything
cello.line([(0, 4, "D3"), (4, 4, "C3"), (8, 4, "Bb2"), (12, 4, "A2"),
            (16, 4, "G2"), (20, 4, "F2"), (24, 4, "E2"), (28, 2, "D2"),
            (30, 2, "C#2")], offset=bar(33), vel=68)

# ---- Strings: open fifths in the intro that fade out slowly under the
# piano (the A lifts before the Bb chord in bar 7, the D holds through the
# first half of bar 8, until the A chord, and the pad takes over at bar 9), then sustained chords beneath the soprano, full at the climax.
strings.add(bar(1), bar(8) + 2 - 0.05, "D3", 40)
strings.add(bar(1) + 0.2, bar(7) - 0.25, "A3", 36)
prev = [P("D3"), P("A3"), P("F4")]
for s, l, c in merge(chords_between(bar(13), bar(45))):
    climax = bar(33) <= s < bar(41)
    lo, hi = ("D3", "D5") if climax else ("D3", "A4")
    want = prev + [P("A4")] if climax and len(prev) == 3 else prev
    if not climax and len(want) == 4:
        want = want[:3]
    v = voice(c, want, P(lo), P(hi), triad=True)
    prev = v
    for p in v:
        strings.add(s, l - 0.05, p, 50 if climax else 40)
# Ending: the open fifths again, lifted for the Bb chord in bar 47 and
# returning in bar 48 to meet the intro's fifths at the loop.
for t, l in ((bar(45), 7.9), (bar(48), 3.95)):
    strings.add(t, l, "D3", 38)
    strings.add(t + 0.2, l - 0.2, "A3", 34)

# ---- Lead line (bars 33-40): soars with slides into its high notes.
# Pick a clean electric guitar, a lap steel or a solo violin in Logic.
LEAD = [
    (0, 2, "D5", "slide"), (2, 1, "F5"), (3, 1, "D5"),
    (4, 3, "C5", "slide"), (7, 1, "A4"),
    (8, 2, "Bb4"), (10, 1, "D5"), (11, 1, "G5", "slide"),
    (12, 4, "F5"),
    (16, 2, "G5", "slide"), (18, 1, "Bb5"), (19, 1, "G5"),
    (20, 3, "F5"), (23, 1, "D5"),
    (24, 2, "G5", "slide"), (26, 2, "E5"),
    (28, 2, "D5"), (30, 2, "C#5"),
]
lead.line(LEAD, offset=bar(33), vel=78)

# ---- Tubular bell: a single D tolling, never over the Eb chord.
# It tolls every two bars through the intro and the piano's entrance,
# then falls silent at bar 9 when the warm pad comes in.
for b, v in [(1, 56), (3, 50), (5, 48), (7, 44), (33, 64), (35, 62), (39, 60),
             (41, 52), (45, 46), (47, 40)]:
    bell.add(bar(b), 4, "D4", v)

# ---- Harp: the Still Waiting figure (E4, A3, D3 falling) on D minor bars.
# Once the piano is in, it moves up an octave to clear the piano's F4.
for b, v in [(1, 62), (3, 56), (25, 50), (31, 46), (45, 50), (48, 42)]:
    t, up = bar(b), 12 if b >= 5 else 0
    harp.add(t + 0.12, 2.3, P("E4") + up, v)
    harp.add(t + 1.14, 2.4, P("A3") + up, v + 4)
    harp.add(t + 2.13, 1.8, P("D3") + up, v - 8)


# ---- Make room for the melody. Where a held accompaniment note sits a
# semitone from a melody note of a beat or longer, the accompaniment gives
# way: it stops when the melody arrives, or waits until it has passed.
# Short passing notes in the melody are left to rub; that is intended.
def make_room(accompaniment, melodies):
    lead_notes = [n for m in melodies for n in m.notes if n[1] >= 1]
    for acc in accompaniment:
        kept = []
        for s, d, p, v in acc.notes:
            if p < P("C3"):                    # bass notes stay
                kept.append((s, d, p, v))
                continue
            e = s + d
            for ms, md, mp, mv in sorted(lead_notes):
                near = (p - mp) % 12 in (1, 11) and abs(p - mp) < 24
                if not near or ms >= e or ms + md <= s:
                    continue
                if ms <= s:
                    s = ms + md                # wait for it to pass
                else:
                    e = ms                     # stop when it arrives
            if e - s >= 0.5:
                kept.append((s, e - s, p, v))
        acc.notes = kept


# ---- Warm pad: enters at bar 9 and swells into bar 13, where everyone
# arrives. Then it stays underneath, a soft keyboard wash, until the outro.
prev = [P("D3"), P("A3"), P("D4")]
for s, l, c in merge(chords_between(bar(9), bar(45))):
    v = voice(c, prev, P("C3"), P("G4"), triad=True)
    prev = v
    for p in v:
        pad.add(s, l - 0.05, p, 52)

make_room([piano, strings, pad], [soprano, lead, cello, harp])

# ---- Section dynamics (CC11 before the track's volume is folded in)
low.level = [(0, 74), (bar(13), 70), (bar(33), 92), (bar(41), 72),
             (bar(47), 66), (END, 74)]
piano.level = [(0, 0), (bar(5) - 0.5, 0), (bar(5), 84), (bar(13), 90),
               (bar(33), 108), (bar(41), 88), (END, 80)]
soprano.level = [(0, 0), (bar(13), 84), (bar(21), 96), (bar(25), 80),
                 (bar(33), 112), (bar(41), 80), (bar(45), 60), (bar(45) + 1, 0),
                 (END, 0)]
cello.level = [(0, 0), (bar(25), 88), (bar(33), 96), (bar(41), 70),
               (bar(41) + 1, 0), (END, 0)]
pad.level = [(0, 0), (bar(9) - 0.01, 0), (bar(9), 44), (bar(11), 70),
             (bar(13), 96), (bar(14), 72), (bar(33), 72), (bar(37), 92),
             (bar(41), 64), (bar(45), 0), (END, 0)]
strings.level = [(0, 64), (bar(5), 64), (bar(7), 54), (bar(8) + 2, 36),
                 (bar(8) + 2.01, 0), (bar(13) - 0.01, 0),
                 (bar(13), 64), (bar(21), 74),
                 (bar(33), 108), (bar(41), 70), (bar(45), 62), (END, 64)]
lead.level = [(0, 0), (bar(33) - 0.5, 0), (bar(33), 92), (bar(37), 112),
              (bar(40), 96), (bar(41), 0), (END, 0)]
bell.level = [(0, 100), (END, 100)]
harp.level = [(0, 100), (END, 100)]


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
            return level * (0.72 + 0.28 * math.sin(math.pi * min(1, f / 1.2)) ** 0.7)
    return level * 0.8


def bends(track):
    """Pitch bend (range +/-2 semitones): whole-step slides and vibrato."""
    out = []
    for s, d, p, v in sorted(track.notes):
        if s in track.slides:
            steps = 12
            for k in range(steps + 1):
                f = k / steps
                out.append((s + 0.3 * f, int(-8191 * (1 - f) ** 1.6)))
        if track.vibrato and d >= 2:
            t = s + 0.6
            while t < s + d - 0.15:
                ramp = min(1, (t - s - 0.6) / 0.6)
                out.append((t, int(380 * ramp * math.sin(2 * math.pi * 4.5 * (t - s)))))
                t += 1 / 36
            out.append((s + d - 0.1, 0))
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
    ev = [(0, 0, meta(0x03, "Les Jours que nous n'aurons pas".encode())),
          (0, 0, meta(0x58, bytes([4, 2, 24, 8]))),
          (0, 0, meta(0x59, bytes([0xFF, 1]))),             # D minor
          (0, 0, meta(0x51, struct.pack(">I", int(60e6 / BPM))[1:]))]
    for b, name in [(1, "Intro"), (5, "Piano"), (13, "Soprano"),
                    (25, "Still Waiting"), (33, "Climax"), (41, "Outro"),
                    (49, "Loop")]:
        ev.append((tick(bar(b)), 1, meta(0x06, name.encode())))
    return chunk(ev)


def render(track, ch):
    ev = [(0, 0, meta(0x03, track.name.encode()))]
    notes = sorted(track.notes)
    for i, (s, d, p, v) in enumerate(notes):
        end = s + d
        for s2, d2, p2, v2 in notes[i + 1:]:
            if p2 == p and s < s2 < end + 0.01:
                end = s2 - 0.02
                break
        ev.append((tick(s), 3, bytes([0x90 | ch, p, max(1, min(127, v))])))
        ev.append((tick(end), 2, bytes([0x80 | ch, p, 0])))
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
    chans = [(i if i < 9 else i + 1, tr) for i, tr in enumerate(TRACKS)]
    write(OUT, [(ch, tr) for ch, tr in chans])
    for ch, tr in chans:
        write(os.path.join(MIDI_DIR, "Parts", "Les Jours - %s.mid" % tr.name),
              [(ch, tr)])
    secs = END * 60 / BPM
    print("wrote", os.path.normpath(OUT), "and", len(TRACKS), "parts")
    print("%d bars, %d:%02d" % (END // 4, secs // 60, secs % 60))
    for tr in TRACKS:
        lo = min(n[2] for n in tr.notes)
        hi = max(n[2] for n in tr.notes)
        print("  %-13s %3d notes  range %d-%d" % (tr.name, len(tr.notes), lo, hi))


if __name__ == "__main__":
    main()
