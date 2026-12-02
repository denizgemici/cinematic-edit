# Colour craft: palette, separation, skin and looks

`colour.md` gets the picture **correct** (log transform, balance, safe ranges, matching maths, delivery). This file is about making it **beautiful**: how a colourist thinks about palette, how the subject is separated from the world, what skin needs, how each genre behaves, and a set of looks written as recipes. Read `colour.md` first; nothing here overrides its technical rules.

Where this file gives numbers they come from measured reference frames (film stills from public frame archives), measured rejected and approved deliveries, or colour-science sources. Numbers marked **[heuristic]** are starting values to calibrate on your own frames. Hues are CIELab/LCh angles (h_ab) unless written "HSV". Luma Y is Rec.709, full range 0–100 %; curve points and channel limits (p99.5 ≤ 250, "max channel") are 8-bit RGB code values 0–255. Chroma C is Lab chroma.

## Contents
1. Principles
2. Palette theory: what a palette is
3. Separation: tonal contrast before colour contrast
4. How a colourist actually works
5. Look development from a reference
6. Skin
7. Genre specifics
8. Looks as recipes
9. Failures and how to detect them
10. Checklist
11. Sources

---

## 1. Principles

1. **A grade has two halves: a restrained palette and local light.** Most "it doesn't look graded" complaints are one of them missing. A frame with correct balance, neutral everywhere and no fall-off reads as "contrast + saturation", not as colour grading.
2. **Light decides where the eye goes; colour decides how it feels.** Answer "where is the brightest place in the frame?" before choosing any hue. If it is not the subject, fix that first.
3. **Colour is shown by holding it back.** In the measured film references, mean chroma outside the hero object sits around C 5–19 and p95 around 12–40. Saturation is the last tool, never the separation tool.
4. **One film, one family.** The dominant hue may change between scenes (warm interior, green train, teal street), but the black floor, contrast shape and saturation level stay the same across the film.
5. **A reference beats taste.** When the human gives a reference, the target is the reference, measured (§5). A clean grade you invented reads as wrong next to it.
6. **Reference frames are direction, not law.** A film can hold dark and bright scenes side by side. Think about what the shot needs; don't copy numbers blindly.
7. **Dark and warm, never garish** is a sensible default for premium hospitality and food, as long as the subject stays bright enough for a phone (§3.4).

## 2. Palette theory: what a palette is

A palette is not a list of colours. It answers three questions:
1. **What colour is the world** (the environment, most of the frame)?
2. **What colour does the subject fall on?**
3. **What separates the two:** a hue difference, a brightness difference, or both?

### 2.1 Classic schemes, as used in grading
| Scheme | What it is | Use it for | Risk |
|---|---|---|---|
| Analogous | neighbouring hues (amber–orange–brown) | calm, warm, intimate; food, interiors, nature | flat if light has no shape |
| Complementary | opposite hues (orange/teal, red/green) | tension, separation of a small subject | a painted-on look if applied to every hue |
| Split-complementary | a base plus the two neighbours of its opposite | complementary contrast with less tension | — |
| Triadic / tetradic | three or four spaced hues | stylised, playful | needs one clearly dominant hue |

Default build: **1 dominant + 1 supporting + 1 accent, the rest neutral** [heuristic]. Warm = energy, cool = calm; red reads as tension, blue as calm.

