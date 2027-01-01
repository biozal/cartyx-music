# Nouveaux Départs

"New beginnings." The music for arriving in Boston and walking its streets in Cartyx, the start of a new chapter. It's a gentle waltz in A-flat major for piano, classical guitar, cello and violin, in the manner of Brahms' piano waltzes: a singing tune in thirds and sixths over a lilting bass. The piano and guitar carry every tune. The cello and violin stay in the background, holding long soft chord tones. It's in 3/4 at 120 BPM, and its 96 bars run 2:24. Bar 96 leads straight back to bar 1.

The main theme is original. The Boston hook is **"Chester" by William Billings**, published in Boston in 1770 in *The New-England Psalm-Singer* and sung as the anthem of the American Revolution. It's in the public domain. Here it's recast from common time into a waltz, one 3/4 bar for each bar of the hymn, keeping its notes. The tune was checked against the Cyber Hymnal score on [hymnary.org](https://hymnary.org/tune/chester_billings).

## Start here

- [Listen (MP3)](Nouveaux%20Departs.mp3), or the full-quality [AIFF](Nouveaux%20Departs.aif).
- [MIDI](MIDI/Nouveaux%20Departs.mid) has four tracks: Piano, Classical Guitar, Cello and Violin.
- [The Logic project](MIDI/Nouveaux%20Departs.logicx) has every track set up with its sound.
- [Parts](MIDI/Parts/) has one MIDI file per instrument, for bringing a revised part into the Logic project. Import a part, move its region onto the right track at bar 1, then check that the region's Transpose is 0.
- [The composer script](scripts/compose.py) holds every note. Run `python3 nouveaux-departs/scripts/compose.py` to rewrite the MIDI.

The MIDI doesn't set volume, pan or sounds. Logic's mixer keeps whatever you set.

## Form

| Bars | Section | What happens |
| --- | --- | --- |
| 1-4 | Intro | The guitar rocks alone, then the piano joins with soft chords |
| 5-20 | Theme | The piano sings the theme over the rocking guitar, with thirds under its second phrase. The cello enters softly |
| 21-36 | Theme | The guitar sings the theme, and the piano accompanies. The violin joins the cello in the background |
| 37-52 | Chester | The piano plays Billings' Chester as a waltz in E-flat, in thirds like a hymn, over the guitar's oom-pah |
| 53-68 | Interlude | The guitar sings the theme in D-flat. The piano recalls Chester's opening, then a rising arpeggio turns back toward A-flat |
| 69-84 | Theme | The piano and guitar sing the theme together |
| 85-96 | Coda | The piano plays Chester's last line ("New England's God forever reigns"), then its opening. Then it thins out to the guitar alone |

## Looping

The end is built to flow back into the beginning:

- The last four bars repeat the intro's chords and thin out the same way the song starts. The violin stops at bar 88, the piano after bar 94, and the cello fades out by bar 95.
- In the last two bars the guitar plays alone, at the same level as bar 1.
- The last chord is E-flat 7, which resolves into the A-flat of bar 1.
- No note hangs over the loop point.

## Sounds in the Logic project

| Track | Logic sound | Notes |
| --- | --- | --- |
| Piano | Steinway Grand Piano | |
| Classical Guitar | Classical Acoustic Guitar | Melody and fingerstyle waltz accompaniment |
| Cello | Studio Cellos | Phat FX bypassed. Region Transpose must be 0 (Logic added +12 on import) |
| Violin | Studio Violins 1 | Phat FX bypassed. Logic imported this track as an external GM Device track, so it was moved to a software instrument track |

The strings are written soft, and the faders keep them behind: Piano +3 dB, Guitar +3 dB, Cello -6 dB and Violin -6 dB.

Logic has no built-in solo violin or cello, so these are the section patches. Meetings uses the same ones. A solo string library would suit the piece even better.

Every part is written at the pitch it sounds, and none of these patches shifts the octave. See [Writing MIDI for Logic](../docs/writing-midi-for-logic.md) before adding a bass part.
