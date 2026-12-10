# Catalog

`catalog.json` is the app's data source. It follows `schema.json` (JSON Schema 2020-12) and is validated by `scripts/validate_catalog.py`, which checks the format and the camera rules.

```bash
python3 -I scripts/validate_catalog.py --verbose
```

| Block | What it is for |
| --- | --- |
| `levels` | What each level (Beginner, Medium, Pro) shows |
| `cameras` | The X-M5: banks C1–C4 (each one photo or video), simulation dial, channels (BLE, USB, Wi-Fi), ISO, shutter, AF, drive, aspect ratios, stabilization and video |
| `lenses` | 34 profiles: the XC15-45, the lenses most cited for the X-M5 and the sheets from the 2026-12-08 research (Fujifilm, Sigma, Viltrox, TTArtisan and a generic manual lens), with filter thread, magnification and blades when there is a source |
| `filters` | Fixed NDs (ND8, ND64, ND1000), a generic variable ND of 1–5 stops and the NiSi ND-VARIO 46 mm, with thread, range, color cast and where the "X" shows up |
| `flashes` | 9 flashes with a Fujifilm hot shoe: guide number (and the zoom it was measured at), minimum power, TTL, HSS, head, radio, power source and whether the X-M5 compatibility is confirmed |
| `gearRules` | How to combine gear: filter fit by thread, the ND calculation, flash range and HSS loss |
| `filmSimulations` | The 20 X-M5 simulations, with the character and attributes of each |
| `parameters` | Each setting with range, step, minimum level, how it reaches the camera (`custom-slot`, `remote`, `read-only`) and the known PTP code (`verified: false` until phase 1) |
| `constraints` | Camera rules (DR × ISO, D Range Priority × Tone Curve, Monochromatic only in B&W), with severity and source |
| `macros` | The 4 Medium controls (Warmth, Vividness, Contrast, Texture) and the parameters each one moves |
| `recipes` | 12 original recipes (CC BY 4.0), with attributes from 0 to 5 and light, scene and weather tags |
| `situations` | 41 photo situations by genre (exposure, AF, drive, metering, common mistakes and sources) |
| `videoSituations` | 15 video situations (profile, resolution, frames per region, shutter, stabilization, AF, audio, ND, warnings) |
| `exposureRules` | The handheld minimum shutter speed rule, the floor set by subject motion and the EV100 of each type of light (`sceneEv`) |
| `videoRules` | 50 and 60 Hz regions, the 180° rule and where the LUTs come from |
| `scoring` | Inputs (weather, sun phase, scene, taste), rules with weight and reason, and the recommendation formula |
| `kits` | 4 ready-made sets for banks C1–C4, with photo and video banks |
| `measurementProtocols` | 9 home tests to measure a filter, a lens, a flash and your own hand, with what to record and the unit |
| `measurements` | Measurements made with those tests, with who measured, when, camera, firmware, parts and conditions (empty until the first one) |

Catalog rules:
- **Third-party recipes do not go in here.** They come in as a link or as a recipe the person saves for their own use (research, section 4).
- **A range or code without a source stays `rangeVerified: false` or `verified: false`** until it is checked on the camera.
- **Every change passes the validator** before the commit.

## Version 2 (2026-12-06)

- **Generated recipes.** `scripts/build_recipes.py` combines the looks in `source/looks.json` with the conditions in `source/conditions.json` and writes `generated/recipes.json` (232 recipes, origin `generated`, CC BY 4.0). The full method is in `docs/recipe-method.md`.
- **Origins.** `origin.kind` accepts `original`, `generated`, `ai`, `imported`, `user` and `community-link`. Only `original` and `generated` go into the embedded catalog.
- **Facets.** Each generated recipe has `look`, `condition` and `facets`; the facets and their values come from `source/taxonomy.json`. The v1 `tags` stay only on the original recipes, until scoring moves to facets (phase 4).
- **Validation.** `python3 -I scripts/validate_catalog.py` checks the catalog and the generated recipes together: schema, ranges, steps, `constraints`, and that the looks, conditions and facets exist. Run it after each `build_recipes.py`.

## Version 3 (2026-12-07)

It came from the six research pieces of 2026-12-07 (`docs/research/README.md`).