### 2.2 Seven palette logics seen again and again in film stills
1. **Single family, luminance steps only.** Every colour from one hue family; the subject is separated by being the lightest step of the same hue, not by another hue. Gives closeness, obsession or warmth. Needs strong light shape or it goes flat.
2. **Cool world, small warm subject.** The environment holds about 55–75 % of the frame in a muted cool tone; the warm accent (a red dress, skin, a mustard boat) holds about 5–25 %. Above ~25 % the accent stops being an accent.
3. **Warm world, the opposite hue hidden in the deepest shadows.** In warm interiors the darkest tones lean very dark green rather than brown, while light and wood stay orange. Brown shadows continue the orange and turn the frame to mud; near-black green makes the orange glow. The opposite hue appears only in the darkest areas.
4. **Bridge tones between warm and cool.** On beaches, two or three muted tones (cream, sage) sit between warm sand and cool sea. Hard teal-against-orange looks painted on; bridge tones look like one light.
5. **Four colours, equal weight, all pulled to pastel.** Same brightness, low saturation, deliberately flat light. Only when a storybook idea asks for flatness.
6. **Dusk: colour changes with height.** Upper sky stays cool; the warm band hugs the horizon and covers roughly a quarter of the frame. A frame that is orange all over reads as a colour card, not a sunset. The subject is either a silhouette or lit by its own practical lamp.
7. **Light pool.** One bright pool, fast fall-off. Measured centre/edge median ratios in good dinner and kitchen frames run about 2–12; a warm-looking frame with ratio ~1.0 has no fall-off at all.

### 2.3 What each tonal zone gets
| Zone | Typical colour | Why |
|---|---|---|
| Shadows | warm scene: the muted opposite hue or neutral; cool scene: navy-green; daylight sea: almost neutral | colour in shadows only works because little of it is seen; daylight shadows are rarely tinted |
| Mid-tones / environment | the scene's dominant hue, at its most muted | covers most of the area; saturated here tires the eye |
| Subject | the environment's opposite hue, or the lightest step of the same hue | without a hue or brightness difference it disappears |
| Highlights | never pure white: cream in a warm world, slightly cool or grey in a cool world | measured before/after pairs show the grade tints the whites |

- **A palette is also a luminance ladder.** Most good palette strips have 2–3 near-black swatches, 3–4 mids and 2–3 lights.
- **Whites have a colour.** Keep pure white only where the product must read true (a hero plate, a garment). Elsewhere whites are cream (b* +3..+10) or slightly cool.
- **Two temperatures in most frames:** the dominant one wide, the opposite one small and sparse. Saturated swatches are a small part of the strip, usually a red or a mustard.

## 3. Separation: tonal contrast before colour contrast

### 3.1 Tonal contrast does the heavy lifting
- A "one light moody set-up" graded three ways (three different colour schemes) measured almost identical luma (p5/median/p95 ≈ 0/25/140 in all three). Light is independent of colour; fix light first.
- **Contrast without contour is the first cause of "video look"; using saturation where separation was needed is the second.** Build contour with a soft toe, steeper mids, gentle shoulder (`colour.md` §5.2) and separate with luminance and hue-by-luminance, not global saturation.
- **Separation by tone-dependent hue** [heuristic]: shadows cool and dense, highlights warm, mids neutral. Lab targets: pixels at L* 10–30 b* −1..−4; L* 70–90 b* +2..+6; L* 45–55 |a*|,|b*| ≤ 1.5. In warm food and interiors use the warm-shadow version instead (§7.1).

### 3.2 Colour contrast
- Opposite hues side by side make each other look more saturated, so a small complementary subject separates even without a brightness difference.
- Keep the accent small (5–25 % of the frame) and saturated only there. The world stays muted.
- Mixed light is a gift: a cool window (b* < −5) beside warm tungsten (b* > +20) reads cinematic. Do not neutralise both [heuristic].

### 3.3 Local light (the second half of the grade)
- Do it by **darkening the surround**, not brightening the subject: −0.4..−0.8 stop on everything except the subject, the subject almost untouched. A before/after study of a professional edit showed exactly this: three soft gradient zones pulled down 0.4–0.7 stop, the subject band barely touched.
- Target [heuristic]: subject mean Y at least 15 points above the surround; centre/edge median ratio about 1.8–3.0 for daylight food, 2–5 for dark kitchens and night tables, 2–3.5 for faces, ~1.0–1.2 for open seascapes.
- The mask follows the subject's shape (plate, face, counter, a band of window light, a diagonal shaft). It is large and soft, never a visible circle or halo, and its edge never crosses a flat sky, wall or water.
- A vignette is not local light: it has no direction. Crushing blacks is not local light either: it kills shadow detail without making the surround fall off.
- **Day and night are opposite.** At night and indoors the subject is brighter than the world (frame median Y 16–50 %). On a daylight sea the frame median is high (about 51–75 %) and the subject is often the **darkest** mark on a bright ground. Don't force a dark fall-off onto bright seascapes; separate them with horizontal bands (sky, sea, sand) and a subject of opposite value.

