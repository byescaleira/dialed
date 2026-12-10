# How Dialed creates recipes

This is the method for creating the catalog and the recipes the app generates. It rests on the research in [research/2026-12-06-how-to-create-recipes.md](research/2026-12-06-how-to-create-recipes.md). When phase 1 confirms or overturns something on the real X-M5, this document changes together with the catalog.

## Principle

**A deterministic engine at the center, several sources around it.** Every recipe, wherever it comes from, goes through the same validator (the catalog's ranges, steps and `constraints`) before it shows on screen or goes to the camera. No source, not even the AI, writes something the validator refused.

```
autoria (looks) ─┐
condições de luz ┼─► motor (look × condição) ─┐
Foundation Models ─► proposta tipada ──────────┤
EXIF de uma foto ──► leitura dos MakerNotes ───┼─► validador ─► receita ─► tela / câmera
receita digitada ──► conversão IV→V ───────────┤
Core ML (depois) ──► previsão ─────────────────┘
```

## 1. Authoring a look

A look is the aesthetic intent, independent of light: "vivid slide", "90s negative", "grainy B&W". It lives in `catalog/source/looks.json` and is written by hand, following the 13 steps of the method published by Fuji X Weekly, summarized here:

1. **Reference.** Pick 5–10 photos that show the look. Use your own photos or public-domain film scans, never someone else's recipe.
2. **Base simulation.** Choose by overall character: saturation, contrast and skin color.
3. **Dynamic range.** Decide by the curve: a film with a soft shoulder asks for DR200 or DR400.
4. **White balance in Kelvin.** Set by the color of the base, warm or cool.
5. **WB Shift.** Use it for the dominant layer: R+ pulls toward orange, B+ toward blue. The two do not happen together.
6. **Highlight and Shadow.** They draw the density curve.
7. **Color.** Adjusts overall saturation.
8. **Color Chrome Effect and FX Blue.** They give depth to saturated tones and to blue.
9. **Clarity.** Gives midtone texture. Leave it at 0 when the look does not ask for it, because it makes shooting slower.
10. **Grain.** Choose the strength and size by the ISO of the film being imitated.
11. **Sharpness and noise reduction.** The default is NR −4 and sharpness ≤ 0 for a "film" look.
12. **Test.** Shoot the scenes of the test protocol (section 7).
13. **Iteration.** Compare with the references and adjust one parameter at a time.

Each look records:
- `intent`: one sentence;
- the facets (mood, palette, era, family, subject, goal, season, environment);
- the level (beginner, medium or pro);
- `fits`: the light conditions where it works.

Optional flags:
- `wbLocked`: the condition does not touch WB, because the WB is the look;
- `keepGrain`: at night the grain drops to "weak", it does not disappear;
- `evBias`: the look asks for a brighter or darker exposure.

**Name rules:** no film brand in the name (Portra, Kodachrome, CineStill). Use own names and, if it helps, "inspired by" only in the description.

## 2. Light conditions

A condition is an adjustment per light, independent of the look. They live in `catalog/source/conditions.json`. There are 13, from the Sunny 16 classes to the indoor ones.

Each condition brings:
- the deltas, in a short language: `+n`, `=v`, `>=v`, `<=v`, over numbers or the ladders `off < weak < strong` and `dr100 < dr200 < dr400`;
- the automatic ISO range and the minimum speed;
- the suggested exposure compensation;
- the adaptation sentence shown to the user.

The `lightResolver` picks the condition from the context: indoors, sun phase, environment, snow, rain, visibility, backlight, cloud cover and shade. The order of the rules is the priority.

## 3. The engine: look × condition

`scripts/build_recipes.py` applies each condition to each compatible look and generates `catalog/generated/recipes.json`:

1. Start from the `defaults` plus the look's adjustments.
2. Apply the condition's deltas, respecting `wbLocked` and `keepGrain`.
3. Clear what does not apply: Kelvin without a temperature WB, grain size without grain, monochromatic in a color simulation.
4. Calculate the ISO: the minimum is the larger of 160 and the DR minimum (DR200 ≥ 320, DR400 ≥ 640); the maximum and the speed come from the condition.
5. Calculate the exposure: the condition's range plus the `evBias`, rounded to thirds.
6. Remove duplicates: two combinations with the same adjustments become one.
7. Calculate the facets and attributes (vividness, warmth, contrast, skin, lowLight, grain) from the adjustments and the simulation.

Today: 36 looks, 13 conditions, **232 valid recipes**, all with origin `generated` and CC BY 4.0 license. This set is also the **baseline** for any model: an AI that does not beat the engine on the test scenes does not get in.

## 3.1 Looks in video

The same look becomes a video recipe (`build_video()` in `scripts/build_recipes.py`), with its own rules:

- **Light.** A look with night or indoor conditions (`night-city`, `neon-night`, `indoor-warm`, `blue-hour`) gets the `low-light` version; one with day conditions gets the `day` one. Many have both.
- **Adjustments.** The look's simulation, balance and shift stay the same. Color goes up to +2 at most, sharpness stays 2 lower (sharp video looks harsh), DR200 by day and DR100 at night, noise reduction −2 by day and 0 at night, automatic ISO 320–3200 by day and 160–6400 at night.
- **What is left out.** Grain, Color Chrome, Color Chrome FX Blue, Clarity and tone curve do not go in, because the parameters say they apply to photo only. This is an assumption until phase 1 checks it on the camera.
- **Log.** For people who will edit, one F-Log2 recipe per official LUT: neutral color, sharpness and noise, ISO 1250–6400, fixed balance. The look comes from the LUT in editing.

## 3.2 Situations and the minimum speed

Each situation says what to do, and the engine checks whether it can be done with the person's gear:

1. **Handheld.** The slowest safe time is 1/(focal × 1.5). A lens with OIS gains half of the advertised stops (the XC15-45, with 3 stops, gains 1.5). Example: at 45 mm, 1/(45 × 1.5) ≈ 1/68, and with 1.5 stops of credit ≈ 1/24.
2. **Motion.** The subject sets another floor: still none, slow 1/60, walking 1/125, fast 1/500, very fast 1/2000.
3. **The faster of the two wins.** In the app, automatic ISO receives this time as the minimum speed. With another lens, the app redoes the calculation with its focal length and OIS.
4. **Video follows another rule.** The shutter is double the frame rate (180° rule): 1/50 or 1/100 in 50 Hz countries, 1/60 or 1/120 in 60 Hz ones. Under LED or fluorescent light, the time follows the mains frequency so bands do not appear.

## 4. Foundation Models: "describe" and "use this photo"

For people with Apple Intelligence on iOS 27 or later. Without it, the app uses facet search, which gives the same result with less conversation.

**Input:**
- text ("beach at the end of the afternoon, warm colors, nothing oversaturated");
- or a reference photo, as an `Attachment`, shrunk beforehand to spend fewer tokens.

**Flow:**
1. The model answers in a `@Generable` type that **is not the raw recipe**: it is facets (light, mood, palette, subject, era) plus intentions on a scale ("a bit warmer", "high contrast").
2. A `findLooks(facets)` tool (tool calling) returns the 3 closest looks in the catalog.
3. A `resolveLight(context)` tool uses the `lightResolver` when there is a time, weather or place.
4. The engine builds the recipe (look × condition) and applies the intentions through the `macros` (warmth, vividness, contrast, texture), which are already bounded.
5. The validator checks everything. If it refuses, the app fixes it by the rule (for example, raises the minimum ISO) and shows why.
6. The screen shows the recipe, the source look and the reason sentence.

**Why this way:** the model never picks a number out of range or a combination the camera refuses, because the engine is what writes the numbers. `@Guide` limits the scales, but the validator stays mandatory: there is a report of `anyOf` not being enforced.

**Out of scope:**
- **Adapters:** toolkit 26.0.0 is the last one and does not work on iOS 27, and each adapter is ~160 MB.
- **Private Cloud Compute:** it can be evaluated later, because it is free below 2 million first downloads, but it has a daily quota and changes the privacy conversation.
- **Context size:** read `contextSize` at run time, without assuming 8192.

## 5. Reading the recipe from a photo (EXIF)

A JPEG or HEIF photo from Fujifilm carries the recipe in the MakerNotes. The app reads the tags documented in exiftool:

| Setting | Tag | Decoding |
| --- | --- | --- |
| Simulation | FilmMode 0x1401 | value table; B&W by Saturation |
| Grain | 0x1047 (strength), 0x104c (size) | exiftool table (confirm on the X-M5) |
| Color Chrome | 0x1048 | off/weak/strong |
| FX Blue | 0x104e | off/weak/strong |
| WB fine tune | 0x100a | ÷20 on the newer cameras (confirm on the X-M5) |
| Highlight, Shadow | 0x1041, 0x1040 | −16 = +1 |
| Color, Sharpness | 0x1003, 0x1001 | table; 0x8000 = "from the simulation" |
| NR | 0x100b, 0x100e | two IDs with different scales |
| Clarity | 0x100f | ÷1000 |
| DR | 0x1402 | DR100/200/400 or auto |

**Rules:**
- A photo without MakerNotes (it went through messaging apps) → the app warns and offers "estimate from the image" (section 8).
- A photo from an X-Trans IV sensor → applies the conversion of section 6 and marks the generation.
- The result goes through the validator and becomes an `imported` recipe, the person's own, with no publication.

In phase 1: shoot the X-M5 with known values and check each tag, including the WB fine tune and the two NRs.

## 6. Recipes from other generations

X-Trans IV recipes, typed by the person or read from the EXIF, become X-Trans V like this: in Classic Chrome, Classic Neg, Eterna and Eterna Bleach Bypass, Color Chrome FX Blue drops one step (Strong → Weak, Weak → Off). The recipe gets the "converted from X-Trans IV" label. Simulations that do not exist on the X-M5 are refused with the reason.

## 7. How to evaluate a recipe

**Test protocol (per look, before it enters the catalog):**
- 6 fixed scenes: midday sun, gray sky, open shade, golden hour, warm interior and city at night;
- always the same lens and the same framing;
- RAW + JPEG.

The JPEGs with the look are compared side by side with the references. The author decides.

**Objective measure (for models, not for looks):** a ColorChecker in daylight, compared by ΔE2000 on chroma only (luminance is left out, because exposure error inflates ΔE). It is used to compare the recipe predicted by a model with the true recipe, rendered on the camera from the same RAW.

**Baseline:** the engine of section 3. A model only gets into the app if, on the test set, it gets the simulation right and ends up closer to the reference than the closest look in the catalog.

## 8. Own model (after 1.0)

**Data:**
- The camera renders the same RAWs with hundreds of catalog recipes through the RAW conversion protocol (profile d185, already deciphered in libfuji).
- Each JPEG comes out with the exact label, with no third-party rights.
- Target scale: 300 own RAWs × 232 recipes ≈ 70 thousand pairs.
- This stays an experiment until someone (we) measures whether the USB batch holds up to that volume.

**Model:**
- a light image backbone with two outputs: classification (simulation, grain, CCE, FX Blue, DR) and regression (Highlight, Shadow, Color, WB shift);
- trained on the Mac and converted to Core ML;
- target of ~5 MB, an estimate to confirm.

**Use:**
- "recipe from any photo", including without EXIF;
- the prediction goes through the validator and is fitted to the closest look to gain a name and a reason.

**Alternative:** a local model via `MLXLanguageModel` or `CoreAILanguageModel`, if the framework's open source makes this simpler than an own Core ML. The decision goes in an ADR when the phase arrives.

## 9. Popularity and discovery without collecting data

**In 1.0:**
- **Editorial collections:** by light, place, season and goal, curated in the catalog, for example "Winter in Europe", "City at night" and "Family portraits".
- **Your most used:** counted only on the device, from send to camera, save and apply, stored in the person's iCloud.
- **Trending:** dated editorial curation, no telemetry.

**Later, if it makes sense:** an optional community, with explicit consent, counting "I used this recipe" without an identifier. This changes the privacy label from "Data Not Collected" to Product Interaction and requires the user-content rules (filter, report, block).

## 10. Sharing

A shared recipe is the validated JSON:
- in a `dialed://recipe?...` link or in a QR;
- with the author when the person wants;
- with the sensor generation.

On opening, the app validates again and converts the generation if needed. In 1.0 there is no server: the link carries the whole recipe.

## 11. Origins of a recipe

| `origin.kind` | Where it comes from | Can it go in the embedded catalog? |
| --- | --- | --- |
| `original` | Hand authoring (the 12 from v1) | yes |
| `generated` | Look × condition engine | yes |
| `ai` | Foundation Models or Core ML, always through the engine | no, stays with the person |
| `imported` | EXIF, link, QR | no, stays with the person |
| `user` | Editor or typed from a blog | no, stays with the person |
| `community-link` | Link to someone else's recipe | only the link and the credit |
