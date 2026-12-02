# Typography in practice

This file goes deeper than `type-and-motion.md` on the type itself: which pairings survived real client work, sizes per format, optical centring, glyph and licence checks, text-free masters and legibility. `type-and-motion.md` stays the authority on overlays, entrance presets and safe zones; where the two overlap they agree. Lessons come from many rounds of brand films, posters-to-motion jobs and LED screens; values marked **[heuristic]** are working rules, not measured standards.

## Contents
1. Order of authority
2. Pairings that worked, and ones that failed
3. Hierarchy and sizes per format
4. Tracking, kerning, leading, figures
5. Optical centring in boxes and plates
6. No decoration
7. Supplied fonts and text are never changed
8. Glyph coverage: Turkish and other diacritics
9. Licence checks
10. Text-free masters
11. How text enters: per-line scene logic
12. Legibility without boxes
13. Checklist

---

## 1. Order of authority

1. **The client's layout file** (PSD/AI/end card): fonts, sizes, positions and colours are measured from it. If a flat PNG/MP4 export disagrees with the layout file, the layout file wins.
2. **The brand's own font files and rules.** Never a system font or a look-alike download when the brand has a face.
3. **The approved reference** the client or director supplied.
4. Only then this file.

Every text decision needs a source. Keep a short **source sheet** with the delivery: for each text element, which file it came from and which measurement (font, size, position, colour). No source, no decision.

## 2. Pairings that worked, and ones that failed

**Approved in practice:**

| Register | Display | Secondary | Notes |
|---|---|---|---|
| Editorial / restaurant poster | Big, heavy, soft serif; cream; two lines; tight leading (1.0–1.05) | One small condensed all-caps line under it, nothing else | The most consistently liked system. |
| Prestige place film | Thin or italic serif title, fixed in one place | none | Plates change underneath by hard cuts; the title never moves. |
| Classic brand serif | The brand's book serif, lowercase wordmark | Letter-spaced line where spaces sit between letters | Only when the brand itself uses the spaced style. |
| Evening venue / hotel | High-contrast Didone serif, 96–210 px on 1080 wide | Tracked caps sans 500–600, 28–32 px (the floor), letter-spacing 4–9 px | Metallic accent only if it is a brand colour. |
| Wide display slogan | Wide sans, 96 px, two lines, warm off-white (about 244, 240, 232) placed in the dark top area | none | Entrance: blur 10 → 0 and tracking +18 px → 0 together, 1.7 s ease-out; exit 0.33 s. Approved as "soft, forming slowly". |
| Two names credit | Medium geometric sans, ~30 px on 1080 wide | A large, thin drawn × between them (~128 px tall, 4 px stroke), centred on the names' x-height | The × is drawn, not typed; it reads as type, not decoration. |
| Loud fast-food register | One heavy condensed italic in one accent colour | none | One short claim per beat (about 1–1.5 s), type may bleed off frame, extreme product close-up behind. |

**Rejected in practice:**
- A self-chosen heavy condensed caps face, white with a soft shadow, rotating upright with a camera roll. Font, design and motion were all rejected. **Lesson:** before designing type yourself, get a visual reference or show one still of the final layout.
- Stickers, 3D-extruded type, camera shakes and light tunnels around type ("too busy").
- Substituting a look-alike serif (Baskerville, Didot, Bodoni) for the brand's own serif. Brand face always.
- A thin white serif with a soft shadow on bright sky: the pixels were sharp, but it **read as blurry**. The fix was a heavier weight (semibold), a larger size and no shadow at all.
- A cluttered retro flyer redesign for a prestige brand. Prestige brands get small touches on the supplied layout, never a busy re-layout.

**Rules that follow:** maximum two faces; one typographic system per film; a heavy face only when it is the brand's or the register is loud on purpose.

## 3. Hierarchy and sizes per format

Two levels are enough: **hero line** and, rarely, **one secondary line**. Never put a small secondary line under a hero sentence in a cinematic film (it breaks the composition); never split one sentence across two scenes (viewers forget the first half).

Sizes as a share of frame height scale across formats; pixel values are that share of the native canvas height, then raised to the floor where needed. The floor (last row) wins over every row above it.

