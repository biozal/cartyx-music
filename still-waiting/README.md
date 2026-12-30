# Still Waiting

## Start here

- [Current Logic project](Still%20Waiting%20-%20Orchestra.logicx) contains the seven editable instruments, the continuous low cello and the revised horns.
- The original low-cello recording is available as a [WAV master](Still-Waiting-Low-Cello.wav) and [MP3](Still-Waiting-Low-Cello.mp3). [Its Logic project](Still%20Waiting%20-%20Low%20Cello.logicx) has two audio tracks.
- [Review recordings and comparison player](review/README.md) cover the original recording and subsequent arrangements. Earlier Logic sessions are in [Archive](Archive/).

## Orchestra timing

Open [Still Waiting - Orchestra.logicx](Still%20Waiting%20-%20Orchestra.logicx) or listen to the [full Logic mix](review/Still-Waiting-Orchestra.mp3). The [seven-track MIDI](MIDI/Still%20Waiting%20-%20Orchestra.mid) carries the score and controller events. The Logic project also stores the patches, mixing and Scripter on track 1. The opening 18 seconds of MIDI and the continuous low cello are unchanged from the MP3 Timing project.

The [horn comparison](review/Still-Waiting-Horn-Comparison.mp3) plays each passage twice at matched loudness. Listen for the horn moving through E at 1:05 in the song and the shorter English horn turn near 0:42. Individual instrument assignments are inferred from the original stereo mix.

| Passage in the song | Original starts in comparison | Logic starts in comparison |
| --- | --- | --- |
| 1:03–1:16 · French horns and strings | 0:00 | 0:13 |
| 0:30–0:46 · English horn and cello | 0:26 | 0:42 |
| 0:18–0:28 · English horn entrance | 0:58 | 1:08 |
| 0:48–1:03 · French horns and string entrance | 1:18 | 1:33 |

## Solo timed to the original MP3

Open [Still Waiting - MP3 Timing.logicx](Archive/Still%20Waiting%20-%20MP3%20Timing.logicx) and press Space. [Compare the opening](review/Still-Waiting-Cello-Comparison.mp3) at matched loudness. The first eight seconds play the original MP3 from 0:04 to 0:12. The next eight play the same passage from Logic.

Edit **Solo Cello - MP3 Timing** on track 3. This version keeps the legato transitions, shortens the instrument release to 31% and adjusts the note timing and expression. The long G arrives around 7.28 seconds in the Logic render and 7.26 seconds in the original MP3. These are estimates from the changing harmonics in each mix. Logic's cello tone and decay still differ from the recording. The [MIDI file](MIDI/Still%20Waiting%20-%20MP3%20Timing.mid) carries the revised notes and expression. The package preserves the Logic instrument settings, with Scripter still driving the low cello on track 1.

## Legato cello

Open [Still Waiting - Legato Cello.logicx](Archive/Still%20Waiting%20-%20Legato%20Cello.logicx) for the sustained solo. Track 3 keeps the slower opening rhythm and joins the notes with short overlaps. The long G in the opening holds from 8.47 to 12.04 seconds. Two repeated Fs near 29 seconds now share one bow. The continuous low cello on track 1, the tempo and the 102-second cycle are unchanged.

Edit **Solo Cello - Legato** in the Piano Roll. In Studio Cellos, Sustain, Monophonic and Legato Transitions are active. Dynamics via Ctrl follows CC11 Expression in Absolute mode. Attack is 6%, Release is 54% and Release Samples is 84%. The [MIDI file](MIDI/Still%20Waiting%20-%20Legato%20Cello.mid) carries the notes and expression. The Logic package also preserves the instrument settings. The standalone Scripter score still has the original solo.

## Slower opening solo

Open [Still Waiting - Slower Solo.logicx](Archive/Still%20Waiting%20-%20Slower%20Solo.logicx) and press Space. The five-note phrase on track 3 now spans 5.09–11.15 seconds. This version keeps the continuous low cello on track 1 and the 34-bar cycle at 60 BPM. Edit **Solo Cello - Slower Opening** in the Piano Roll. The standalone Scripter score still contains the original solo. The [matching seven-track MIDI file](MIDI/Still%20Waiting%20-%20Slower%20Solo.mid) includes the slower phrase.

