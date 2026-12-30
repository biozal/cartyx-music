# Meetings

Music for entering the church in Boston. Slow and sad: an original psalm tune in the style of the Bay Psalm Book, with Still Waiting's low cello drone and harp figure. D minor, 4/4, 56 BPM, 52 bars (about 3:44). It loops from the coda back to bar 1.

## Start here

- The master is available as [AIFF](Meetings.aif) (24-bit, 48 kHz) and [MP3](Meetings.mp3) (320 kbps). Both are 3:44 and loop from the end back to the start.
- [MIDI](MIDI/Meetings.mid) has ten tracks: Low Cello, Choir, Solo Cello, Solo Violin, Strings, Concert Harp, French Horns, a quiet Church Organ, a Boys Choir that doubles the violin in the bridge, and a Triangle on beat 3 of bars 1-16 and the last four bars. Drag it into Logic, or use File > Open.
- [Logic project](MIDI/Meetings.logicx) has your chosen sounds, including the Church Choir. It's the one to open and keep working in.
- [Parts](MIDI/Parts/) has one MIDI file per instrument. To add a new or revised part without touching your sounds, drag it into the Logic project at bar 1.
- [The composer script](scripts/compose.py) holds every note. Change it and run `python3 meetings/scripts/compose.py` to rewrite the MIDI.

## Form

| Bars | Section | What happens |
| --- | --- | --- |
| 1-4 | Intro | Low cello D pedal, open-fifth strings, Still Waiting harp figure |
| 5-16 | Verse 1 | Choir sings the psalm tune softly |
| 17-28 | Verse 2 | Solo cello takes the tune; violin answers in the second half |
| 29-36 | Bridge | Violin quotes Still Waiting's English horn line, peaks with choir and horns |
| 37-48 | Verse 3 | Violin plays the tune above a cello counterline; the choir returns for the last line |
| 49-52 | Coda | D pedal and harp figure, slowing slightly, back to bar 1 |
