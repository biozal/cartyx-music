# Les Jours que nous n'aurons pas

Looping scene music for Cartyx. It's slow and sad, in D minor. The piano comes in alone, then a woman's voice sings over sustained strings, in the manner of a slow symphonic lament. Still Waiting's low cello drone, harp figure, solo-cello opening and English-horn line run through it. At the climax there's a tolling bell and a soaring lead line with slides, in the spirit of a classic rock anthem. Every melody is original except the Still Waiting quotes. It's in 4/4 at 52 BPM, and its 48 bars run about 3:41. Bar 48 leads straight back to bar 1.

## Start here

- The master is available as [AIFF](les%20jours%20que%20nous%20naurons%20pas.aif) (24-bit, 48 kHz) and [MP3](les%20jours%20que%20nous%20naurons%20pas.mp3) (320 kbps). The AIFF is exactly the 48 bars (3:41.538) and loops with no gap. Use it, or a WAV or OGG made from it, for the game loop. MP3 encoding adds a few milliseconds of padding, so the MP3 is for listening.
- [MIDI](MIDI/Les%20Jours.mid) has nine tracks: Low Cello, Piano, Soprano, Solo Cello, Strings, Lead Guitar, Tubular Bell, Concert Harp and Warm Pad. Open it in Logic once to start the project, then save the project in this folder.
- [Parts](MIDI/Parts/) has one MIDI file per instrument. Use them to bring a revised part into the Logic project without reopening the whole MIDI.
- [The composer script](scripts/compose.py) holds every note. Run `python3 les-jours-que-nous-naurons-pas/scripts/compose.py` to rewrite the MIDI.

The MIDI doesn't set volume, pan or reverb, so Logic's faders stay where you put them. The balance between instruments comes from expression (CC11) and velocity instead.

## Form

| Bars | Section | What happens |
| --- | --- | --- |
| 1-4 | Intro | Low cello D drone, open-fifth strings, tolling bell, Still Waiting harp figure |
| 5-8 | Piano | The piano comes in over the drone, descending D, C, B♭, A; the strings fade slowly and the bell keeps tolling |
| 9-12 | Build | The bell stops and a warm pad enters, swelling into bar 13 |
| 13-24 | Soprano | She sings the theme; the strings come in beneath her |
| 25-32 | Still Waiting | Solo cello plays Still Waiting's opening, and she sings its English-horn line |
| 33-40 | Climax | Lead line soars with slides, bell tolls, full strings, cello falls beneath |
| 41-48 | Outro | Her first phrase once more, then piano and drone alone, back to bar 1 |

## Sounds to pick in Logic

| Track | Suggestion |
| --- | --- |
| Soprano | A solo female voice or a soft "ah" choir. Search the Library for "voice" or "choir" |
| Piano | A soft grand piano, recorded at a distance |
| Lead Guitar | A clean electric guitar with delay, a lap steel, or a solo violin. It uses pitch bend at ±2 semitones for the slides |
| Tubular Bell | Tubular bells or a church bell |
| Warm Pad | A soft, warm synth pad or a gentle organ, like a Pink Floyd keyboard wash |
| Low Cello, Solo Cello, Strings, Concert Harp | The same sounds as Still Waiting |