### 3.4 How dark is too dark
Clients reject films where the **subject** is dark, not films where the room is dark. Keep room medians low if the look asks for it (night interior 28–38 %), but hero subject ≥ 55 %, food and faces ≥ 40 %, and subject ≥ 15 points above the frame median measured on a 270×480 downscale [heuristic]. Text over the picture needs ≥ 4.5:1 contrast against its local background.

## 4. How a colourist actually works

### 4.1 Layers: balance, shot, look
- **Balance** (per clip): exposure, white balance/tint, black and white points. Only these three moves at first, like printer lights; no wheels yet. Neutral patch after balance: |R−G|, |B−G| ≤ 3 (8-bit).
- **Shot/secondaries** (per clip): skin, sky, food, LED fixes, local light masks.
- **Look** (one shared layer or node for the whole film): contrast shape, tone split, density, subtractive saturation, film texture. The look may carry a shared contrast shape and a creative density offset, never per-shot exposure fixes. Test: toggling the look on a grey ramp moves mid-grey by < 2 % Y [heuristic].
- Do not start every clip with the same fixed "contrast + saturation" block. It makes every film look the same and nothing like grading.

### 4.2 Order inside the grade
Transform → exposure/WB → **contrast with a chosen pivot** → saturation (judged after contrast, because contrast raises perceived saturation) → wheels (small) → secondaries → look → texture. Pivot at the key level: 0.30–0.40 low-key, 0.45–0.55 daylight [heuristic].

### 4.3 The tools and what each is for
| Tool | Use for | Keep within [heuristic] |
|---|---|---|
| Curves (master) | contour: toe, mid slope, shoulder | S-curve deviation ±6–10 of 255; more tears contrast |
| Lift/gamma/gain wheels | neutralise first, then a small tone split | shadow puck 5–12 % of radius, highlights 4–10 %, mids 0–6 %; never to the edge |
| Hue vs Sat | mute hues the palette doesn't contain (−30..−60) | prefer negative moves; positive moves are how frames go cheap |
| Hue vs Hue | pull off-palette hues toward the palette (sea toward turquoise, yellow-green toward olive) | ≤ 10–15° for LED cleanup; anchor skin with flat points at ~0° and ~45° HSV |
| Hue vs Luma | density: darken saturated reds, blues, magentas 5–12 % (skin ≤ 3 %) | never on large flat areas of compressed footage (sky, sea, walls block up) |
| Luma vs Sat | subtractive roll-off: 70–80 % saturation below Y 8 % and above 90 %; deep shadows 40–60 % in noisy night shots | no positive values |
| Sat vs Sat | compress the most saturated colours (100 % → 85–90 %) | — |
| HSL key | last resort for one object; wide, soft key with denoise/blur | hue shift inside a key ≤ 10°, no sharpening |
| Masks | local light, sky/building separation | large, soft, shape-following |

### 4.4 Density instead of saturation
Film gets **darker** as it gets more saturated; digital gets brighter. Bright saturated colour is the video signature. Emulate density with hue-vs-luma and sat-vs-sat (table above). Check: the mean Y of the most saturated 10 % of pixels is not brighter than the neutral mean, and pixels with one 8-bit RGB channel at 255 and the others below 200 stay under 0.5 %.

### 4.5 Restraint and drift
- At most **three colour moves** make a look: one tone split, one saturation decision, one secondary [heuristic].
- Saturation creeps up over a session. Finished grades can usually lose another 5–10 %; if mean saturation rose > 10 % over the balanced base unintentionally, take 5–10 back.
- Your eye adapts. Re-measure the first shot after the last, and compare every grade to the ungraded frame and the reference.
- Automatic match tools are a starting point only; read back what they changed and undo if saturation moved by more than ~15.

