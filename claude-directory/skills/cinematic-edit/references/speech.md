# Speech: editing people who talk

Interviews, testimonials, piece-to-camera, founder stories, prompted reads (someone off camera reads each line and the speaker repeats it). Everywhere else in this skill a talking person is a dead moment; here the words are the film. This edition has no bundled tools: wherever this file names `speech.py`, use the recipe in `by-hand.md` §10. The picture rules still apply (one idea, beauty first, finished shots); this file adds what speech needs.

## 1. Laws

1. **Only the speaker is heard.** No prompter, interviewer, crew, "okay, again", whisper, cough or laugh from off camera. Not at the head of a piece, not as a tail under the next cut, not as a muffled voice behind the speaker. If you can hear it, it is in the film.
2. **Every delivered version holds the whole message.** If the brief is a script, every film says the whole script, from first word to last, in the right order. A half-text version is not a short version; it is a broken one. Different lengths come from different takes or a tighter read, never from dropping lines.
3. **Cut only where every microphone is silent.** The camera mic, the lav and any second recorder. A cut that is clean on the speaker's mic can still carry the prompter's tail on the room sound, and the room sound is in the mix.
4. **Prove each piece separately.** Transcribing the whole file once hides tails: the model merges a whisper into the next sentence or invents a duplicate. Re-transcribe each kept piece on its own, with its padding, and listen to its edges.
5. **The human should never have to find a fault for you.** If a reviewer could hear it, your check should have caught it first. Report what you did not check.

## 2. Recording you can work with (tell the crew next time)

- Speaker on a lav (or a close shotgun). A lav keeps the consonants bright; a voice from across the room arrives dull. That difference is what the tools measure.
- **A second recorder near the other voices** (a phone next to the prompter or interviewer). It is the best detector of everything that must not be in the film.
- Clap or say a word on camera at the start, so recordings align. `speech.py align` (or the matching recipe in `by-hand.md` §10) works without it, but a clap removes doubt.
- Leave a breath of silence before and after every line. Prompters who read over the end of the speaker's line make clean cuts impossible.
- Record 10 s of room tone per setup.

## 3. Workflow

```
[ ] 1 probe.py on all clips (fps, rotation, HLG/log), sync check of audio vs picture
[ ] 2 speech.py align CAMERA PHONE      -> offset per pair (match < 0.3 = check by ear)
[ ] 3 transcribe with word times (any Whisper build the human runs; JSON with segments[].words[])
[ ] 4 map every line of the script to its takes; pick the best complete read per line
[ ] 5 write speech_plan.json (pieces in source seconds, the far mic per source)
[ ] 6 speech.py snap  -> edges move into silence shared by every mic
[ ] 7 speech.py check -> FAIL = another voice inside; WARN = listen at these seconds
[ ] 8 re-transcribe every kept piece separately; speech.py coverage vs the script
[ ] 9 speech.py render --clean (or export and finish in the NLE)
[ ] 10 watch it: mouth matches sound, no tails, no jump that hurts; critic; honest report
```

### Choosing takes

- For each script line, list every take that says it completely. Rank by: delivery (sounds like a person, not a reading), no stumble, eyes to lens, face and hands composed, light consistent with neighbours.
- **Stumbles and false starts** ("in Paris— in Paris, okay, again") go entirely, including the restart word. Keep the clean restart only if it is a full, natural read.
- Fillers (um, er), lip smacks and audible inhales at the head of a piece go. A natural breath *inside* a sentence stays; removing all breaths sounds robotic.
- Do not build a sentence from word-level splices unless the picture is covered (B-roll, a cutaway). On camera, cut at sentence or clause boundaries.

### Jump cuts

A cut between two takes of the same framing jumps. Options, best first:
1. Alternate scale between takes (wide / medium / close), or a punch-in of 10–20 % on the second piece (`reframe`; mind the pixel budget in `numbers.md`).
2. Cover the cut with B-roll that illustrates the line (the product, the place, hands at work). Sound continues under it.
3. An honest, rhythmic jump cut, used as a style on a fast social piece. Never one lonely jump in an otherwise smooth film.

### J- and L-cuts