| Element | Share of frame height | 9:16 1080×1920 | 4:5 1080×1350 | 16:9 1920×1080 |
|---|---|---|---|---|
| Hero, thin serif | 4–6% | 80–120 px | 60–90 px | 48–72 px |
| Hero, heavy display | 5–9% | 96–170 px | 70–120 px | 56–96 px |
| Small tracked caps | 2–3.3% | 40–64 px | 32–48 px | 28–36 px |
| Secondary line | 2.6–3% (never below the floor) | 50–58 px | 36–40 px | 28–32 px |
| Absolute floor | 2.6% of the **short** side | 28 px | 28 px | 28 px |

- Width check: a hero line under 7–8% of the frame **width** in cap-height terms tends to be called "too small" on phones **[heuristic]**. Clients complained about tiny text far more often than about large text.
- Bilingual cards: the primary language comes first and larger. Equal sizes for both languages were criticised.
- 4:5 feed posts: the profile grid shows a 3:4 crop, so keep key text inside the central ~1012 px of width **[heuristic]**.

**LED and cinema screens.**
- **Physical LED panels:** work in millimetres on the real panel, then convert: `px = mm × panel_px_width / panel_mm_width`. On a coarse-pitch menu panel, list text needed ≥ 39 mm, prices ≥ 34 mm, footnotes ≤ 30 mm, at most 8 lines per column, and the same list keeps the same size and column position from page to page. Give each cap at least 7–9 LED pixels of height so glyph shapes survive **[heuristic]**; a common signage rule is cap height ≥ viewing distance / 120 for comfortable reading **[heuristic]**.
- **Odd LED canvases** (very wide, very short strips with aspect ratios beyond 25:1, curved or wraparound screens, tall portrait panels): text fills most of the strip height; scrolling bands read well at about 1100 px/s on screen, rendered at 60 fps to avoid judder. Several screens side by side never change at the same moment; change zones in turn with soft dissolves.
- **Cinema pre-show (1920×1080, 24/25 fps):** the 16:9 sizes work because the screen is big, but **hold time** is what fails: every line stays long enough to be read by the back row (read-time rule in `numbers.md` §2, never under 2 s). Avoid full-frame pure-white type cards in a dark auditorium; use warm off-white **[heuristic]**.

## 4. Tracking, kerning, leading, figures

| Setting | Value |
|---|---|
| Heavy or soft display serif | tracking 0 to +0.02 em; never negative on thin serifs |
| Small all-caps lines | +0.15 to +0.3 em (at 22–32 px that is about 4–9 px) |
| Lowercase body | 0; never track lowercase, except a brand's own spaced-letter style |
| Display leading | 1.0–1.05 (tight); never above 1.1 |
| Caption/body leading | 1.2–1.4 |
| Lines per card | 1–2 |

- **Kerning on:** browsers and Remotion kern by default (`font-kerning: normal`); in Pillow use the Raqm layout engine (`ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)`), otherwise pairs are not kerned. Check display pairs by eye at 200%: AV, To, Ty, Ye, LT, r., f', and Turkish İ next to a round letter **[heuristic]**.
- **Optical kerning** helps when a display face has poor built-in pairs: adjust individual pairs, never the whole line.
- **Figures:** phone numbers, dates and prices use lining figures (`font-variant-numeric: lining-nums`); counters or changing numbers use tabular figures so the line does not wobble (`tabular-nums`). Some brand or display fonts have no figures at all (see §8); set prices in the brand's secondary face with a small currency word, never a fallback font.

## 5. Optical centring in boxes and plates

A text "centred" by the line box is not centred: the line box includes ascender and descender space, so caps and digits sit high in a plate. Centre the **visible** height.

Metrics in px at the font size: ascender `A`, descender `D` (positive), cap height `C` (or x-height `X` for all-lowercase text). Target: the visible middle at the box centre `Yc`.

- **Baseline:** `B = Yc + C / 2` (use `X / 2` for lowercase-only text).
- If the renderer anchors the **top of the line box:** `top = B − A`.
- If the renderer **vertically centres the line box** (a "VCENTER" style flag): `y = Yc + (C − A + D) / 2`.
- In Pillow: `draw.text((x, B), text, font=f, anchor="ls")`, with `C = −f.getbbox("H", anchor="ls")[1]`. Do not use `anchor="mm"`: it centres between ascender and descender, not on the caps.
- **Box height** for stacked rows comes from visible heights too: `pad + C + gap + C + pad`.
- **Horizontal:** centre the ink bounding box, not the advance width; side bearings and a trailing period shift the line.
- **Groups** (logo + text, a name + price block): measure the visible bounds of the whole group and centre that.

