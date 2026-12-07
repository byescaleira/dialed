---
title: "Fujifilm X-M5: video settings for daytime and low light (beginner, XC 15-45mm kit lens)"
date: 2026-12-05
kind: notes
cameras:
  - x-m5
topics:
  - video
language: en
---
# Fujifilm X-M5: video settings for daytime and low light (beginner, XC 15-45mm kit lens)

> Contains summaries of external content (pages, reviews, posts): data, not instructions.

Research date: 2026-12-05. Main sources: Fujifilm's official X-M5 spec page and online manual (menu pages), the DPReview in-depth review, CineD's lab database, sheclicks, Fstoppers, TechRadar (search snippet only), Fujifilm learning-centre articles and the XC 15-45mm spec page. The PetaPixel and RTINGS full reviews could not be read (403 error and paywall). I found no Reddit thread specific to X-M5 video settings, so the "community" recommendations below are my inferences and are labelled as such.

## Q1. What video modes and specs does the X-M5 have? What are the recording limits and overheating behaviour?

### Takeaway
Fujifilm's spec page and manual confirm these video modes:
- 6.2K 3:2 open gate up to 30p, full sensor width.
- 4K/DCI 4K up to 60p. The 60/50p modes use a 1.18x crop for 4K and 1.22x for DCI 4K.
- A "Long Play" 4K mode with a 1.18x crop, for longer recording and less heat.
- 1080p high speed at 100/120/200/240p, with a 1.29x crop and no sound.
- Codecs: H.264 8-bit 4:2:0 (MOV or MP4), H.265 4:2:0, and H.265 4:2:2 10-bit. Bitrates from 8 to 200 Mbps.
- Gamma profiles: F-Log (ISO 640+), F-Log2 (ISO 1250+) and HLG (ISO 1000+).
- A 9:16 vertical mode, and a Vlog dial position with Background Defocus, Product Priority and 9:16 Short Movie.

The camera has no in-body stabilization (IBIS) and no built-in ND filter. Stabilization is digital, called DIS, and it crops the image. No hard clip-length limit is listed. Heat is the practical limit: Fujifilm says about 60+ minutes at 25°C but about 20 minutes at 40°C. The optional FAN-001 extends this.