## MIDI and Scripter

Open [Still Waiting - MIDI.logicx](Archive/Still%20Waiting%20-%20MIDI.logicx) and press Space. The 34-bar cycle runs from bar 1 to the start of bar 35 in 3/4 at 60 BPM. This 102-second arrangement was transcribed by ear from the recording. Logic's instruments give it a different sound.

Track 1 plays a continuous low cello line. It starts and ends on D2 (MIDI 38), with changes of pitch and bow pressure through the piece. Track 3 carries the higher cello melody.

- To adjust the bass, open **Scripter** in the MIDI FX slot on track 1 and change **Low cello level**.
- To edit the bass in code, open the Script Editor, change the first part's notes and click **Run Script**. Each note gives its start, end, pitch and velocity. At 60 BPM the times are seconds from the beginning.
- To edit the bass in the Piano Roll, **bypass Scripter on track 1**. While active it replaces incoming MIDI, including the matching Low Cello region. The two copies are independent. Tracks 2–7 play their MIDI regions directly.
- For a portable copy of all seven parts, open [Still Waiting.mid](MIDI/Still%20Waiting.mid). This file contains the notes and controllers. Instrument choices depend on the player.

### Solo cello timing study

The original Logic project plays the solo from the **track 3 MIDI region**. In a render of that project, the B-flat becomes prominent around 5.84 seconds and gives way to A around 6.16 seconds. In the low-cello recording the corresponding changes are closer to 5.69 and 6.23 seconds. These are approximate pitch transitions in a mix, so they include the attack of the instrument.

[Still Waiting - Cello Timing.mid](MIDI/Still%20Waiting%20-%20Cello%20Timing.mid) is a separate audition version. The five opening solo notes have revised timing, velocities, pitch bends and expression. The B-flat now starts at 5.65 seconds, with the next A at 6.155 seconds. All other tracks and the rest of the solo are unchanged. The original Logic project and standalone script retain the first arrangement.

To compare with the same instruments, use a copy of the MIDI project. Duplicate track 3 with its settings, leave the new track empty and drag [Solo Cello - Track 3.mid](MIDI/Solo%20Cello%20-%20Track%203.mid) to bar 1 on it. This file contains the entire revised solo with its opening rest. Keep the project at 60 BPM. Mute the old solo, then swap which of the two solo tracks is muted to compare. Leave track 1 and its Scripter running.

### Running the script separately

On a software instrument track, choose **MIDI FX → Scripter → Open Script Editor**. Paste [Still Waiting.js](Scripter/Still%20Waiting.js), click **Run Script**, select a **Part** and press Play. The script follows Logic's transport from bar 1. No input region is required. See [Apple's Scripter API overview](https://support.apple.com/guide/logicpro/scripter-api-overview-lgce3905a48c/mac).

Use one instance per instrument. **Full score** sends all seven parts to a multitimbral General MIDI instrument on channels 1–7. A single cello patch would play every part with the same sound. **Repeat** restarts the script if the transport continues beyond the score. Logic's Cycle setting controls the project loop.

To try the continuous bass with the original recording, mute its Low Cello audio track, add a software cello with this script, and choose **Low Cello** and **120 BPM / 68 bars**. Keep the MIDI project on **60 BPM / 34 bars**.

## Original low-cello audio mix

Open [the Logic Pro project](Still%20Waiting%20-%20Low%20Cello.logicx) and press Space. Cycle covers bars 1 through 68, ending at the start of bar 69. The 120 BPM, 3/4 editing grid spans exactly 102 seconds. Both embedded stereo WAVs start at bar 1 and play at their original speed.

- **Orchestra** contains the full first mix, including its original cello melody and harp.
- **Low Cello** contains only the added D2 and its room tail. Mute this track to compare the first version. Leave both faders at 0 dB for the second version.

The two 48 kHz audio files sum exactly to the [low-cello master](Still-Waiting-Low-Cello.wav). The orchestral instruments are mixed together.