### 4.6 Palette building and palette matching
Extract a palette from a reference still: downscale to ~256 px, convert to Lab, k-means with k = 8, sort centres by L*, group L* < 35 dark, 35–65 mid, > 65 light, keep each cluster's pixel share. Add a 36-bin hue histogram and mean saturation. Then grade toward it:
1. Set black and white points to the reference's L* range.
2. Shadow wheel toward the dark group's mean a*/b*; highlight wheel toward the light group's.
3. Mids almost neutral; the dominant hue via a secondary or hue curve toward the reference saturation.
4. Mute hues absent from the reference (pure red, vivid green, bright blue) −30..−60.
5. Roll saturation off at both ends.

Match scores [heuristic]: weighted palette distance (each reference centre to the nearest graded centre, ΔE76) < 8 very good, < 12 good, > 20 a different look; L* p5/p50/p95 within 6; mean chroma within 6; hue-histogram intersection > 0.6. If the content differs from the reference, the palette gives direction only; forcing it breaks the picture. Never derive the target palette from your own earlier frames.

## 5. Look development from a reference

Do this once per film, before touching parameters:
1. **Footage check:** bit depth, transform proven, post-transform median Y (< 25 % = under), chroma noise in a flat dark patch, light type (neutral |a*| > 6 means coloured LED). Footage health outranks creative intent: never choose a look the clip cannot carry.
2. **Brief card:** what is sold (the hero), any fixed brand colour, the one emotion, the real time of day and dominant light, platform and screen, how healthy the footage is.
3. **Reference fingerprint** on 3–5 frames: p0.5, p50, p99.5 Y; p25–p75 slope; mean and p95 saturation; mean a*/b* of shadows (Y < 25 %) and highlights (Y > 70 %); k = 5 dominant hues and their shares; face luma and skin chroma. No reference? Use the client's last 6–9 published frames as the default board.
4. **Feasibility gate** [heuristic]: reference blacks < 2 % but footage is 8-bit or under-exposed → floor at 3–5 %. Reference saturation > 45 % but footage noisy or under pink LED → cap at 35 %. Reference key < 30 % and delivery is a phone reel → lift the key to ≥ 38 %.
5. **Pick a look family** from §7–8 by content.
6. **Hero shot:** grade the best-exposed, most representative shot; accept when it is within ±10 % on the fingerprint numbers, tones within ±1 b*, dominant hue within ±8°. Lock it.
7. **Match the rest** to the hero (`colour.md` §6). Never match across a scene boundary: sunset terrace and LED interior each get their own hero.
8. **A second look only when location or light changes,** built as a copy of the first that may change only temperature intent, saturation (±8) and vignette. Curve shape, black floor and tone-split angles stay; the two blocks agree within ±10° on shadow/highlight hue, ±1 % black floor, ±10 % mid slope [heuristic].
9. **Time of day in one film:** the look stays, the balance moves. Example targets [heuristic]: daylight neutral b* 0..+2, sunset +4..+8 (skin at most 5° warmer), night face key 5–10 % lower than day, black p1 unchanged.

## 6. Skin

### 6.1 The rule that came from a rejected delivery
A pass that pushed every face to one tone (Lab hue ≈ 52°, chroma ≈ 32) and removed natural cheek and nose red was rejected as "jaundiced". The corrected, approved target for that light-skinned subject in neutral light was **Lab hue ≈ 43–45°, chroma ≈ 24**. Generalise it this way:
- Measure each person's own skin in the most neutral light and protect it. Light/rosy skin often sits 38–47°, olive and deep skin higher (`colour.md` §5.4). Above the person's real tone reads jaundiced, below reads sunburnt.
- **Move the mean, keep every pixel's offset.** Never flatten faces to one hue/chroma; that erases life.
- "Make it stronger" means more light and contrast, not more yellow.
- Check faces against the original side by side at **full size**; small previews hid this exact error.
- Some celebrated film stills run warmer skin (C > 40, hue ≈ 50°). Don't copy that onto commercial skin.

