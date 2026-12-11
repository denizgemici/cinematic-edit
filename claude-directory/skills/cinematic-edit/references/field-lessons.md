# Field lessons: mistakes that cost real jobs

Each lesson below comes from a real delivery that went wrong first. Read this file before any colour, stabilising or export batch. Every lesson is a check you can run, not a feeling.

## 1. One transform per source class, proven per clip

A job often mixes log clips (S-Log3, F-Log2, V-Log…) with clips shot in Rec.709 on the same camera. The most repeated mistake is giving a clip the wrong input transform: a log transform on a Rec.709 clip (crushed, over-contrasty, wrong colour) or no transform on a log clip (flat, grey, "looks like log").

- Split the clips into classes **by measurement**, not by name or by memory: the camera's own metadata (Sony XML gamma, Fujifilm maker note, `probe.py`), plus a quick look at the histogram (log sits in a narrow band, black around code value 95 on S-Log3).
- Write the two lists down (e.g. `log: C0398–C0416`, `rec709: C0417–C0559`) and keep them in the job notes.
- **Before any export, read the project back** (the NLE project file, the plan JSON) and list, for every clip, which input transform and which working/output colour setting it really has. Compare the list with the two classes. A single mismatch stops the batch.
- Pull one frame per class and set it beside the camera original. The log clip must look converted; the Rec.709 clip must look like its own original, not darker or more saturated.

## 2. Intermediate files lose the log tag

Stabilisers and converters (Gyroflow, ffmpeg, transcoders) write a new file. The new file usually carries a plain Rec.709 or "RGB full" tag and no longer says it is log. The NLE then treats a log picture as display-ready.

- After any intermediate step, choose the input transform **by the source file's name** (from the class lists in §1), never by the intermediate file's metadata.
- Check the range: a 10-bit log original in full range stays full range after the intermediate; a wrong range guess shows as lifted blacks or clipped whites.

## 3. Grade dark log inside the scene-referred space

Underexposed log (1.5–2 stops under is common at events) falls apart if you convert it to Rec.709 first and then lift it: the display transform has already compressed the shadows, so lifting them stretches a few code values into tearing, noise and colour shifts (often magenta in the blacks).

- Fix exposure **before** the display transform: in a wide-gamut / scene-referred working space (ACEScct, DaVinci Wide Gamut, or the NLE's "wide gamut, tone-mapped" colour setup), or with the camera maker's exposure offset.
- Then let the output tone mapping bring it to Rec.709. Grade on top of that.
- If a clip still needs more than about 2 stops, tell the human it will be noisy; do not hide it with heavy contrast.

## 4. White balance measurements lie in mixed light

- Do not build white balance from per-luminance-bin channel curves; one wrong bin turns the whole clip orange. Use one gain per channel.
- Do not exclude saturated pixels when the scene is warm (candles, tungsten): what is left is biased and the result swings yellow. Measure bright near-neutral areas, or match the ratios of a clip from the same scene that was shot in Rec.709 and looks right.
- After any automatic balance, look at the frame. Numbers that "match" can still look wrong.

## 5. Exports: check the container, not the size

- NLE export presets with the same name can live in different format folders (e.g. "Apple ProRes 422" under MXF OP1a and under QuickTime). The MXF one writes an MXF file even if you name it `.mov`. ffprobe then reports "moov atom not found" and the file looks broken when it is not.
- After every export, read the format name, duration, codec and frame count with ffprobe and compare the frame count with the source. Judge the file by this, never by its size or by whether it is still growing.
- Do not close the project, quit the NLE or start the next job while an export is still writing. If a scripted export call returns before the file is finished, poll the file until it is valid, then continue.

## 6. Two GPU jobs halve both

Stabilising (Gyroflow) and exporting (NLE) both lean on the GPU. Running them together made one 75 s 4K 50p export take about 15 minutes instead of about 4. Finish the stabilising batch first, or run them on different machines. Tell the human the real reason when they ask why it is slow.

## 7. Bound every search

When the human asks "where is X", search the obvious places first, in this order: the project's own folders, the camera-card folders, the desktop and the browser's save folder, the editing app's project files (they list the media paths they use). Use the camera's file numbering to reason: cameras number clips in sequence, so a shoot on a given day must sit between the numbers of the shoots before and after it. Stop after a few minutes, say what you checked and what you found, and ask where else to look. A 15-minute silent disk crawl is a failure even if it finds the file.

## 8. End cards

- The end card arrives where the content ends. A camera file's own black tail is covered by the card; leave no black gap unless the brand asks for one.
- If the content does not end on its own, the card dissolves in over the middle of the last shot and the film keeps its length and its sound.
- Check every delivered file's last seconds before delivery; a missing end card is the most common "small" mistake a client notices.

## 9. Duplicates

Before handing over a delivery folder, compare files by content, not by name: same duration plus same audio checksum (an MD5 of the decoded audio stream, which ffmpeg can print) means the same edit even if the video was encoded twice. Say which ones are duplicates and let the human choose.

## 10. Keep this file growing

When a delivery goes wrong, add the lesson here in the same shape: what happened, the check that would have caught it, and where in the workflow the check goes.
