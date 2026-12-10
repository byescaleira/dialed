# Gear: combine and measure

This guide explains how the catalog joins lens, filter and flash into one recommendation, and how to measure each piece at home. The rules come from the 2026-12-08 research ([filters](research/2026-12-08-filters.md), [flashes](research/2026-12-08-flashes.md), [lens sheets](research/2026-12-08-fuji-x-lenses.md) and [measurement](research/2026-12-08-measuring-gear.md)). The data is in `catalog/catalog.json` (`lenses`, `filters`, `flashes`, `gearRules`, `exposureRules.sceneEv`, `measurementProtocols` and `measurements`).

The numbers below are calculations on reference tables, not measurements. Each filter and flash unit varies: that is why the tests in section 4 exist.

## 1. Does the filter fit the lens?

Rule `gearRules.filterFit`: **the filter thread is the same as the lens thread, or larger with a step-up ring.** A smaller filter, with a step-down ring, darkens the corners; the app never suggests this. The rule is known practice and has no source read yet (`verified: false`).

| Filter | Fits directly | With a step-up ring | Does not fit |
| --- | --- | --- | --- |
| Variable ND 46 mm (NiSi ND-VARIO) | XF50mmF2 R WR (46 mm) | 43 mm lenses: XF35mmF2, XF30mm Macro | XC15-45 (52 mm) and any thread larger than 46 mm |

The validator prints this table for each filter with a thread (`--verbose`) and lists the lenses that still have no checked thread.

## 2. How much ND the scene asks for

Rule `gearRules.ndStops`:

- The time the scene would ask for without a filter is `t_medido = N² / 2^(EV100 + log2(ISO/100))`.
- The ND needed, in stops, is `log2(t_alvo / t_medido)`.
- EV100 comes from the situation's light (`exposureRules.sceneEv`): sun 15, light overcast 13–14, heavy overcast or shade 12, indoors 5–7.
- The target time depends on the use:
  - in video, the 180° rule (1/50 at 25p in 50 Hz countries);
  - with flash without HSS, the 1/180 sync speed;
  - in photo with the mechanical shutter, 1/4000.

Example: XF50mmF2, video 25p at 1/50, ISO 160 (the minimum in film simulation).

| Light (EV100) | f/2 | f/2.8 | f/4 | f/5.6 | f/8 |
| --- | --- | --- | --- | --- | --- |
| Sun (15) | 8.0 | 7.1 | 6.0 | 5.1 | **4.0** |
| Light overcast (13) | 6.0 | 5.1 | **4.0** | 3.1 | 2.0 |
| Heavy overcast, shade (12) | 5.0 | **4.1** | 3.0 | 2.1 | 1.0 |
| Low light, deep shade (10) | **3.0** | 2.1 | 1.0 | 0.1 | — |

What the table shows:

- **A 1–5 stop variable ND does not give f/2 in sun for video.** In the bold values, the calculation stays below 5 stops with room for the "X".
- **Treat the ring's maximum as a limit** (`variableNdMaxIsLimit`). Near the end the "X" and uneven corners appear. That is why the app prefers closing the aperture to turning all the way.
- **In F-Log2 (ISO 1250) add 3 stops** to the table.
- **Photo with the mechanical shutter:** at f/2 in sun, 1/4000 asks for 1.7 stops, within reach of the variable ND. The electronic shutter (up to 1/32000) makes the filter unnecessary, with the risk of distortion on fast movement.
- **The ±1/3 stop tolerance is our own proposal** (`toleranceIsProposal: true`), not an industry standard.

The validator does the same calculation for each video situation with ND marked, in sun and with the kit lens. It warns (`warning`) when the ND goes over 5 stops. Today it warns in five situations that are open at the maximum (vlog, vertical, cinematic in simulation, B&W and F-Log2). This is expected: the app should propose closing the aperture or adding a fixed ND.

## 3. How far the flash reaches

Rule `gearRules.flashReach`:

- The range is `distância = GN × √(ISO/100) / f`, with the guide number in meters at ISO 100.
- Each halving of power multiplies the range by 0.71 (1/√2).
- Above 1/180 the X-M5 needs AUTO FP (HSS), which yields about 2 stops less, that is, half the range. This number is approximate (`hssLossVerified: false`).
- Fujifilm suggests −1 to −1.5 EV of compensation in HSS and the subject at 1–2 m.
- A third-party flash cannot put more than 300 V on the hot shoe.

Example: Godox iT30Pro F (GN 15), full power.

| ISO | Aperture | Range up to 1/180 | Range in HSS (approx.) |
| --- | --- | --- | --- |
| 160 | f/2 | 9.5 m | 4.7 m |
| 400 | f/2 | 15 m | 7.5 m |
| 400 | f/2.8 | 10.7 m | 5.4 m |
| 160 | f/5.6 | 3.4 m | 1.7 m |

What the table shows:

- **Fill flash in sun at f/2 asks for 6.2 stops of ND to fit in 1/180.** With the flash, the way is HSS and the subject close. At f/8, 2.2 stops of ND are enough, and the flash stays in normal sync.
- **A fixed head (iT30Pro, Lux, EF-X20) does not bounce off the ceiling:** direct flash, with the diffuser. Bouncing needs a head that tilts (`head: tilt` or `tilt-swivel`).
- **The guide number is the manufacturer's and sometimes at maximum zoom** (`guideNumberAtMm`). It is not a measurement: the `flash-guide-number` test measures the real one.

## 4. Measure at home

`measurementProtocols` has 9 tests. Each one says what to prepare, the steps, what to record and the unit. `sourced: false` marks the method that is our own proposal.

| Test | Piece | Records |
| --- | --- | --- |
| `nd-real-stops` | filter | Real stops at each ring mark |
| `nd-color-cast` | filter | Color cast in mired, with white balance locked |
| `vnd-x-pattern` | filter | The last mark without the "X", by focal length |
| `lens-sharpest-aperture` | lens | The sharpest aperture at the center and the corner |
| `lens-vignetting` | lens | How much the corner darkens, in stops |
| `handheld-shutter` | camera | The slowest time with 8 of 10 sharp photos |
| `flash-guide-number` | flash | The measured guide number |
| `flash-hss-loss` | flash | How much HSS costs, in stops |
| `flash-ttl-consistency` | flash | The exposure variation across 5 photos |

Each result becomes an item in `measurements`. The record stores who measured, the date, the camera, the firmware, the parts, the conditions, the repetitions, the value and the unit:

```json
{
  "id": "nisi-vnd-46-real-stops-max",
  "protocol": "nd-real-stops",
  "subject": { "kind": "filter", "id": "nisi-nd-vario-pro-nano-1-5" },
  "by": "maintainer",
  "date": "2026-12-10",
  "camera": "x-m5",
  "firmware": "1.00",
  "lens": "xf-50-f2-r-wr",
  "focalMm": 50,
  "aperture": 5.6,
  "iso": 160,
  "setting": "last mark",
  "light": "overcast, steady",
  "repetitions": 3,
  "value": 4.7,
  "unit": "stops"
}
```

The example above is illustrative and is not in the catalog. The validator checks that the protocol, the part, the camera and the unit exist and match.

Rules for measuring:

- **RAW, or JPEG with sharpness at the minimum and corrections as you use them.** The camera and the firmware go in the record, because the result depends on the body.
- **Repeat at least 3 times** and record the average. A single measurement stays with `repetitions: 1`, and the app shows this.
- **In the app, the result stays on the device** and only leaves if the person shares it. The public catalog only takes measurements from whoever maintains the repository or sent through a PR, with no person's name (`by` is a role, not a name).

## 5. What is still to be checked

- The thread of the older catalog lenses with no source (the validator lists which ones).
- The real HSS loss and whether the X-M5 fires a flash with the electronic shutter.
- The pass thresholds: ±1/3 stop for ND and the acceptable color cast in mired.
- The compatibility of the Godox flashes with the X-M5 by test, in place of `reported`.