### 6.2 Quick measures
- HSV: skin hue 12–30°, centre about 18–24°, S 0.20–0.55. Below 5° (or above 345°) = magenta face; above 35° = jaundiced. Do not mix HSV and Lab angles.
- Normalised RGB on face mid-tones [heuristic]: R−G ≈ 0.10–0.14 and B−G ≈ −0.08..−0.14 is balanced. B−G above −0.05 = pink shift; R−G above 0.18 = orange shift.
- Vectorscope: the skin line (~123°, I-line) is a guide; ethnicity changes distance from centre more than angle.
- Measure on the face mask's luma P25–P75 only. Under coloured light shadows run redder, mids carry the true colour, the brightest 10–15 % take the light's colour; let those drift 10–20° toward the light.
- Interviews: face 1.6–2.5× brighter than background [heuristic].

### 6.3 Fix order
Primaries first. If the face mid-tone is still outside HSV 5–30° after balance, then a hue-vs-hue/hue-vs-sat move with skin anchored, and an HSL key only as a last resort. Magenta faces under LED: tint toward green in small steps (about −3 units at a time) before any key. In food shots keep hands separate from the food and slightly less saturated.

## 7. Genre specifics

### 7.1 Food
- **Shadows neutral or warm-brown, never teal or blue.** Measured references: food shadows a*/b* around −1..+4 / −2..+3 (clean) or +2..+13 / +2..+14 (warm dark kitchen). Blue shadows are switched off completely in food beauty shots.
- **Chroma:** reference food shots measured C p95 16–57; rejected deliveries measured 48–77. Target food shots C p95 ≤ 42, everything else ≤ 32 [heuristic].
- **Highlights cream**, b* +10..+25 in a dark warm kitchen; keep pure white only on the hero plate (Y 85–96 %, |a|,|b| ≤ 3, tungsten allowance R−B ≤ +6).
- Greens hue 90–130°, S 35–60 %; greens drifting toward yellow look stale, so don't rotate them warm. Reds p95 S ≤ 80 %. Silver fish stays silver: don't push the tint into blue-green, don't saturate it.
- Food goes yellow easily: lower saturation, not only temperature.
- Darkening a scene never darkens the plate. Steam needs its highlights; ease highlight compression there.
- A turquoise plate rim or tablecloth can be what makes a frame read "oversaturated"; mute that band, not the food.

### 7.2 Restaurants and hospitality
- **Night interior, warm low-key** [heuristic]: blacks 2–3 %, room median 28–38 %, hero 55–70 %, whites b* +4..+8, shadow chroma ≤ 6, no teal, gentle vignette.
- **Candle-lit stone room:** tablecloth b* +8..+14, a* 0..+3; faces and food Y 40–55 %, stone 20–35 %, frame median ≥ 18 %; candle halo hue stays 28–42°, skin ≤ 32° HSV.
- **Practicals** (bulbs, candles, signs) are accents and never set the global balance; a tungsten halo stays warm (HSV 25–45°).
- **Coloured light: identity or pollution?** If the colour is the venue's identity (pink salon, neon bar), correct it partly and leave a white towel or wall at a* +4..+8. If it is pollution (a cheap strip spilling on a white cloth), correct fully to |a*| ≤ 2. Apply about 50 % of the full neutralising tint first, then at most 70 % [heuristic]. Cheap LED bands (green 90–150°, magenta 290–340° HSV) get muted −30..−60 % without touching skin.
- **Cocktails:** the drink is the hero (Y 55–70 %, its hue +5..+15 saturation in a key); ice and glass edges stay near neutral (|a|,|b| ≤ 4).
- **Night club:** high contrast, no tone split, every channel p99.5 ≤ 250, area below 1 % Y ≤ 8 %.

