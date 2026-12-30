# Still Waiting

[Listen to the title study](Still-Waiting.wav) for *Cartyx – Name We Carry*. This is an AI-generated demo for musical review. No music has been added to the game.

**[Version 2 · Low cello](../Still-Waiting-Low-Cello.wav)** adds a single bowed D2 beneath the opening harp. OpenAI Sound generated the separate note. It swells through the first pause and recedes as the melody enters. The mix adds EQ, a volume curve and a short stereo room tail to the new part only. From 0:11 onward the audio is identical to the original. Both versions loop over the same 102 seconds. Version 2 measures −19.0 LUFS integrated and −5.6 dBTP.

### Compare the orchestra in sync

Run `python3 still-waiting/review/compare.py` from the repository root and open `still-waiting/Still-Waiting-Compare.html`. The generated page embeds all four recordings for offline playback. **B** is the [Logic orchestra](Still-Waiting-Orchestra.mp3). **A** defaults to the [original](Still-Waiting.mp3). The menu also offers the low cello opening and the previous Logic mix.

Choose **Horn swell** to start at 1:03. Enable **Loop passage** to repeat just that section. Press **A** or **B** to switch recordings without moving the playhead. Space pauses or resumes. **From start** returns to the entire 1:42 loop.

### Listening notes

**The aim is to hear someone waiting for a reply.** Two harp notes leave space for a low, bowed phrase. A high woodwind answers, the room briefly fills with strings, and the solo returns alone. The ending should leave the listener hoping for an answer on the next pass.

| Time | What to listen for |
| --- | --- |
| 0:00 | Two plucks and a breath. The cello enters about five seconds in. |
| 0:19 | The higher voice answers. Listen for the space between the lines. |
| 0:48 | The orchestra opens out. Keep the warmth through the swell around 1:05. |
| 1:19 | The cello comes back into the foreground. |
| 1:34 | Start here to hear the sustained tail lead back into the harp. |

## Musical references

- **Nobuo Uematsu, Final Fantasy, *Prelude*.** Later versions build a larger orchestral statement from a spare opening, as [The Sound Architect traces through the series](https://www.thesoundarchitect.co.uk/evolution-theme-final-fantasys-prelude/). Use that pacing. Give Cartyx its own signature in the gaps between sounds. Keep the theme and harp writing independent.
- **Gabriel Fauré, *Élégie*, Op. 24.** Listen for the contrast between the steady accompaniment and the expressive low solo described in the [Peabody program notes](https://peabody.contentdm.oclc.org/digital/api/collection/p16613coll31/id/5401/download#page=2). Let the bow stretch the ends of phrases while the pulse stays calm.
- **Maurice Ravel, *Pavane pour une infante défunte*.** The [1910 orchestration](https://www.laphil.com/works/pavane-for-a-dead-princess) and its [use of plucked strings and harp](https://www.greeleyphil.org/program-notes/pavane-pour-une-infante-dfunte-by-maurice-ravel) suggest a light touch. Save the full string sound for one short passage.

These works informed the brief. No external score, audio, sampled passage or MIDI was used as input. For any future classical adaptation, verify the particular edition and territory first. The [Demets 1910 orchestral materials](https://imslp.org/wiki/Pavane_pour_une_Infante_d%C3%A9funte_%28Ravel%2C_Maurice%29) are one historical lead. A new arrangement leaves the underlying public-domain music available to everyone. A modern recording has separate rights. See [17 USC §103](https://www.copyright.gov/title17/92chap1.html#103) and the [Copyright Office guide for musicians](https://www.copyright.gov/engage/musicians/).

## Commission for release

Ask a composer experienced in interactive scores to write a fresh theme from the emotional brief. Use the demo for pacing only. Ask for two contrasting 20-second openings, then a complete looping mock-up. Test the first five seconds and three consecutive passes before booking the players. Avoid a big closing cadence, a literal nursery tune or a repeated dramatic climax.

**Preferred session** — solo cello, English horn, harp, two French horns and chamber strings (6/5/4/3/2). Give the two soloists room for natural breaths and bow changes. Record the ensemble in one room with a stereo main pair, room microphones and solo spots. Record separate passes for any parts that need to be muted independently. Include several bars on either side of the loop and capture a natural ending for a soundtrack release.

| Recording option | What to ask for |
| --- | --- |
| [MUSA, Prague](https://www.musa.cz/services-film-game.html) | First choice for the custom ensemble. They advertise remote direction, stem delivery and a recording buyout. Request an itemized quote including the soloists, score preparation, separate passes, mix and releases. |
| [Vienna Synchron Stage shared sessions](https://www.synchronstage.com/shared-sessions) | The listed full-orchestra slot is €5,450 for 50 minutes of recording within an hour, with a six-minute music limit. Confirm pricing and availability. Harp is absent from the listed lineup. Budget for it separately, along with composition, orchestration and final mixing/mastering. |

**Rights to secure before production** — have entertainment counsel review signed transfers to the intended game owner for both the original composition, including arrangement and publishing rights, and the master recording. Obtain written performer and production clearances. Cover worldwide use for the full lawful term, edits, loops, new arrangements, sequels, trailers, monetized streams, soundtrack distribution and sublicensing. Confirm any retained royalties, union obligations, third-party materials and Content ID restrictions in writing. A recording session buyout alone does not document the composer's transfer. See [17 USC §204](https://www.copyright.gov/title17/92chap2.html#204).

**Why commission a new theme** — [OpenAI’s individual terms](https://openai.com/policies/terms-of-use/) and [business agreement](https://openai.com/policies/services-agreement/) assign available output rights to the applicable user or customer, subject to law. Similar output is possible. Under [U.S. Copyright Office guidance](https://www.copyright.gov/newsnet/2025/1060.html), prompts alone do not establish human authorship. Do not assume exclusive rights to this generated music. Confirm the applicable contract and release territories with counsel.

**Final delivery** — collect the signed agreements, score and parts, MIDI and tempo map, editable session, raw multitracks and aligned stems. Request 48 kHz/24-bit lossless stereo masters of both the loop and concert ending, plus a dithered 16-bit game copy. Audition the exposed solos on headphones and the full swell on small speakers in stereo and mono. Check that the menu sounds remain intelligible.

## Demo playback and provenance

OpenAI Sound generated a 126-second stereo instrumental from a text brief. The edit removes a repeated opening and extended tail, balances the solo against the ensemble, gently adjusts EQ and stereo width, and blends 2.08 seconds of held strings into the opening pre-roll. The file boundary falls on adjacent samples after the blend. This is a stereo mix without separate instrument tracks.

- **File** — 48,000 Hz stereo PCM, 16-bit WAV, 102 seconds. Loop all 4,896,000 frames from frame 0 to the exclusive end. No extra fades at the repeat.
- **Measured** — −19.0 LUFS integrated, −5.6 dBTP peak, 11.4 LU loudness range. Auditioned the transition and checked three consecutive passes. No in-game test yet.
- **Future Unreal setup** — [import the 16-bit WAV](https://dev.epicgames.com/documentation/unreal-engine/importing-audio-files?lang=en-US), enable whole-file looping on a stereo [MetaSound Wave Player](https://dev.epicgames.com/documentation/en-us/unreal-engine/metasounds-the-next-generation-sound-sources-in-unreal-engine), and keep one non-spatial music instance alive across menu changes. Fade on exit. Verify the cooked build across multiple repeats before shipping.