- **Video banks.** The manual confirms that each bank C1–C4 can be photo or video ("Custom Mode Setting"). `customSlots.modeTransferVerified` stays `false` until phase 1 proves that the bank's mode goes over USB; until then the app asks the person to mark the bank as video by hand, and the validator reminds about this in the kits.
- **Lenses.** Each profile has focal range, aperture by focal length, OIS in stops, weight, minimum focus distance, sharpest aperture, whether the camera corrects the JPEG and the genres where it shines. Data without a confirmed source is marked in the `notes`.
- **Photo situations.** They gained `genre`, `autofocus` (mode, area, detection), `drive`, `motion`, `handheld`, `shutterType`, `metering`, `flash`, `aspectRatio`, up to 3 `mistakes`, `sources` and `needsFieldTest` (true when no source was checked).
- **Speed rule.** `exposureRules`: handheld, the slowest time is 1/(focal × 1.5), because the X-M5 has no in-body stabilization; a lens with OIS gains half of the advertised stops. Subject motion sets another floor (walking 1/125, fast 1/500, very fast 1/2000). The validator checks each situation against both, with the XC15-45 at the situation's longest focal length.
- **Video.** `scripts/build_recipes.py` now also writes `generated/video-recipes.json` (74 recipes): each look becomes a day version and/or a low-light version in film simulation, and there is one F-Log2 recipe per official Fujifilm LUT (the app only points to the LUT and does not distribute it). Grain, Color Chrome, Clarity and tone curve stay photo-only, following the `appliesTo` of the parameters; **this must be checked in phase 1**.
- **Validation.** Besides what v2 checks: video recipes against `$defs/videoRecipe`, ranges and `constraints`; minimum ISO of each profile (F-Log2 1250); resolution, frames per region, rate and aspect ratio that exist on the camera (9:16 only in vertical FHD, 17:9 only in DCI 4K, slow motion without sound); AF, drive and light of the situations; and the kits (the bank exists, the mode exists, the photo or video recipe exists).

## Version 4 (2026-12-08)

It came from the four research pieces of 2026-12-08 (filters, flashes, lens sheets and measurement). How to use the new blocks: [Gear: combine and measure](../docs/gear-method.md).

- **Lenses.** Three new fields, `filterThreadMm`, `magnification` and `blades`, filled only with a source. 19 lenses came in, among them the XF50mmF2 R WR, the 35 mm lenses, the f/1.4 lenses from Fujifilm and Sigma, the XF18-55, the XF70-300 and the XF10-24. The thread of the XC15-45 (52 mm), XF16-50 (58), Sigma 18-50 (55) and XF16-80 (72) came from the 2026-12-05 research. The other older lenses stay without a thread until someone checks, and the validator lists which ones.
- **Filters and flashes.** `filters` and `flashes` blocks. A variable ND always has `needsFieldTest: true`, because the "X" and the color vary by unit. Flash compatibility with the X-M5 is `confirmed` only when the manufacturer's page cites the camera: today, only the EF-X500.
- **Combination rules** (`gearRules`). The filter fits when the thread is the same as the lens or larger, with a step-up ring; smaller, never. The ND needed is `log2(t_alvo / t_medido)`, with the measured time calculated from the light's EV100, the aperture and the ISO. The 1/3 stop tolerance is our own proposal, marked as such. Flash range is `GN × √(ISO/100) / f`; half power divides by √2. HSS loses about 2 stops (`hssLossVerified: false`).
- **EV by light** (`exposureRules.sceneEv`). Each value of the `light` facet has an EV100 range. Those that are not in the reference table (rain, blue hour, window light) stay `estimate: true`.
- **Measurements.** `measurementProtocols` describes the 9 tests, and `sourced: false` marks the ones that are our own method. `measurements` stores the results, linked to the protocol and to the parts.
- **Gaps closed (2026-12-08, [research](../docs/research/2026-12-08-gear-gaps.md)).** All autofocus lenses now have a filter thread; XC35, XF27, XF23 (both), XC50-230, Sigma 10-18, the Viltrox Air lenses and the TTArtisan 27 gained thread, magnification and blades. The generic polarizer (`generic-cpl`, 1 to 2 stops) and the black mist 1/8 (`generic-black-mist-1-8`, 0 to 1/3) came in. Clarity (0xD032) and Color Chrome FX Blue (0xD030) gained the PTP code from libgphoto2, with `verified: false` like the others ([protocol](../docs/research/2026-12-08-protocol-and-ranges.md)).
- **Validation.** Density and factor match the stops. A variable ND has an increasing range and a field test. Thread only with a thread or magnetic mount. Maximum HSS only on a flash with HSS. A fixed head has no zoom. The guide number was measured inside the zoom. Minimum power is a power of 2. The sync of the rules is the camera's. Every light in the taxonomy has an EV. Each measurement points to an existing protocol, part and camera. The validator also calculates the ND that each video situation asks for in sun with the kit lens and warns (`warning`) when it goes over the maximum of a 1–5 stop variable ND.