### 7.3 Sea, sky, golden hour
- **Sea is turquoise, not blue.** Target mid-tone a* −10..−16, b* −6..+6; sea C p95 ≤ 32, p95 Y ≤ 85; no channel above 250. A flat cobalt or neon cyan sea is the cheap version (a rejected example measured a* −31). Shift blue toward green with hue-vs-hue and pull the bright end down; don't solve it with saturation.
- Reference daylight seas measured C p95 about 20–32. Usually the sea is darker than the sky.
- **Lilac/violet is a small-area colour**: in sky and reflections a* +9..+16, b* −14..−20, never a whole-frame wash.
- **Sky vs white building is a luma split**: building Y ≥ 78 %, sky ≤ 45 % when the look wants a deep sky. Do it with a band or shape mask, not hue-vs-luma.
- **Sunset:** warm band ≤ 25 % of the frame, outside the sun disc Y ≤ 92 %, sea median about half the sky median. Don't over-saturate sky orange (the channel clips).
- **Golden-hour look** (measured from a reference set of 54 cinema frames): median Y p5/50/95 ≈ 3/25/77 %; b* shadows ≈ +4, mids ≈ +12, lights ≈ +19; chroma p95 ≈ 31. Cream-yellow sky, olive greens, warm dark shadows.
- Aegean/Mediterranean daylight [heuristic]: sea HSV hue 190–210°, S 35–55 %; sky 205–220°, S 20–40 %; whitewash neutral-warm; sand/stone 30–45°.

### 7.4 Architecture and interiors
- Stone hue 30–45° HSV, S 15–30 %; greens −5..−10 saturation; sky p99.5 ≤ 96 %.
- White façades read cream (warm world) rather than hospital white; muted blue shutters keep the façade looking lit by one light. Teal grades turn white walls into hospital walls.
- High-contrast "bright building, deep sky" is built with masks and exposure, never with sky saturation alone.
- Straight verticals are part of the colour job's credibility too (see `finishing.md`).

### 7.5 Fashion and product
- **Accuracy beats mood.** Garment or packaging ΔE2000 ≤ 3–4 against the real product; background |a*|,|b*| ≤ 2; no tone split or hue rotation inside the garment's hue band (≤ 3°).
- A creative LUT or heavy split tone can turn a green sweater navy or a beige coat white; forcing a beige garment to white turned skin pink in practice.
- Non-log phone or 709 footage: touch lightly; adjust luma contrast, never garment hue.
- Pastel fashion recipe in §8.

## 8. Looks as recipes

Tool-neutral: "shadow wheel 200–210° small" means push the lift/shadow tone toward that hue by a small amount (a few % of the puck radius). All values are [heuristic] starting points; the **Target** column is what you measure.

