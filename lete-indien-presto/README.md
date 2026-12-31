# L'Été Indien, Presto

Battle music for the first area of Cartyx. It's symphonic metal in D minor, 4/4, at 168 BPM: double-kick drums, two rhythm guitars, bass, orchestral strings and brass, timpani, choir and an operatic soprano. The 76 bars run 1:48 and loop.

It grows out of the storm finale of a Baroque violin concerto: a nonstop stream of repeated sixteenth notes broken by plunging scales. Here the stream is regrouped 3+3+2 inside each half bar, so the riff lurches forward instead of rolling evenly. It also moves from the concerto's 3/4 into 4/4, and into D minor. Every melody and chord progression is new. The quiet bridge brings back Still Waiting's low cello and both of its melodies before the final chorus.

## Start here

- [MIDI](MIDI/Ete%20Indien.mid) has twelve tracks: Rhythm Guitar L, Rhythm Guitar R, Lead Guitar, Bass, Strings, Brass, Choir, Soprano, Timpani, Drums, Organ and Low Cello. Open it in Logic once to start the project, then save the project in this folder.
- [Parts](MIDI/Parts/) has one MIDI file per instrument, for bringing a revised part into the Logic project.
- [The composer script](scripts/compose.py) holds every note. Run `python3 lete-indien-presto/scripts/compose.py` to rewrite the MIDI.

The MIDI doesn't set volume, pan or sounds. Logic's mixer keeps whatever you set.

## Form

| Bars | Section | What happens |
| --- | --- | --- |
| 1-4 | Intro | String storm on D, timpani roll, choir swell, a falling run into the band |
| 5-12 | Riff | The 3+3+2 sixteenth-note riff in the bass, strings and drums, cymbals marking each accent, while the guitars play plain ringing chords (bars 3-13) |
| 13-20 | Verse 1 | The soprano's theme over galloping guitars |
| 21-28 | Chorus 1 | Choir and brass |
| 29-32 | Storm | Guitars, lead guitar and strings in plunging unison runs |
| 33-40 | Verse 2 | Soprano with the choir beneath, climbing higher at the end |
| 41-48 | Chorus 2 | Choir, brass and a soprano descant |
| 49-56 | Solo | Guitar solo over the riff |
| 57-64 | Bridge | Half time: Still Waiting's low cello, organ and soprano, then a snare and timpani build |
| 65-72 | Chorus 3 | Everyone, with organ and the soprano descant |
| 73-76 | Outro | The riff once more, falling back into bar 1 |

To skip the quiet intro when it repeats in the game, loop from bar 5 (5.714 seconds) to the end.

## Setting it up in Logic

| Track | Sound | Mixer |
| --- | --- | --- |
| Rhythm Guitar L and R | Library > Guitar > Hard Rock. Then raise the gain in its Amp Designer on a high-gain stack amp, with less bass and more mids. For tighter chugs, load Sampler > Legacy > Guitar > Muted Electric Guitar instead. Neural Amp Modeler is a free alternative to Amp Designer | Pan L hard left and R hard right. The two parts differ slightly in timing and attack, like two real takes, which makes them sound wide |
| Lead Guitar | Library > Guitar > Hard Rock, with more gain in Amp Designer and a Delay plugin after it | Center. It uses pitch bend at ±2 semitones for bends and vibrato |
| Bass | A picked electric bass with some drive | Center. It goes down to low D (drop-D tuning) |
| Drums | A rock or metal kit from Drum Kit Designer, which follows the General MIDI drum map | Center |
| Strings, Brass, Timpani, Choir | Orchestral sounds from the Library | Wide |
| Soprano | A solo female voice or a soprano "ah" | Center, with a long hall reverb |
| Organ, Low Cello | A church organ, and the Still Waiting cello | Bridge and final chorus only |

### Guitars with Shreddage 3.5 Stratus FREE

The project's guitars use Shreddage 3.5 Stratus FREE, a free Impact Soundworks library that runs in the free Kontakt Player. Install both with Native Access. The parts for it are in [MIDI/Parts/Shreddage](MIDI/Parts/Shreddage):

- The rhythm parts switch articulations with latching keyswitches. C0 (MIDI 24) is sustain for the power chords and C♯0 (MIDI 25) is palm mute for the chugs.
- Stratus is in standard tuning, and its lowest note is E2. The rhythm parts are written a whole step up, so set the Kontakt instrument **Tune to −2.00** (in the rack header) to play them in D standard. The lead plays at written pitch, with Tune at 0.
- The solo goes past the 12th fret, which Stratus doesn't sample, so the Shreddage lead plays the solo an octave lower.

| Track | Kontakt preset | Settings |
| --- | --- | --- |
| Rhythm Guitar L (Shreddage) | Stratus 3.5 FREE 5150 Heavy Rhythm | Tune −2, Poly Input Latency 0 ms, Multi-Tracking guitar 1 only, pan hard left |
| Rhythm Guitar R (Shreddage) | Stratus 3.5 FREE 5150 Heavy Rhythm | Tune −2, Poly Input Latency 0 ms, Multi-Tracking guitar 2 only, pan hard right |
| Lead Guitar (Shreddage) | Stratus 3.5 FREE 80s Lead | Tune 0, Performance Style Mono Lead, Poly Input Latency 0 ms, center |

Set each guitar region's Transpose to 0 in the region inspector. Logic can add +12 when it imports a guitar part.
