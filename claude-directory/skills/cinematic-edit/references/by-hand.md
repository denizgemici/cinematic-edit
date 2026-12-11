# By hand: ffprobe and ffmpeg recipes

Contents: 1 Inventory · 2 LUT check · 3 Watching every clip · 4 Reference films · 5 Music · 6 Plan check · 7 Rendering · 8 QC · 9 NLE hand-off · 10 Speech

Every recipe uses only the user's own ffprobe and ffmpeg. Each one is written as what to run, the filter chain and what to read; build the command line yourself for the user's system. CLIP, REF, TRACK, FINAL and OFFICIAL (the official LUT file) stand for real paths; quote paths that contain spaces. Write outputs into a `work` folder in the project. Numbers come from `numbers.md`.

## 1. Inventory (frame rate first)

Run ffprobe on CLIP with errors only, showing all streams and the format, as JSON.

Read from the video stream:

| Field | What it tells you |
|---|---|
| `r_frame_rate`, `avg_frame_rate` | Capture rate. If the two differ, the clip is variable frame rate (phones): conform first |
| `nb_frames`, `duration` | Length; frames ÷ duration should match the rate |
| `pix_fmt` | `yuv420p` = 8-bit 4:2:0; `yuv420p10le` / `yuv422p10le` = 10-bit |
| `color_transfer`, `color_primaries` | `arib-std-b67` = HLG, `smpte2084` = PQ; most log files are tagged as BT.709 and must be identified otherwise |
| `side_data_list` → `rotation`, or a `rotate` tag | Vertical clips stored landscape: rotate, never zoom |
| `width`, `height` | Pixel budget for reframing |

Slow motion: a 50/60p file on a 24/25/30 timeline is real 2× slow motion; 100/120p is 4×. Some cameras record "S&Q" files already conformed (for example 25p playback of 100p capture): the stream says 25 but the motion is already slow. Sony writes both rates into the sidecar XML (`captureFps`, `formatFps`).

Log profile: Sony writes `CaptureGammaEquation` (for example `s-log3-cine`) into the sidecar XML next to the clip. Other makers store it in metadata that ffprobe does not decode: ask the human which profile was used, or check a frame (a log picture is grey, low-contrast and low-saturation; its darkest pixels sit well above black).

One frame to look at: seek to 3 s, take a single video frame and save it as a PNG in the inventory folder.

## 2. LUT check (does the official transform really convert?)

Measure the same frame (3 s in, one frame) twice, writing nothing but the measurements:

- LUT off: filter chain `signalstats` followed by `metadata` in print mode to a text file.
- LUT on: `lut3d` with OFFICIAL and tetrahedral interpolation, then the same `signalstats` and `metadata` print to a second text file.

Compare `YLOW`, `YHIGH` (10th and 90th percentile luma) and `SATAVG`:

- A real log → Rec.709 transform widens `YHIGH − YLOW` clearly and raises `SATAVG` about 1.6× or more (`numbers.md` §9).
- If the spread and saturation barely move, the picture is still log-flat: the LUT is wrong (a look LUT, another camera, another curve). **FAIL**: find the right transform.
- A LUT for another camera's log may still "pass": confirm the LUT name matches the camera and curve from §1.

Save both frames as PNGs (the second through `lut3d` with OFFICIAL, tetrahedral) and look at them side by side.

## 3. Watching every clip

Dense strips across the whole clip, through the LUT, four frames per second, 8 × 4 per page. Filter chain, in order: `lut3d` with OFFICIAL; `fps` at 4; `scale` to 360 wide keeping the aspect (even height); `drawtext` showing each frame's timestamp as hours:minutes:seconds in white on a half-transparent black box at the top left; `tile` 8x4. Use variable frame-rate output and write numbered PNG pages into the scan folder.

(Without log footage, leave out `lut3d`. If your ffmpeg has no `drawtext`, leave it out and count frames: page n, tile i = (n−1)·32 + i quarter-seconds.)

Motion and change per second, to find the busiest moments you must look at yourself: filter chain `fps` at 5, `scale` to 320 wide, `select` with the expression "scene at least 0" (so every frame gets a score), then `metadata` print of the key `lavfi.scene_score` to a text file; discard the video output.

High `scene_score` runs mark camera moves, whip pans, fire, tosses and pours. They are candidates, not defects: look at them.

Sharpness check of a candidate frame (higher = sharper; compare within the same clip only): one frame at the candidate time through `lut3d` with OFFICIAL, `edgedetect` in wires mode, `signalstats`, and a `metadata` print of the key `lavfi.signalstats.YAVG`.