| Look | Build | Target | Use / avoid |
|---|---|---|---|
| **Warm low-key earth** (analog coffee → taupe → cream) | low-key curve; small warm shadow and highlight wheels; strong subtractive saturation; blue, cyan, green muted or pushed to olive; surround darkened with a soft mask | mean S ≈ 0.15–0.22; blacks deep but **warm brown**, never blue; mids olive-grey/taupe; highlights cream-beige, soft roll-off, no clip; one-side window light, background 1–2 stops under. Example ladder: `#0e0b09 #1f1a16 #3a332c #5a5047 #7d7266 #a2958a #c9bba8 #e6dccb` | kitchens, prep, rustic food; no teal, no complementary pair |
| **Print-film feel** (2383-style, without a LUT) | curve 0→4, 30→20, 64→56, 128→132, 190→204, 230→236, 255→246; shadows 200–210° 8–12 %, highlights 40–45° 6–10 %; blue toward cyan 6–10°, yellow-green toward yellow 5°; greens −15 sat; top and bottom 10 % sat −20..−25 | blacks 2–4 %, whites 90–94 %, shadow b* −2..−5, highlight b* +4..+8, mean S 0.22–0.32 | general cinematic; print stocks push blues cyan and reds away from yellow, so re-check skin |
| **Daylight negative** (250D-style) | warm +small after neutralising; curve 0→8, 64→60, 128→130, 192→198, 255→246; highlights 45° ~5 %, shadows 200° ~3 %; greens −10..−20, orange +5 | blacks 3–5 %, whites 90–93 %, highlight b* +3..+6, shadow b* 0..−2, skin C 20–30, mean S 0.25–0.35 | terraces, daytime hospitality |
| **Tungsten night** (500T-style) | balance 5–15 units cooler than "correct" so lamp cores sit b* +15..+25 and a neutral wall in shadow b* −3..−8; curve (8-bit code values) 0→6, 25→18, 128→124, 255→240; shadows 190–200° 10–15 %, highlights 35–40° 8–12 %; magenta 300–340° −30..−50; bottom 15 % sat −40..−50; stronger vignette | mean Y 15–28 %, blacks 1–3 %, faces 35–45 %, shadow chroma < 6 | bars, evening dining; keep faces bright enough |
| **Soft low-saturation** (Eterna-style) | lifted toe 0→12, compressed top 255→238; overall sat 80–88; shadows 180–190° 6–10 %; reds −10..−15, greens −15 | blacks 4–6 %, whites 88–92 %, mean S 0.16–0.24 | calm, nostalgic; measure, bundled "Eterna" cubes are often contrasty, not this |
| **Restrained teal-orange (ads)** | protect skin first (key it, give back +5 sat), then shadows 195–200° 8–12 %, highlights 35–45° 5–8 %; pull 180–240° toward 195–205° by ≤ 10°; blue −10, aqua +5, green −15 | skin hue moves < 3°, shadow b* −3..−6, highlight b* +3..+8, blacks 2–3 %, whites 93–95 % | only if the reference asks; never on food |
| **Warm Mediterranean summer** | warm +6..+12 after neutralising on a white wall; curve (8-bit code values) 0→6, 128→134, 192→204, 255→248; highlights 45–50° 6–10 %, shadows 200° 3–5 %; sea toward 185–195° (turquoise, not navy); greens toward olive; aqua +10..+15 | white cloth Y 92–95 %, b* +3..+8 (cream, ≤ +10); sea Lab hue 200–225°, C 25–40; blacks 3–4 % | seaside daytime |
| **Subtle bleach bypass** | sat 60–70; contrast +10..+20; top 20 % sat −40 | blacks 0–2 %, whites 95–98 %, mean S 0.12–0.20, skin C ≥ 14 | nightlife accents only; **never food** |
| **Clean food** | plate neutral ±2; reds +3..+5° toward orange; red/orange +8..+12 sat; blue −10 | plate Y 93–96 %, b* 0..+3; blacks 2–3 %; sauces max channel ≤ 250 | bright product food |
| **Low-key night** | mean Y 12–20 %; curve (8-bit code values) 0→2, 40→26, 160→168, 255→235; bottom 25 % sat −50; vignette with soft feather | face Y 35–45 % and the brightest object; corner/centre Y 0.55–0.75 | moody dinners |
| **Pastel fashion** | lifted toe 0→16; faded 15–25; sat 85–92; top saturation compressed; garment band hue shift ≤ 3° | blacks 6–10 %; garment hue ±3°, C ±15 % | light, airy fashion |
| **Scandinavian neutral** | greys b* −1..−3; sat 75–85; green −30, yellow −15, blue −10; green toward sage | blacks 4–6 %, mean S 0.12–0.20 | interiors, architecture |
| **70s warm vintage** | warm +15..+25; lifted toe 0→18; top compressed; blue channel 0→6, 255→225; faded 20–35; blue −30, green −20 | blacks 7–12 % (faded) or 1–3 % (cinema); highlight b* +10..+18 | period pieces only |

Bundled film-emulation looks from an NLE: only as a last layer at 20–40 % (commercial) or 40–60 % (stylised), never 100 %, never on log. Measured at 100 % they lift mid-grey by 0 to about +0.6 stop and some tint the 90 % grey green; re-measure grey and blacks after. A light-themed film may want highlights up and shadows down rather than a colour move.

## 9. Failures and how to detect them

`colour.md` §8 lists the cheap/"AI" symptoms (teal-orange everywhere, milky or muddy blacks, HDR halo, candy colour). These are the craft failures on top of them:

| Failure | How to detect | Fix |
|---|---|---|
| "Not graded, just contrast + saturation" | same fixed block on every clip; shadow, mid and highlight bands all near neutral a*/b*; no fall-off | build a palette (§4.6) and local light (§3.3) |
| Bright, no fall-off | centre/edge median ratio ≈ 0.9–1.2 on food or faces; p95 high on everything | darken the surround −0.4..−0.8 stop with a soft mask |
| "Local light" by crushed blacks | Blacks pushed very hard; area below 1 % Y grows, surround median barely moves | use exposure on an inverted mask; blacks only set the floor |
| Visible halo or "spotlight" | a round brightness ring around the subject; mask edge crossing sky, wall or water | bigger, softer, shape-following mask, a band or diagonal shaft, or none |
| Muddy teal shadows | shadow chroma > 12 with hue 170–200° | shrink the shadow push; desaturate shadows −20 |
| Teal in food | food shadow b* < −2 | shadows neutral or warm |
| Jaundiced or flattened skin | skin Lab hue ≫ person's own (e.g. 52° vs 44°), chroma ~32; face hue spread collapsed | move means only, restore per-pixel variation |
| Magenta or pink faces under LED | HSV hue < 5° or > 345°, S > 0.55; B−G > −0.05 | tint on neutrals in small steps, LED band muted, skin anchored |
| Oversaturated "filter" frame | mean HSV S > 0.5–0.7, or food C p95 > 45; whites yellow | lower saturation, then temperature |
| Blue/cobalt sea, neon cyan | sea mid a* > −6, or a* ≪ −20 with high C; B/G channel clipping | hue toward turquoise, compress bright end |
| Sky never darkens | sky median ≈ building median | luma mask on the sky region |
| Whole frame one colour at sunset | warm band > 25 % of area | keep upper sky cool, warm only at the horizon |
| Positive hue-vs-sat "to make the colour pop" | any positive values on curves | mute the others instead; separate with light |
| Shot-to-shot colour jumps | neighbouring shots skin ΔE00 > 3 (fail > 6), hue jump > 5° reads as different light | match to the hero; same scene, same warmth |
| A shot shot on stills/another camera looks foreign | cooler whites, lower saturation (e.g. 0.26–0.31 vs 0.35–0.55), flatter contrast | its own correction to match the hero, or drop it |
| Over-strong vignette | corners > 0.7 stop below centre | ≤ 0.3–0.5 stop, wide feather, or none |

## 10. Checklist

Before grading:
- [ ] Transform proven (`colour.md` §4); footage health noted (bit depth, under-exposure, LED).
- [ ] Brief card written; one emotion, the hero, real time of day.
- [ ] Reference fingerprint measured; feasibility gate applied; palette extracted (light/mid/dark).
- [ ] Look family chosen; written as one sentence ("warm low-key earth: brown blacks, cream highlights, one-side light").

While grading:
- [ ] Balance → contrast with pivot → saturation → secondaries → look, in that order; look on one shared layer.
- [ ] Brightest place in each frame is the subject; surround darkened, subject ≥ 15 points above it.
- [ ] Palette restrained: off-palette hues muted, accent ≤ 25 % of area, whites tinted except the hero product.
- [ ] Density, not saturation; no positive hue-vs-sat; mean saturation not crept > 10 % over base.
- [ ] Skin: each person's own hue kept (approved example ≈ Lab 43–45°, C ≈ 24), per-pixel variation intact, checked at full size against the original.
- [ ] Genre checks: food shadows neutral/warm, sea turquoise, sky separated by luma, garment ΔE ≤ 3–4.

Before delivery:
- [ ] Hero within ±10 % of the reference fingerprint; others matched (`colour.md` §6).
- [ ] Side-by-side sheet: reference, hero, and one frame every ~3 s with the palette strip; read the film as a whole.
- [ ] Subject and faces bright enough for a phone; no visible mask edges; no halo.
- [ ] Measured on the delivered file, not the timeline (`colour.md` §9).

## 11. Sources

- Film colour schemes (complementary, analogous, triadic): https://www.cined.com/film-color-schemes-cinematic-color-design/
- Highlight and shadow roll-off: https://blog.frame.io/2024/09/16/what-is-rolloff-a-pro-colorist-explains/
- Skin tones and the skin line: https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/
- Restrained teal and orange: https://beverlyboy.com/film-technology/stylized-palettes-teal-orange-done-tastefully-by-constraint/
- Film stills used for measurements: https://film-grab.com/