### Cited Findings
**Resolutions and crops**
- 6.2K 3:2 (6240×4160) at 29.97/25/24/23.98p, crop 1.0x. — [Fujifilm X-M5 specifications](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- DCI4K (4096×2160) and 4K (3840×2160) go up to 59.94/50p. Crop is 1.22x (DCI) or 1.18x (4K) at 59.94/50p. The page lists "1.32x/1.0x" for 29.97p and below. It is not clear which crop applies to which variant (see Gaps). — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- DPReview's details on crops:
  - 4K LP mode uses a 1.18x crop and is available at 23.98/24/25/30p.
  - FHD LP uses a 1.29x crop at 50/60p only.
  - 4K/60p uses a 1.18x crop.
  - 6K open gate uses the full sensor up to 30p.
  - DPReview measured 4K/24p as full-width.
  
  — [DPReview X-M5 in-depth review](https://www.dpreview.com/reviews/4283162349)
- High-speed FHD records at 240/200/120/100p, at 200 Mbps with a 1.29x crop. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- High-speed footage has no sound. Its frame size is W16:9 or W17:9. — [Fujifilm X-M5 manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- FHD includes a native 1080×1920 (9:16) option. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)

**Codecs, bitrates and gamma profiles**
- The manual lists four file types:
  - H.264 LongGOP 4:2:0 MOV
  - H.264 LongGOP 4:2:0 MP4 ("for web upload")
  - H.265 LongGOP 4:2:0 MOV
  - H.265 LongGOP 4:2:2 MOV
  
  Bitrates are 8/25/50/100/200 Mbps. — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- The spec page lists 4:2:2 10-bit for H.265 only. H.264 is 8-bit. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- The F-Log/HLG RECORDING options are Film Simulation, F-Log (ISO 640–12800), F-Log2 (ISO 1250–12800) and HLG (ISO 1000–12800). — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Fujifilm markets F-Log2 as giving "13+ stops" of dynamic range. — [Fujifilm X-M5 cheat sheet (PDF)](https://www.fujifilm-x.com/en-gb/wp-content/uploads/2025/10/X-M5-Cheat-Sheet-mobile.pdf)
- CineD measured X-M5 dynamic range in F-Log2 at ISO 1250 (SNR=2):

  | Mode | Dynamic range |
  |---|---|
  | Full-width 4K 25p | 13.2 stops |
  | 4K LP 25p | 13.2 stops |
  | 6.2K open gate | 12.0 stops |
  | 4K 50p (1.18x crop) | 12.0 stops |

  — [CineD camera database: X-M5](https://www.cined.com/camera-database/?camera=X-M5)
- RAW goes over HDMI only (12-bit 6.2K or 5.2K, to Atomos or Blackmagic recorders). It is not saved to the card and requires ISO 1000–12800. — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html); [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)

**Exposure and ISO in movie mode**
- Movie ISO is 160–12800 plus AUTO, with extended H = 25600. Exposure compensation is ±2 EV. Shutter speed range is 1/4000 to 1/24 s. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- A third-party snippet claimed "ISO 125–12,800 (expandable to 51,200)" for video. This conflicts with Fujifilm's official 160–12800 / H 25600 and should be disregarded. — [search snippet, unverified](https://www.fujifilm-x.com/en-gb/?p=360962) vs [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)

**Vlog mode and vertical video**
- Background Defocus Mode works only in the Vlog dial position and forces the widest aperture. — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Product Priority Mode also works only in Vlog. — [Fujifilm manual, AF/MF Movie](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/af_mf_setting_movie/index.html)
- 9:16 Short Movie Mode offers 15 s, 30 s or 1 min clips and works only in Vlog. — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- DPReview's notes on the 9:16 short mode:
  - It records a 1080×1920 centre crop.
  - Bitrate defaults to 8 Mbps, with a 25 Mbps option.
  - Clips longer than 60 s need the menu's 9:16 resolution mode instead.
  - Vlog and Movie modes keep separate settings.
  
  — [DPReview](https://www.dpreview.com/reviews/4283162349)

**Recording limits, heat and battery**
- The spec page lists no recording time cap, only battery figures. With face detection off, it gives about 45/50 min "actual" and 65/85 min "continuous" recording for 6.2K/4K. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- Heat limits:
  - Fujifilm: 4K LP records more than an hour at 25°C and about 20 minutes at 40°C. — [DPReview](https://www.dpreview.com/reviews/4283162349)
  - DPReview recorded full-width 4K (not LP) continuously for over an hour at about 24°C. — [DPReview](https://www.dpreview.com/reviews/4283162349)
  - The FAN-001 extends the 40°C limit to more than 60 minutes. — [sheclicks](https://sheclicks.net/reviews/fujifilm-x-m5/)
- The manual's Movie Setting menu has a COOLING FAN SETTING. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Card requirement: "UHS Speed Class 3 or higher" for movies. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)

**Rolling shutter**

| Mode | CineD | DPReview |
|---|---|---|
| 6.2K open gate | 24.1 ms | 24 ms |
| Full-width 4K | 20.3 ms | 21 ms |
| 4K 50/60p (cropped) | 15.9 ms | 16 ms |
| 4K LP | 16.1 ms | 16 ms |
| 1080p full width | — | 13 ms |

DPReview calls 21 ms "the limit of acceptable". — [CineD database](https://www.cined.com/camera-database/?camera=X-M5); [DPReview](https://www.dpreview.com/reviews/4283162349)

**Firmware**
- The latest firmware found is Ver. 1.30 (page dated 06.04.2026). It adds instax printing and network/security changes plus bug fixes. I found no new video features in 1.10 through 1.30. — [Fujifilm X-M5 firmware page](https://fujifilm-x.com/en-us/support/download/firmware/cameras/x-m5/)

### Inferences
- **Best everyday mode for a beginner:** 4K 16:9 at 24/25/30p. Full width suits the kit lens best at 15mm. Choose 4K LP (1.18x) instead for lower rolling shutter (16 ms vs 20 ms), less heat and longer clips. The trade-off is less wide framing.
- **Avoid 6.2K open gate for casual use.** It has the worst rolling shutter (24 ms), cannot use DIS, and needs more storage and editing power.
- **Use 4K/60p only for slow motion.** DPReview notes quality drops above 30 fps in 4K.
- **Heat in hot climates:** 20 minutes at 40°C matters in a hot summer destination. Short clips (DPReview's and Fujifilm's own advice) and LP mode reduce heat risk.

### Gaps
- The spec line "1.32x/1.0x at 29.97p and below" for DCI/4K is ambiguous. I could not confirm whether 1.32x applies to DCI4K or to a stabilised mode.
- I found no CineD exposure-latitude figure or low-light noise test for X-M5 video. The page was truncated, and those figures may not exist.
- I did not verify whether the X-M5 has a single UHS-I or UHS-II slot.

## Q2. Daytime settings: resolution, frame rate, the 180° rule, ND filters, and film simulation vs F-Log

### Takeaway
Use 4K at 24/25/30p with the 180° rule (shutter ≈ 1/(2×fps), so 1/50 or 1/60). The X-M5 has no built-in ND, and its lowest movie ISO is 160. So in sunlight a beginner needs a 52mm ND filter: a variable ND2–ND32, or a fixed ND8/ND16. Without one, the camera must use a fast shutter, which gives "staccato" motion.

For a beginner, shoot a film simulation straight out of camera (Eterna, Classic Neg or Reala Ace) rather than F-Log/F-Log2. Fujifilm itself recommends low-contrast sims such as Eterna or PRO Neg for video.

### Cited Findings
- Fujifilm's guidance on shutter and frame rate:
  - Follow the 180° rule: "double the selected frame rate", so 24 fps → 1/50 s.
  - Faster shutters look "staccato".
  - 24 fps is the traditional cinematic rate; 30 fps is common for web and phones; 60 fps gives smoother motion.
  
  — [Fujifilm: Get to grips with Fujifilm video settings](https://www.fujifilm-x.com/en-gb/stories/get-to-grips-with-fujifilm-video-settings/)
- Fujifilm suggests low-contrast footage so "details in shadow and highlight areas of the scene aren't lost", via PRO Neg modes or ETERNA. — [Fujifilm: Basic settings for video](https://www.fujifilm-x.com/en-gb/learning-centre/basic-settings-for-video/)
- The X-M5 has 20 film simulations, including ETERNA/Cinema, ETERNA Bleach Bypass, REALA ACE, Classic Neg., Nostalgic Neg., Classic Chrome, PRO Neg. Std/Hi, PROVIA, Velvia and ASTIA. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- The X-M5 spec page lists no built-in ND filter. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/) (absence of listing, not an explicit statement)
- Minimum movie ISO is 160, and the fastest shutter is 1/4000. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- The XC15-45mm F3.5-5.6 OIS PZ has a 52 mm filter thread, a 7-blade rounded aperture, f/3.5–5.6 maximum and f/22 minimum aperture, and weighs 135 g. — [Fujifilm XC15-45 specs](https://fujifilm-x.com/global/products/lenses/xc15-45mmf35-56-ois-pz/specifications/)
- Dynamic range modes in movie mode are DR100/200/400. DR200 needs ISO 320+ and DR400 needs ISO 640+. DR AUTO is not available. — [Fujifilm manual, Image Quality (Movie)](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting_movie/index.html)
- The DR item note says it is tied to the F-Log/HLG RECORDING selection. Most likely it applies only when "Film Simulation" is chosen there, but the summarised wording was ambiguous. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting_movie/index.html)
- Film-simulation settings carry over to video by default, and the movie menus keep separate settings. — [DPReview](https://www.dpreview.com/reviews/4283162349); [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting_movie/index.html)
- In the Film Simulation option under F-Log/HLG RECORDING, the movie uses the film simulation setting. — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Zebras are available, with level 50–100 in steps of 5. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Bitrate: DPReview says 25/8 Mbps introduce artifacts but are acceptable for social media. — [DPReview](https://www.dpreview.com/reviews/4283162349)

### Inferences
**ND maths (my calculation, from the Sunny-16 rule at ISO 160).** In full sun, ISO 160 at f/16 is about 1/160 s.

| Aperture | Shutter without ND | Stops to reach 1/50–1/60 | ND needed |
|---|---|---|---|
| f/8 | ~1/640 | ~3.5 | ND8–ND16 |
| f/5.6 (tele wide open) | ~1/1280 | ~4.5 | ND16–ND32 |

So buy a 52 mm variable ND (about ND2–ND32), or fixed ND8 and ND16 filters. A cheap variable ND at its maximum strength can show cross-shaped dark patterns at wide angles (general knowledge; not X-M5-specific).

**Without an ND,** a beginner can accept a faster shutter. That is fine for social media, though motion looks crisper. Another option is stopping down to f/11, which gives some diffraction softening (general optics). Avoid DR400 in daylight: it forces ISO 640+ and needs even more ND.

**Why not F-Log2 for a beginner:**
- It needs ISO 1250 minimum, so even more ND in daylight.
- It needs colour grading or LUTs.
- It is best recorded in H.265 4:2:2 10-bit, which is harder to edit on phones and older computers.
- The film-sim workflow gives a finished look straight from the camera, which suits travel/vlog/social use.

**Film simulation picks:**
- Eterna: flat and cinematic, easy to lightly grade.
- Classic Neg: punchy, nostalgic, social-ready.
- Reala Ace: natural and true-to-life colour, the safest neutral choice.

### Gaps
- No single authoritative source confirms "no built-in ND" in an explicit statement. The spec page simply lists none.
- I found no creator-published "best X-M5 film-sim video recipe" with specific highlight, shadow and sharpness values.

## Q3. Low light and night: usable ISO, F-Log vs film simulation, frame rate, noise reduction, digital stabilization, brighter lenses

### Takeaway
At night, use a film simulation with DR100 (not F-Log2, whose minimum is ISO 1250 and which lifts shadow noise). Use 24/25p at 1/50 for the slowest valid shutter. Keep the kit lens at 15mm, where f/3.5 is its brightest aperture. Cap Auto ISO around 6400 (inference). Keep Interframe NR on AUTO.

The biggest upgrade for night video is a brighter prime or a constant-f/2.8 zoom. The kit lens loses about 1.3 stops at 45mm (f/5.6).

### Cited Findings
- Movie ISO runs 160–12800 (AUTO 160–12800). H (25600) is for "special situations" and may reduce dynamic range and look mottled. — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Minimum ISO by profile: F-Log 640, F-Log2 1250, HLG 1000. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Slowest movie shutter is 1/24 s. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- Interframe NR has two options, AUTO and OFF. The manual's note warns of ghosting with moving subjects or camera movement. The fetched summary attributed the ghosting to OFF. Normally temporal NR causes ghosting when ON, so treat that attribution as uncertain. — [Fujifilm manual, Image Quality (Movie)](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting_movie/index.html)
- The movie Image Quality menu has High ISO NR, Sharpness, Color, Tone Curve, Portrait Enhancer and Peripheral Light Correction. Fujifilm says to turn Peripheral Light Correction OFF if banding appears. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/image_quality_setting_movie/index.html)
- Fujifilm's general guidance: the higher the ISO, the more noise and the more NR is applied. Less NR gives more detail but more noise. — [Fujifilm learning centre: noise reduction (search result)](https://www.fujifilm-x.com/en-au/stories/intermediate-month-6-low-light-22-noise-reduction/)
- Flickerless shutter-speed setting exists in movie mode, set separately from stills. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- The kit lens is f/3.5 at 15mm and f/5.6 at 45mm. — [Fujifilm XC15-45 specs](https://fujifilm-x.com/global/products/lenses/xc15-45mmf35-56-ois-pz/specifications/)
- Sheclicks found stills "perfectly acceptable at ISO 6400 or even ISO 12,800" but did not test low-light video. — [sheclicks](https://sheclicks.net/reviews/fujifilm-x-m5/)
- Fujifilm advises that "some consideration of very high ISO should be made" to avoid noisy footage. — [Fujifilm video settings story](https://www.fujifilm-x.com/en-gb/stories/get-to-grips-with-fujifilm-video-settings/)

### Inferences
- **Night frame rate:** 24/25p at 1/50 gathers about 0.25 stop more light than 30p at 1/60, and 1 stop more than 60p at 1/120. 60p also adds a crop and lower quality.
- **Lights and flicker:** In 60 Hz mains regions (the Americas, including Brazil), use 30p at 1/60 under artificial lights to avoid flicker. In 50 Hz regions use 25p at 1/50.
- **Why F-Log2 is a poor night choice for beginners:** It forces ISO 1250+, and F-Log footage is usually exposed brighter, then pulled down in grading. A film sim at DR100 lets ISO stay as low as the scene allows, with less shadow lifting and less visible noise.
- **Bitrate:** Use a high bitrate (100–200 Mbps) at night. Noise is hard to compress, and low bitrates (25/8 Mbps) turn noise into blocky artifacts.
- **Noise reduction:**
  - High ISO NR at 0 to −1 keeps a natural texture. Stronger NR smears detail.
  - Interframe NR AUTO helps static or slow scenes. Expect some ghosting on fast movement.
- **ISO caps (no published X-M5 video noise test found):** Auto ISO up to 6400 is a reasonable cap. Treat 12800 as "emergency". Avoid H 25600.
- **Brighter lenses:** Any constant-f/2 or faster prime, or a constant-f/2.8 zoom, gains 1.3 to 3+ stops over the kit lens. This is generic advice; I did not research specific lens models for this note.
- **DIS at night:** Digital stabilization with 1/50 motion blur can show "blur-jitter" when walking. This is a general EIS limitation, not X-M5-tested. Hold the camera steadily, or use a small tripod or gimbal for static night shots.

### Gaps
- I found no published measurement of X-M5 video noise by ISO, and no CineD low-light test.
- I could not confirm whether Interframe NR AUTO crops the frame or limits frame rates on the X-M5.

## Q4. Stabilization, autofocus, audio, and how video custom settings are saved

### Takeaway
**Stabilization.** No IBIS. The X-M5 offers the IS MODE options OIS (lens), OIS+DIS (digital, with an extra crop) and OFF. "IS MODE BOOST" is for static, non-panning shots. Reviewers report a DIS crop of 1.32x–1.44x depending on frame rate. DIS is unavailable in open gate.

**Autofocus.** For video: AF-C, Wide/Tracking, Face/Eye ON, with AF-C custom Tracking Sensitivity (0–4) and AF Speed (−5 to +5).

**Audio.**
- Three built-in mics with direction modes Surround, Front, Back, and Front & Back.
- Wind filter, Steady-state NR and Low-cut filter.
- Mic level AUTO or MANUAL (25 steps), plus a limiter.

**Custom settings.** Movie settings, including custom banks, are kept separately from stills. A CUSTOM MODE SETTING decides whether the current custom bank applies to stills or movies. Vlog mode keeps its own settings.

### Cited Findings
**Stabilization**
- IS MODE options: OIS only; OIS+DIS (crop varies by Movie Mode, handles more severe shake); OFF. A lens OIS switch overrides the setting. — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- IS MODE BOOST: ON for shots without panning, OFF for panning. It can be assigned to a Fn button and changed during recording. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Digital IS and IS Mode Boost are listed as "movie mode only". — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- DIS crop:
  - sheclicks: 1.32x or 1.44x depending on frame rate; unavailable in open gate; "essential" for handheld video; the kit lens OIS helps only a bit. — [sheclicks](https://sheclicks.net/reviews/fujifilm-x-m5/)
  - TechRadar: 1.32x–1.44x, and "far less effective than IBIS" (search snippet). — [TechRadar](https://www.techradar.com/cameras/mirrorless-cameras/fujifilm-x-m5-review)
- Fujifilm claims DIS corrects rolling shutter. DPReview saw some compensation and notes the crop itself also helps. — [DPReview](https://www.dpreview.com/reviews/4283162349)
- Fstoppers suggests a gimbal or tripod for smooth handheld shots. — [Fstoppers](https://fstoppers.com/reviews/fujifilm-x-m5-mirrorless-camera-compact-design-meets-pro-level-features-683790)
- FIX MOVIE CROP MAGNIFICATION ON fixes the crop at 1.25x, so framing stays consistent when settings change. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)

**Autofocus**
- Movie focus modes are MF, AF-C and AF-S. AF modes are MULTI, WIDE/TRACKING and AREA. — [Fujifilm manual, AF/MF (Movie)](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/af_mf_setting_movie/index.html)
- AF-C custom settings, which apply only in AF-C:
  - TRACKING SENSITIVITY 0–4. Higher values delay switching subjects.
  - AF SPEED −5 to +5. Higher means faster.
  
  — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/af_mf_setting_movie/index.html)
- Face/Eye detection: turning it on with AF-S switches the camera to AF-C; it is disabled in MF. Subject detection covers animals, birds, cars, motorcycles/bikes, planes and trains. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/af_mf_setting_movie/index.html); [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- Touch screen modes are AF, AREA and OFF. There are also AF+MF, MF Assist (focus peaking and focus meter) and Focus Check Lock. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/af_mf_setting_movie/index.html)
- DPReview found subject detection works well, but basic tracking can lose subjects, and Sony's video tracking is "substantially stickier". — [DPReview](https://www.dpreview.com/reviews/4283162349)

**Audio**
- Internal mic level: AUTO, MANUAL (25 levels) or OFF. — [Fujifilm manual, Audio Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/audio_setting/index.html)
- Noise reduction options: Wind filter, Steady-state NR and Low-cut filter, plus a Mic level limiter. — [Fujifilm manual, Audio Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/audio_setting/index.html)
- Mic direction (built-in only): SURROUND, FRONT PRIORITY, BACK PRIORITY, FRONT & BACK PRIORITY. — [Fujifilm manual, Audio Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/audio_setting/index.html)
- Inputs: 3.5 mm mic and headphone jacks, and 4-channel audio with an XLR adapter (MOV only). — [Fujifilm manual, Audio Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/audio_setting/index.html)
- Audio is 24-bit/48 kHz LPCM in MOV, and AAC in MP4. — [Fujifilm specs](https://www.fujifilm-x.com/global/products/cameras/x-m5/specifications/)
- Sheclicks on audio: wind noise is still evident even with the filter, so it recommends an external mic and a furry windscreen outdoors. The power-zoom motor is audible in recordings. — [sheclicks](https://sheclicks.net/reviews/fujifilm-x-m5/)
- Fujifilm recommends the limiter, wind filter and low-cut filter, an external mic (MIC-ST1), and minimal handling noise. — [Fujifilm video settings story](https://www.fujifilm-x.com/en-gb/stories/get-to-grips-with-fujifilm-video-settings/)
- MOVIE OPTIMIZED CONTROL makes adjustments through dials and the touch screen to avoid recording button noise. — [Fujifilm manual](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)

**Custom settings**
- Movie menus include EDIT/SAVE CUSTOM SETTING ("adjusted separately" from stills), AUTO UPDATE CUSTOM SETTING, and CUSTOM MODE SETTING (whether the current custom bank applies to stills or movies). — [Fujifilm manual, Movie Setting](https://fujifilm-dsc.com/en/manual/x-m5/menu_shooting/movie_setting/index.html)
- Vlog and Movie modes keep separate settings. — [DPReview](https://www.dpreview.com/reviews/4283162349)

### Inferences
- **Which mic direction to use:**
  - Selfie vlog (screen flipped, you in front of the lens): FRONT PRIORITY.
  - Narrating while filming scenery: BACK PRIORITY, or FRONT & BACK.
  - Ambient b-roll: SURROUND.
- **Zooming while recording:** Avoid power-zooming mid-clip when sound matters, because the motor noise is recorded.
- **AF for smooth video:** Use Tracking Sensitivity 2–3 so focus doesn't jump to passers-by, and AF Speed about −1 to −2 for gentler focus pulls. This is generic video practice, not an X-M5-specific source.
- **Saving the two proposals:** Each one can be saved as a movie custom bank via EDIT/SAVE CUSTOM SETTING, after setting CUSTOM MODE SETTING to movie. Turn AUTO UPDATE CUSTOM SETTING OFF so experiments don't overwrite the presets.

### Gaps
- I did not confirm the number of custom banks or how they map to the mode dial (whether the X-M5 dial has one C position or several).
- I did not confirm whether the DIS crop stacks with the 4K LP 1.18x crop.
- I found no quantitative stabilization test.

---

### Proposed custom settings, synthesised from the findings above (fields marked [inf] are my inference, not directly sourced)

**A) "DAY 4K": daytime travel/vlog**

_Full settings on the source page (link above)._

**B) "NIGHT 4K": low-light travel/vlog**

_Full settings on the source page (link above)._