For every candidate window write: start, peak, end, what happens, scale, verdict (`shot-judging.md`). Pull start, peak and end frames large before you choose: one frame at each time, through `lut3d` with OFFICIAL, saved as a PNG.

Tilt: check horizons and verticals on the large frame; straighten within the range in `numbers.md` §5.

## 4. Reference films

Cut times: run REF through `select` with the expression "scene greater than 0.3", then `metadata` print to a cuts text file; discard the output.

Each `pts_time` line is a cut. Shot lengths = differences between cuts (add 0 and the duration at the ends). ASL = mean, also note the median and the longest held shot. Fast whips and flashes can add false cuts and dissolves can hide real ones: confirm on strips (§3, four frames per second).

One frame per shot: take the midpoint of each shot as a single frame, as in §3. Palette and light: look at the frames; `signalstats` gives `YAVG` (key) and `SATAVG` (saturation) per frame.

## 5. Music

Loudness and energy per half second: run TRACK through the audio filter `ebur128` with metadata on, then `ametadata` print of the key `lavfi.r128.M` to an energy text file; discard the output.

Quiet moments and drops show as dips and jumps in momentary loudness `M`. Tempo: ask the human, or read the BPM from the track's source page; at 25 fps one beat lasts 1500 ÷ BPM frames (120 BPM = 12.5 frames). Bar 1 is a guess until a human confirms it: cut on action and on clear energy changes when unsure.

Prepare the edit audio once: convert TRACK to a 48 kHz stereo WAV in the music folder.

## 6. Plan check (by eye, line by line)

FAIL items:
- No one-sentence `idea`, or a shot without `reason`.
- A log clip without an official LUT that passed §2.
- A ramp whose last key ≠ `out − in`, or a slowdown k above capture ÷ timeline fps without `interpolate` and a frame check (`slow-motion.md` §4).
- A vertical clip with zoom instead of rotation; a reframe that upscales beyond the pixel budget (`numbers.md` §5).
- A shot window outside the clip's duration.

WARN items (fix, or write why in `reason`):
- Shots shorter than the register's minimum, or ASL far from the brief's register (`numbers.md` §2–3).
- The same moment, person or angle twice; push on more than about a third of shots.
- More than 1–2 deep ramps per 15 s; dissolves outside the allowed lengths.
- Turns not on phrases; the film not ending on the subject's result.

## 7. Rendering

Render each shot to an intermediate at the timeline frame rate, then join them.

Constant speed (example: 50p source at half speed on a 25p timeline, k = 2), with LUT, rotation and a 9:16 reframe. Input window 12.40 s to 14.00 s, no audio. Filter chain, in order:

1. `lut3d` with OFFICIAL, tetrahedral interpolation
2. `setpts` = 2 × (PTS − STARTPTS)
3. `fps` 25
4. `crop` to width ih·9/16, full height, centred horizontally
5. `scale` to 1080×1920 with lanczos
6. `setsar` 1

Encode with libx264, CRF 14, preset slow, pixel format yuv420p, into the shots folder.

- Rotation: add `transpose` 1 (clockwise) or 2 (counter-clockwise) before cropping.
- Straighten: `rotate` by the angle in radians (for −0.8°: −0.8·π/180) with the output the size of the input and black fill, then crop inside the black corners (`finishing.md`).
- Speed ramp: build the `setpts` expression from the ramp keys as in `slow-motion.md` §4 (closed-form smoothstep integral per segment), then `fps` 25. Check the frame count with ffprobe's frame counting.
- Interpolated slow motion from 24/25/30 fps: `minterpolate` to 50 fps with motion-compensated interpolation (mi_mode mci, mc_mode aobmc, me_mode bidir, vsbmc 1) before `setpts`; check every frame (`slow-motion.md` §5–6).
- Gentle grade: `eq` (brightness +0.02, contrast 1.04, saturation 1.03), `colorbalance`, `colortemperature` (small values only; `colour.md` §5).
- Stabilise (when your ffmpeg has vid.stab): pass 1 `vidstabdetect` writing a transform file next to the shot; pass 2 `vidstabtransform` reading it with smoothing 15, then `unsharp` 5:5:0.6. If the result warps or crops too much, use another window or another shot.
- Push-in: `zoompan`, or a crop that shrinks over time with an eased expression, at most the push in `numbers.md` §5.

Join hard cuts with the concat demuxer: a list file in the shots folder holds one line per shot naming its file, and the streams are copied without re-encoding into the picture file.

A dissolve between two shots: `xfade` with transition fade, duration 0.4 and the right offset, on both inputs after `settb` AVTB and `fps` 25.