**Check by numbers, not by eye:** render the text layer alone, take the alpha's ink bounding box inside the box, and compare gaps.

```python
from PIL import Image
def gaps(png, box):                       # box = (x0, y0, x1, y1)
    a = Image.open(png).getchannel("A").crop(box).point(lambda v: 255 if v > 8 else 0)
    l, t, r, b = a.getbbox()
    w, h = box[2] - box[0], box[3] - box[1]
    return {"top": t, "bottom": h - b, "left": l, "right": w - r}
# pass: |top − bottom| ≤ 1 px and |left − right| ≤ 1 px
```

## 6. No decoration

Typography is type only: size, weight, spacing, colour and place. No flanking dashes ("— 25 OCT —"), hairline rules, underline accents, brackets, frames, numbering labels (01/02), pill chips or monospace tags. They read as cheap and as template output. A drawn element that **replaces a character** (a thin × between two names) is type, not decoration.

## 7. Supplied fonts and text are never changed

- Use the client's words exactly: same words, order, capitalisation and punctuation. Never add a word, a weekday, a descriptor or a closing line of your own. If an official closing card exists, use it verbatim.
- **Layout files:** export the text layers 1:1 at their canvas positions and animate only those. If the layout's fonts are not installed, use the file's own rendered text pixels; never re-set them in another face.
- **Supplied text images and logos:** composite as given. No shadow, halo, outline or recolouring; the order given is the order of appearance.
- **Logos:** use the original logo file, not one re-rasterised from a layout's embedded object (those are often low resolution and look soft). Vector sources: rasterise at 2–3× final size, then downsample.
- A brand's deliberate quirk (for example, a small dotted lowercase i inside an all-caps headline) is kept as is.
- "Keep the fonts, change only the entrances" is a common brief: then only timing and motion are yours.

## 8. Glyph coverage: Turkish and other diacritics

Check coverage **before** designing, not at render. Missing glyphs are silently replaced by a fallback font (a different weight and shape in the middle of a word) or drawn with a fake dot.

```python
# glyphs.py — python3 glyphs.py Font.ttf copy.txt
import sys
from fontTools.ttLib import TTFont
f = TTFont(sys.argv[1], fontNumber=0)          # fontNumber selects a face in a .ttc
cmap = f.getBestCmap()
text = open(sys.argv[2], encoding="utf-8").read()
need = sorted({c for c in text if not c.isspace()} | set("İıŞşĞğÇçÖöÜü’0123456789"))
miss = [f"{c} U+{ord(c):04X}" for c in need if ord(c) not in cmap]
print("missing:", ", ".join(miss) or "none")
```

What such a check found across a working collection of about twenty display fonts:
- Most OFL families (Cormorant Garamond, Oswald, Anton, Barlow Condensed, Big Shoulders, Josefin Sans, Teko) covered Turkish fully.
- Techno and monospace display faces (Orbitron, Share Tech Mono) lacked İ, Ş, ş, Ğ, ğ.
- Several condensed display faces lacked the ₺ sign; a demo font had **no figures at all**.
- A logo-like display font lacked İ, and the renderer drew a dot on its own.

Also check:
- **Uppercasing:** `toLocaleUpperCase("tr-TR")` (i → İ, ı → I). Python's `str.upper()` is not locale-aware; map `i → İ` yourself before uppercasing Turkish.
- **Apostrophe:** Turkish attaches suffixes to proper names with one ("İstanbul’da"); use U+2019 and make sure the face has it.
- **Other languages:** Romanian ș ț take a comma below (U+0219, U+021B), not the cedilla forms; Polish ł ą ę; Czech ř ů; German ß and capital ẞ; Vietnamese stacked marks need fonts built for them.
- **Clipping:** marks above caps (İ Ğ Ö Ü) and cedillas (Ç Ş) need room; masks need ~1.5 em height (`type-and-motion.md` §3).
- In a browser renderer, confirm the face actually loaded (`document.fonts.check('96px "Brand"', "İĞŞ")`) and render one still holding every special glyph of the copy at 200%.
- If the brand face lacks a glyph, tell the client which ones; do not patch in a look-alike glyph silently.

## 9. Licence checks