Let the speaker's voice start under the end of a B-roll shot (J) or carry over the first frames of B-roll (L). It hides edits and feels produced. Audio edges still obey law 3: the *audio* cut sits in shared silence even when the picture cut does not.

## 4. Who is talking: the measurements

`speech.py who NEAR FAR --offset S` gives every 0.25 s window a score: the level difference between the near mic (speaker) and the far mic (other voices) plus how bright the sound is on the near mic, each z-scored over the whole file, smoothed over three windows. A two-cluster split over the file sets the threshold. It is built to be cautious: on a real prompted interview it caught every prompter piece and flagged 2 of 11 clean pieces for a listen.

- **FAIL** in `check` = two or more consecutive "other" windows inside a piece. Listen; if it really is the speaker (whispering, turning away from the lav), note it and move on.
- **WARN** = a single dull window, or another voice within 0.3 s of an edge. Listen to those seconds.
- **UNCHECKED** = no far mic for that source, or the two voices do not separate. Check by ear and by mouth (below).
- If the speaker is the louder voice on both mics, the score still works because the far mic sits nearer the other voice. If you only have one mic, the score cannot separate voices; fall back to mouth movement and listening.

**Mouth vs sound.** Where you can, measure mouth opening per frame (face landmarks; e.g. Apple Vision on macOS, MediaPipe elsewhere) and compare with audio energy: sound above about −30 dB while the speaker's mouth barely moves is someone else, or a lip-sync error. Check the finished film this way too, not only the sources.

**Silence.** `speech.py silence A B@OFFSET` lists silences shared by every track (each track below its own loud level minus 24 dB, at least 80 ms). `snap` moves each edge into the nearest one within 0.6 s: the in point near the end of the silence (80 ms before speech), the out point a little after speech ends (150 ms). An edge with no shared silence nearby is reported: choose another take or cover the cut.

## 5. Dialogue sound

Order: clean → level → mix. `speech.py render --clean` applies a conservative chain; tune by ear.

| Step | Default | Why |
|---|---|---|
| High-pass | 80 Hz | handling, traffic, air-con rumble |
| Denoise | `afftdn nr=18, nf=−44 dB` | steady hiss; more than about 20 dB reduction gets watery [heuristic] |
| Mud cut | −2 dB at 250 Hz | boxy rooms, lav on chest |
| Presence | +2 dB at 3.2 kHz | intelligibility on phone speakers |
| Compressor | 2.5:1, −20 dB, 8 ms / 120 ms | evens a read without pumping |
| Loudness | −16 LUFS integrated, −1.5 dBTP, two passes, measured on the stereo output | speech-led social target (`sound-music.md` working rules) |

- Phone recordings (iPhone) are often HLG video with fine audio; the picture needs a tone map (`colour.md`), the sound usually needs only the high-pass and level.
- Mono speech goes out dual-mono. Measure loudness after the pan: dual-mono reads about 3 LU louder than the mono it came from.
- Fades of 30–40 ms on every audio edge; no hard audio cuts.
- Room tone under gaps you shortened, so silence does not "drop out".
- Music under speech sits at least 8 LU below it (`sound-music.md`); duck with 100–300 ms ramps.
- If a muffled, distant or doubled voice is audible anywhere, the piece fails. Do not try to denoise a prompter away; replace the piece.

## 6. Transcripts and coverage

- Transcribe locally with word timestamps (any Whisper build: whisper.cpp, faster-whisper, MLX). Pass the language; give the script as the initial prompt so names are spelled right.
- Whisper hallucinates on silence and music and smooths over stumbles. Never trust one pass over the whole file to prove a cut is clean (law 4).
- `speech.py coverage WORDS.json SCRIPT.txt` aligns what was heard with the script: missing words, extra words (with times) and repeats (a word or a 2–4 word phrase said twice in a row). It exits 1 when words are missing or repeated. Small wording differences can be allowed by the brief ("this or similar text"); missing meaning cannot.
- Diacritics count: compare in Unicode NFC (the script does).

## 7. Report

Say for each film: which takes, the script coverage result, the `check` result per piece (and which WARNs you listened to), loudness, and what you did not check (no far mic for some pieces, mouth check not run, not heard on a phone speaker).