Overlay a finished PNG end card with an opacity rise: loop the PNG for 3 s as a second input; on it, convert to RGBA, `fade` in over 0.6 s on the alpha only, and shift it to start at 12 s with `setpts`; then `overlay` it on the picture with the end-of-file action "pass". Encode libx264, CRF 14, yuv420p.

Music and loudness, two passes (measure first, then apply the measured values):

- Pass 1: `loudnorm` with target I −14, TP −1, LRA 11 and a summary print, on the music only; discard the output.
- Pass 2: map the picture's video and the music's audio; `loudnorm` with the same targets plus the four measured values from pass 1 (measured I, TP, LRA and threshold), then `afade` out over 1.5 s at the end; video libx264 CRF 16 yuv420p with BT.709 primaries, transfer and matrix set both by `setparams` and as output tags; audio AAC 320 kb/s; stop at the shortest stream.

Drafts: half-size `scale`, preset veryfast, CRF 23.

## 8. QC

Four checks on FINAL:

- `blackdetect` (minimum 0.04 s, pixel threshold 0.10), video only, output discarded.
- `freezedetect` (noise 0.002, minimum 0.12 s), video only, output discarded.
- `ebur128` with true-peak on, output discarded.
- ffprobe counting frames on the first video stream, showing the read frame count, frame rate, colour primaries, transfer and colour space.

What passes:

- Any black or frozen stretch you did not plan is a FAIL.
- Integrated loudness within ±1 LU of the target, true peak ≤ −1 dBTP.
- Colour tags BT.709; frame count = duration × fps.

Contact pages (every 4th frame): `select` frames whose number is divisible by 4, `scale` to 320 wide, `tile` 8x6, variable frame-rate output, numbered PNG pages in the QC folder. Also pull the frames either side of each cut.

Look at every page, then pull 2–3 full-resolution stills of the hero and the last shot.

## 9. NLE hand-off

When the grade or final cut happens in Premiere Pro or DaVinci Resolve, hand over a shot list from `edit_plan.json`: per shot the source file, source in/out (timecode), timeline position, speed or ramp keys, rotation, straighten angle, reframe, and the reason. The editor rebuilds it on the original camera files with the camera's official colour management. The full edition of this skill, in the same public repository, exports this as a timeline file.

## 10. Speech (stands in for `speech.py`)

**Align two recordings** (camera and a phone near the prompter). Clap on camera if you can. Otherwise export the audio of both as 16 kHz mono WAV (cam and far) and find the lag where their loudness envelopes match best. Line up the first sharp sound (a clap, a "p", a cough) in both by eye in an audio editor. Phone time = camera time + offset.

**Silences on each track**, then keep only the overlaps (shared silence): run each WAV through `silencedetect` with noise −40 dB and minimum 0.08 s, and read the silence start and end lines it logs. Shift the far track's times by −offset. A cut may only sit inside an interval that is silent on both. Set the noise level about 24 dB under each track's speech level.

**Who is talking** in a stretch from A to B: compare the level on both mics over 0.25 s windows. On each WAV, `asetnsamples` 4000 (0.25 s at 16 kHz), `astats` with metadata on and reset every window, then `ametadata` print of the key `lavfi.astats.Overall.RMS_level`; read the RMS lines it logs. Run the far track shifted. Where the far mic gets much louder relative to the camera mic than during the speaker's own lines, and the camera sound turns dull, someone else is talking. Listen to every such window.

**Transcript vs script:** transcribe each kept piece on its own with word times (any local Whisper) and compare with the script word by word: missing words, repeated words or phrases, restarts.

**Cut, clean and level** (pieces from one file), in one filter graph:

1. Per piece: `trim` the video to the piece's start and end with `setpts` reset to zero; `atrim` the audio to the same times with `asetpts` reset, a 0.03 s `afade` in and a 0.04 s `afade` out ending at the piece's end.
2. `concat` all pieces, one video and one audio stream.
3. On the joined audio: mono, `highpass` 80 Hz, `afftdn` (reduction 18, noise floor −44, noise tracking on), `equalizer` −2 dB at 250 Hz (Q width 1.2), `equalizer` +2 dB at 3200 Hz (Q width 1), `acompressor` (threshold −20 dB, ratio 2.5, attack 8 ms, release 120 ms, makeup 2), then pan the mono channel to both sides of a stereo pair.

Encode the video libx264 CRF 16 and the audio as 16-bit PCM in a MOV. Then two-pass loudness to −16 LUFS on the stereo result (measure with `loudnorm` at I −16, TP −1.5, LRA 11 and a JSON print; apply with the measured values and linear mode), as in §7.