- Read the font's own licence fields: `name` ID 13 (licence text) and ID 14 (licence URL), plus `OS/2.fsType` (0 = installable, 2 = restricted, 4 = preview and print, 8 = editable embedding).
- **SIL Open Font License (OFL):** free for commercial video and print, including logos and ads. The font may not be sold on its own; a modified version may not use a Reserved Font Name.
- Files marked **DEMO**, "Personal Use" or "Free for personal use" are not for ads. Use them for a mock-up only, and say so.
- Fonts supplied in a client's brand folder are assumed licensed by the client; report missing glyphs, not licence doubts.
- Never commit or redistribute font files with a project or a public repository; reference them by name and source.

## 10. Text-free masters

Plan every delivery with a **text-free version** from the start (one switch in the build, not a re-edit):
- same cut, same grade, same sound; all on-screen slogans and lines removed;
- the brand's closing card stays, because it is part of the film;
- delivered next to the texted version in its own subfolder, named the same with a "no text" suffix.

It lets the client reuse the film with other copy, in other languages or in their own edit. Keep each text layer also as a separate alpha render (ProRes 4444 or PNG sequence) when the job may come back for copy changes **[heuristic]**.

## 11. How text enters: per-line scene logic

- **Read every line and give it a moment.** Interpret meaning through **order and emphasis** (the name first, the date landing on a musical hit), not through props: no suns, slot-machine digits, spinning clocks or bouncing letters.
- **Overlap, do not queue.** Elements start at irregular, overlapping times, from different directions; everything has landed within about 3 s. A layout revealed layer by layer from top to bottom with slow fades was rejected as "a child's toy".
- A frame or border that belongs to the layout forms at the very start, never mid-film.
- **The last frame is the exact supplied layout**, assembled, so the information can be read.
- Text never moves while it is read; continuous life lives on the plate (slow push, parallax). In the final card, text is pixel-exact and unresampled.
- Cut-out photos that end at the frame edge never move; only light and opacity change on them.
- Recurring patterns that worked: a **fixed title** over changing plates; a **one-word swap** in place (first word fixed, second word changes about once a second, 3–4 swaps, then stop); a **claim per beat** in loud registers.
- Letters that flip or rotate can briefly spell real words; scan such transitions frame by frame.
- Entrance curves, durations and staggers: `type-and-motion.md` §6–8.

## 12. Legibility without boxes

- **Place first:** plan calm negative space at the edit stage; measure the plate under the text across the whole hold (mean luminance and texture; thresholds in `type-and-motion.md` §5).
- **Contrast target:** about 4.5:1 between text colour and the mean plate under it **[heuristic, borrowed from WCAG]**.
- **Weight before effects:** if thin type struggles, go heavier and larger before anything else. No boxes, gradients, strokes, glows or local darkening; at most a tight shadow (1–2 px offset, ≤ 2 px blur, ≤ 40% opacity), and on bright skies none at all.
- **Colour from the image:** cream, warm off-white, stone or dark ink, never pure #FFFFFF on warm footage.
- **Sharpness:** draw type at final pixel size. Never upscale a raster, never run the final card through camera scale or resampling, and avoid blur on thin type (blur only on large display layers, ending exactly at 0).
- **Compression:** hairlines under ~2 px at 1080 shimmer after H.264; prefer weights whose thinnest stroke is ≥ 2 px **[heuristic]**.
- **Phone test:** view the frame at about one third size; if the hero line is not readable at a glance, it is too small **[heuristic]**.
- Text placed **behind** a subject needs a clean matte; a rough one is worse than no layering.

## 13. Checklist

- [ ] Every text element has a source (layout file, brand rules, reference) written in the source sheet.
- [ ] Copy is exactly the client's: no added words, same order and capitalisation; no secondary line under the hero; no sentence split across scenes.
- [ ] Brand font or an approved pairing; ≤ 2 faces; no look-alike substitutes.
- [ ] `glyphs.py` run on the real copy: nothing missing (İ ı Ş ş Ğ ğ Ç Ö Ü ’ figures, currency); locale-aware uppercase.
- [ ] Licence fields read; no demo or personal-use font in a delivery.
- [ ] Sizes inside the table for the format; LED text checked in millimetres; cinema hold times checked.
- [ ] Tracking, leading and figure style as in §4; kerning engine on.
- [ ] Text in boxes optically centred and verified by ink-bbox gaps (≤ 1 px difference).
- [ ] No dashes, rules, frames, chips or numbering around text.
- [ ] Entrances overlap, all landed within ~3 s; final frame equals the supplied layout.
- [ ] Contrast from place, weight and colour; no boxes or patches; type rendered at final size.
- [ ] Text-free master rendered alongside, closing card kept.
