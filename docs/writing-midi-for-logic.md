# Writing MIDI for Logic

Each song's composer script writes MIDI that gets played by Logic's instruments. Logic doesn't always play a key at the pitch the script meant. This page lists the traps that have caused real problems, and how to check for each one before a song goes out.

## Bass parts sound an octave low

**Logic's bass instruments sound an octave below the key you play.** That matches how bass music is written: the part is notated an octave higher than it sounds. Roots Upright does this, and so do Logic's other bass patches.

This matters because a script usually thinks in sounding pitch. Say a script puts the bass's low F on key 29, meaning F1 at 44 Hz. Logic then plays F0, at 22 Hz.

### What it sounds like

22 Hz is below the range of hearing, so you don't hear a low note at all. A plucked string's waveform has a sharp corner in each cycle, and that corner still comes through. You hear it as a click about 22 times a second. It sounds like crackle or distortion on every bass note. Because the bass plays most of the time, it seems to come from the whole mix.

It fooled us in Cigarro de Dinero because:

- Turning the volume down doesn't help. Nothing is overloading, and the click is part of the sound itself.
- The bounced file, MP3s and other computers all have it. It's in the audio, not the playback system.
- Soloing one track at a time makes it hard to pin down, because a soloed bass just sounds like a rough, buzzy bass.
- Nothing clips. The meters stay well under 0 dB.

### How to write bass parts

Put bass keys **one octave above sounding pitch**:

| Note you want to hear | Frequency | Key to write for a Logic bass |
| --- | --- | --- |
| Low E (open E string) | 41 Hz | 40 |
| Low F | 44 Hz | 41 |
| Low D (drop-D) | 37 Hz | 38 |
| A (open A string) | 55 Hz | 45 |

A quick check: the lowest key in a bass part for a Logic bass patch should be **about 38 or higher**. A key in the 20s means the part is an octave too low.

Cigarro de Dinero's script writes the bass at sounding pitch and then raises the whole part an octave in one step, with a comment that explains why. Do the same in new scripts, so the notes in the script still read as real pitches.

This only applies to instruments that sound an octave down. Cellos, pianos, guitars, organs and orchestral basses in Logic's orchestral library sound at the key played. Check any new bass patch once before you trust it.

### If you hear crackle that doesn't go away when you turn the track down

1. Solo the track and bounce a few bars.
2. Measure the gap between clicks. If it's the same every time while a note holds, it's the note's own cycle: 1 ÷ gap = the frequency.
3. If that frequency is half of what the note should be, the part is an octave low. Transpose the region +12 to test it, then fix the script.

## Logic changes a region's Transpose on import

When you import a MIDI file, Logic sometimes sets the region's **Transpose** on its own. The Flamenco Guitar in Cigarro de Dinero came in at +12. After importing a part, select its region, check that Transpose in the region inspector reads 0, and fix it if it doesn't.

## Other causes of clicks

These also caused clicks in Cigarro de Dinero. They're smaller than the bass problem, but worth avoiding.

- **Very short notes on sampled instruments.** A note-off a few milliseconds after the note starts cuts the sample off and clicks. Guitars and hand percussion are the worst. Give each note a minimum sounding length, about a quarter to half a beat, unless the same key is struck again first.
- **Separate timing offsets per track.** If every track gets its own small random timing offset, hits that should land together come out a few milliseconds apart. Hundreds of those little flams sound gritty in the full mix. Share the offset across tracks for each grid position, so shared hits still land together.
- **Saturation plugins.** Drive and saturation settings in patches (Phat FX, Vintage Tube EQ drive, ChromaGlow) add grit. Check them if a track sounds dirty.

## Before bouncing

- Bass parts sit an octave above sounding pitch (lowest key about 38 or higher).
- Every imported region's Transpose is 0, unless a song's README says otherwise.
- Bounce with Normalize set to **Overload Protection Only**. Full normalizing pushes the file right up to 0 dB, and an MP3 made from it can clip when it's played.

## Songs to check

L'Été Indien, Presto has a bass part that goes down to key 26, written at sounding pitch (low D in drop-D). If it's played on one of Logic's bass patches, it will sound an octave low. Raise it 12 semitones, or check it against the table above.
