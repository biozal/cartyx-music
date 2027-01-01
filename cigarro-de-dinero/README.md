# Cigarro de Dinero

Working title. A looping scene for Cartyx: Latin jazz in F major at 132 BPM. At heart it's a bossa nova, with congas and hand percussion all the way through, a strong piano carrying the theme, and a nylon-string guitar played the flamenco way (thumb-and-finger batida, rasgueado strums, fast picado runs). The 64 bars run 2:12 and loop.

Two sections lean toward 1970s British art rock. One is a swung blues in 7/4 with a tenor sax. The other is a driving D minor groove with a chromatic line falling through its chords. Every melody, riff and chord progression is new.

## Start here

- [MIDI](MIDI/Cigarro%20de%20Dinero.mid) has nine tracks: Piano, Nylon Guitar, Flamenco Guitar, Upright Bass, Tenor Sax, Organ, Congas, Hand Percussion and Drums.
- [The Logic project](MIDI/Cigarro%20de%20Dinero.logicx) has every track set up with its sound.
- [Parts](MIDI/Parts/) has one MIDI file per instrument, for bringing a revised part into the Logic project. Import a part, then drag its region onto the right track at bar 1.
- [The composer script](scripts/compose.py) holds every note. Run `python3 cigarro-de-dinero/scripts/compose.py` to rewrite the MIDI.

The MIDI doesn't set volume, pan or sounds. Logic's mixer keeps whatever you set.

## Form

| Bars | Meter | Section | What happens |
| --- | --- | --- | --- |
| 1-4 | 4/4 | Intro | Congas, shaker, upright bass and the guitar's bossa batida, with a picado run into the theme |
| 5-20 | 4/4 | Theme | The piano sings the theme in octaves over jazz chords (Fmaj9, Gm9, C13, D7♭9, B♭m6) |
| 21-32 | 7/4 | Blues | A swung F blues felt 2 + 2 + 3. The tenor sax takes the tune over a walking riff, with agogo bells and triangle |
| 33-40 | 4/4 | Groove | Straight D minor drive. The chords fall D, C♯, C, B over the bass, with piano stabs, rasgueados, cowbell and slapped congas |
| 41-56 | 4/4 | Solo | Flamenco guitar solo over the theme's chords, with Phrygian runs on the D7♭9 bars, bongos and claves |
| 57-64 | 4/4 | Theme | The second half of the theme, turning back to bar 1 |

## Sounds in the Logic project

| Track | Logic sound | Notes |
| --- | --- | --- |
| Piano | Steinway Grand Piano | Carries the theme |
| Nylon Guitar | Classical Acoustic Guitar | Batida comping and rasgueado strums |
| Flamenco Guitar | Classical Acoustic Guitar | Runs, the groove melody and the solo. Region Transpose must be 0 (Logic added +12 on import) |
| Upright Bass | Roots Upright | Logic's basses sound an octave below the key played, so the part sits an octave above sounding pitch (low F on key 41). On a bass that plays at key pitch, transpose the region down 12 |
| Tenor Sax | Studio Tenor Sax 1 | Blues only. Uses pitch bend at ±2 semitones for scoops |
| Organ | Jazz Organ | Blues and groove only |
| Congas | Latin (Drums & Percussion > Percussion) | See the key map below |
| Hand Percussion | Latin | Shaker, claves, bongos, agogo, triangle, cowbell, shekere and timbales |
| Drums | Speakeasy (Drum Kit Designer jazz kit) | General MIDI drum map |

### Percussion key map

The Congas and Hand Percussion parts are written for Logic's Latin kit, which mostly follows General MIDI:

- Congas: 62 is the high conga and 63 the low one. Velocity picks the stroke: soft is a muted touch, medium an open tone, hard a slap.
- Bongos 60 and 61, cowbell 56, timbales 65 and 66, agogo 67 and 68, cabasa 69, maracas 70 (used as the shaker), shekere 71, claves 75, triangle 80 (muted) and 81 (open).
- The kit has a timbale on 64 and a jam block on 82, where General MIDI has a low conga and a shaker. It has no guiro, so the groove uses the shekere instead.

If you change kits, check these keys first.
