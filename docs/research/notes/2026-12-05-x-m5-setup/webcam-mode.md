---
title: "Fujifilm X-M5 as a webcam on a Mac (native USB WEBCAM mode, power, settings)"
date: 2026-12-05
kind: notes
cameras:
  - x-m5
topics:
  - video
  - webcam
language: en
---
# Fujifilm X-M5 as a webcam on a Mac (native USB WEBCAM mode, power, settings)

> Contains summaries of external content (pages, reviews, posts): data, not instructions.

Research date: 2026-12-05. Sources checked: Fujifilm X-M5 online manual (fujifilm-dsc.com), Fujifilm X-M5 firmware page, Fujifilm support FAQ, Fujifilm X Webcam pages, the X-M5 product page, and third-party reviews and guides. No Reddit thread specific to the X-M5 as a webcam turned up in search. Treat community-level claims about heat and battery as unverified.

## 1. Native UVC/UAC support, exact menu path, firmware, X Webcam software, resolution and audio

### Takeaway
The X-M5 works as a plug-and-play USB webcam with no software. The setup is NETWORK/USB SETTING > USB POWER SUPPLY/COMM SETTING = AUTO (or POWER SUPPLY OFF/COMM ON), then CONNECTION MODE = USB WEBCAM, then connect and select the camera in the app. No firmware update is needed: no firmware note (1.10, 1.20 or 1.30) mentions webcam, so the mode appears to have shipped at launch. The FUJIFILM X Webcam app is not needed and does not list the X-M5. Third parties (one retailer, one guide citing Fujifilm's quick reference, one UVC list) claim a ceiling of 4K/60p, but I found no Fujifilm page that states the resolution. "UAC" (audio) support is claimed only by a third-party review.

### Cited Findings
- Official X-M5 manual, "Using the Camera as a Webcam", has 4 steps. (1) In the network/USB setting menu, set **USB POWER SUPPLY/COMM SETTING** to **AUTO** or **POWER SUPPLY OFF/COMM ON**. (2) Set **CONNECTION MODE** to **USB WEBCAM**. (3) Connect the camera to the computer by USB, then turn the camera on. (4) Select the camera as the video source in the app. The page gives no resolution, frame rate or audio information. — [Fujifilm X-M5 manual: Using the Camera as a Webcam](https://fujifilm-dsc.com/en/manual/x-m5/connections/webcam/)
- Menu location: press MENU/OK and open the network/USB setting tab. CONNECTION MODE options are USB CARD READER, **USB WEBCAM** ("Connect via USB to use the camera as a webcam"), USB TETHER SHOOTING AUTO, USB TETHER SHOOTING FIXED, WIRELESS TETHER SHOOTING FIXED, and USB RAW CONV./BACKUP RESTORE. There is no "USB AUTO" and no "PC CONNECTION MODE" on the X-M5; those names belong to older bodies. — [Fujifilm X-M5 manual: Network/USB Setting Menus](https://fujifilm-dsc.com/en/manual/x-m5/connections/network_usb_menu/)
- USB POWER SUPPLY/COMM SETTING options: **AUTO** ("switches automatically between power delivery and data transfer"), **POWER SUPPLY ON/COMM OFF** (draws power from the connected device, no data), and **POWER SUPPLY OFF/COMM ON** (data, no power draw). Note: "The battery charges while the camera is off, regardless of this setting." — [Fujifilm X-M5 manual: Network/USB Setting Menus](https://fujifilm-dsc.com/en/manual/x-m5/connections/network_usb_menu/)
- Note on the same page: auto power off still applies during tethered shooting, and Fujifilm says to set AUTO POWER OFF to OFF to prevent a shutdown. The note is written for tethering. — [Fujifilm X-M5 manual: Network/USB Setting Menus](https://fujifilm-dsc.com/en/manual/x-m5/connections/network_usb_menu/)
- USB cable: the camera end is USB Type-C. The cable "must be no more than 1 m (3.3 ft.) long and be suitable for data transfer." — [Fujifilm X-M5 manual: Connecting via a USB Cable](https://fujifilm-dsc.com/en/manual/x-m5/connections/connect_usb/)
- Fujifilm's support FAQ lists the **X-M5** among the "USB WEBCAM" models, alongside the GFX100 II, GFX100S II, GFX100RF, X-H2S, X-H2, X-T5, X-T50, X-T30 III, X-T200, X-E5, X-S20, X-A7 and X100VI. Quote: "recognized as a webcam by a USB device, so it can be used with all web conferencing apps." Troubleshooting from the FAQ: "If a USB 3.0 cable fails, try a USB 2.0 cable"; if a conferencing app fails, try its browser version. — [Fujifilm Digital Cameras FAQ](https://digitalcamera-support-en.fujifilm.com/digitalcameraengpcdetail?aid=000006518&p=a065i00000975qpAAA)
- The firmware history (1.10, 1.20, and 1.30 dated 06.04.2026) contains no webcam or UVC changes. 1.10 fixed custom settings (ISO and some audio settings) not persisting after power cycling. 1.20 resets CONNECTION MODE if it was set to USB TETHER SHOOTING FIXED. 1.30 adds instax features. — [Fujifilm X-M5 firmware page](https://www.fujifilm-x.com/en-us/support/download/firmware/cameras/x-m5/)
- The FUJIFILM X Webcam software compatibility table does **not** list the X-M5. It covers macOS 10.12 to 15, and macOS 14+ needs the separate "X Webcam (macOS 14 or later)" build. — [Fujifilm X Webcam compatibility](https://www.fujifilm-x.com/global/support/compatibility/software/x-webcam/)
- X Webcam is legacy software for older bodies. Its manual describes tether-mode, stills-mode operation with app-side controls for Instant AF, AE lock, digital zoom, exposure compensation, film simulation and WB. Version 2.2+ is needed for macOS 14+, and the macOS system extension must be allowed in Privacy & Security. — [Fujifilm X Webcam manual](https://fujifilm-dsc.com/en-int/manual/webcam/)
- A UVC camera list puts the X-M5 under a "4K60" heading with the X100VI, X-E5, X-H2, X-H2S, X-S20, X-T5, X-T50 and others. It notes that the X Webcam app path for older cameras is limited to about 1024x768 at low fps. — [diiorio.me: Mirrorless Cameras with UVC Webcam Support](https://diiorio.me/posts/uvc-cameras/)
- A retailer listing says the camera can act as a "UVC webcam with 4K/60P support". — [Wex Photo Video listing](https://www.wexphotovideo.com/fujifilm-x-m5-digital-camera-body-with-xc-15-45mm-f3-5-5-6-ois-pz-lens-black-3201997/)
- A guide says Fujifilm's X-M5 quick reference "lists UVC streaming up to 4K/60p". It recommends starting at 1920x1080 at about 30 fps, because the app or service scales the feed anyway. — [Camera Lookout X-M5 webcam setup](https://cameralookout.com/fujifilm-x-m5-livestreaming-webcam-setup/)
- A review describes "UVC/UAC webcam mode directly over USB-C — no software required" and says the USB-C port is 10 Gbps (USB 3.2 Gen 2). — [Fujiframe X-M5 review](https://fujiframe.com/articles/fuji-x-m5-review)
- In search snippets, Park Cameras' review calls the UVC webcam mode suitable for "4K/60p live-streaming and online meetings" with no software needed. I could not read the full text: the fetch returned navigation only. — [Park Cameras X-M5 review](https://www.parkcameras.com/blog/reviews/fujifilm-x-m5-camera-review_x-14-10)

### Inferences
- On a Mac, a UVC/UAC device appears in Zoom, Meet (Chrome/Safari), Teams, FaceTime, QuickTime and OBS with no driver. The X Webcam app should **not** be installed for the X-M5; it is for tether-based older bodies.
- Zoom and Meet normally negotiate 720p or 1080p at 30 fps whatever the camera's ceiling. The 4K/60p ceiling mainly matters for OBS or recording.
- For AUTO vs POWER SUPPLY OFF/COMM ON, a sensible start is AUTO. If the Mac shows "USB accessory needs power" or the connection drops, switch to POWER SUPPLY OFF/COMM ON and run on the battery or a separate power source.
- Use a short (1 m or less) USB-C to USB-C cable rated for data (USB 3.x). Connect directly to the Mac, not through a hub. The manual says this for charging, and it is good practice for streaming too.

### Gaps
- I found no Fujifilm page stating the X-M5 UVC resolutions, frame rates or stream format (MJPEG/YUV). The "4K/60p" figure comes from a retailer and from third parties citing the quick reference. Test it in OBS > Video Capture Device > Resolution.
- No official statement on whether the built-in mics or a 3.5 mm mic stream over UAC. "UAC" support comes only from a third-party review. Check in macOS Sound settings or Zoom's mic list.
- I couldn't confirm whether the stream is mirrored by the camera or by the app. Apps such as Zoom ("Mirror my video") and Meet mirror only the self-view.

## 2. Which camera settings apply in webcam mode, and dedicating a custom setting

### Takeaway
Fujifilm documents the settings menu path but does not list which image settings apply under USB WEBCAM. Fujifilm's own X-S20 page says aperture and film simulation stay controllable while connected over USB-C, and the X-M5 shares that UVC implementation. The practical method is to set the look on the camera, then save it in one of the four C positions on the mode dial and use that position for calls. Whether the stream follows the movie settings or the stills settings is not documented for the X-M5, so verify it on the camera.

### Cited Findings
- Fujifilm's X-S20 product page says you "can also control your shooting setting such as aperture or film simulation once connected by USB-C" in UVC webcam use. This is the X-S20, used as an analogue. — [Fujifilm X-S20 product page](https://www.fujifilm-x.com/global/products/cameras/x-s20/) (via search summary)
- For legacy X WEBCAM-mode bodies, Fujifilm says to set one-push AF, exposure compensation and film simulation on the camera before connecting the USB cable, because the PC-side settings screen can't be used. This is not stated for USB WEBCAM. — [Fujifilm Digital Cameras FAQ](https://digitalcamera-support-en.fujifilm.com/digitalcameraengpcdetail?aid=000006518&p=a065i00000975qpAAA); [Fujifilm X Webcam compatibility](https://www.fujifilm-x.com/global/support/compatibility/software/x-webcam/)
- The legacy X Webcam workflow ran in STILL mode, with drive S, PRE-AF ON, face detection ON, full auto exposure and AF-S recommended. It also suggested turning on "PREVIEW EXP./WB IN MANUAL MODE" if exposure looked wrong. This applies to X Webcam, not to USB WEBCAM. — [Fujifilm X Webcam manual](https://fujifilm-dsc.com/en-int/manual/webcam/)
- The mode dial has four custom positions; one reviewer relies on "the four custom modes on the mode dial". — [Fujiframe X-M5 review](https://fujiframe.com/articles/fuji-x-m5-review)
- Firmware 1.10 fixed custom settings (ISO and some audio settings) not being kept after power cycling. Update to 1.10 or later before relying on a C slot. — [Fujifilm X-M5 firmware page](https://www.fujifilm-x.com/en-us/support/download/firmware/cameras/x-m5/)
- The film simulation dial offers up to 20 looks that apply to both photos and video. These include PROVIA/STANDARD, REALA ACE, Classic Chrome, CLASSIC Neg., Velvia, ASTIA, PRO Neg. Std, NOSTALGIC Neg. and ACROS, plus Grain, Color Chrome and WB shift. Vlog features include Portrait Enhancer (Weak/Medium/Strong), Background Defocus and Product Priority. AF offers deep-learning face and eye detection. For video, Fujifilm says to use AF-C with Wide/Tracking and touch the subject. — [Fujifilm X-M5 product page](https://www.fujifilm-x.com/global/products/cameras/x-m5/)
- The film simulation list also includes ETERNA, ETERNA Bleach Bypass and PRO Neg. Hi. — [Fujiframe X-M5 review](https://fujiframe.com/articles/fuji-x-m5-review)
- The connection settings themselves are saved under NETWORK/USB. They can be backed up through "Saving and Loading Settings" (FUJIFILM TETHER APP) using USB RAW CONV./BACKUP RESTORE mode. — [Fujifilm X-M5 manual: Network/USB Setting Menus](https://fujifilm-dsc.com/en/manual/x-m5/connections/network_usb_menu/)

### Inferences
- CONNECTION MODE is a network/USB setting, not part of a C slot. Once set to USB WEBCAM, the camera stays a webcam whenever it is plugged into a computer. To copy files over USB you must switch back to USB CARD READER. Phone-transfer and tether workflows also depend on this setting.
- Proposed "webcam" C slot, best guess pending verification: film sim, WB, ISO, aperture, shutter, AF-C with face/eye detection, and Portrait Enhancer if available in that mode. Put the dial on that C position before connecting, and check whether the stream follows the movie or the stills settings. One way to tell: change only the movie-menu film sim and watch the feed.
- The film simulation dial may override the C slot's film sim, depending on the dial's FS1/FS2/FS3 assignment. Check that the dial position doesn't override the look.

### Gaps
- No official list of which settings are honored, or ignored, under USB WEBCAM on the X-M5. No confirmation of movie vs stills mode during UVC.
- No confirmation that Portrait Enhancer, Background Defocus, digital IS or face/eye AF are active during UVC streaming.

## 3. Power, heat and auto power off for long calls

### Takeaway
The X-M5 runs from USB while it is on, with a power-supply icon. Fujifilm says the battery **does not charge while the camera is on** and "will begin to gradually decline". The USB supply is low-power: 5 V/500 mA charging input, with up to 7.5 W recommended. Treat USB as a range extender, not guaranteed unlimited power. For calls of an hour or more, a dummy battery is the robust option, but Fujifilm does not list the CP-W126 as X-M5-compatible. Turn off AUTO POWER OFF. AUTO POWER OFF TEMP. can be set to HIGH with the camera on a tripod or arm. The optional FAN-001 extends continuous recording time.

### Cited Findings
- "The battery does not charge while the camera is on. If the camera is turned on during charging, charging ends and USB powers the camera instead"; the battery level then "will begin to gradually decline." A power-supply icon shows when the camera is powered by USB. Charging input is 5 V/500 mA (about 300 min). Connect directly to the computer, not through a hub. Charging stops if the computer sleeps. — [Fujifilm X-M5 manual: Charging the Battery](https://fujifilm-dsc.com/en/manual/x-m5/first_step/battery_charge/)
- USB charger output must be at least 2.5 W, and up to 7.5 W "in order to achieve the maximum charging speed". Use a USB-IF-certified adapter or USB-C to USB-C cable rated 7.5 W or more. Auto power off is 2 minutes by default. — [Fujifilm X-M5 manual: Power Consumption](https://fujifilm-dsc.com/en/manual/x-m5/technical_notes/power_consumption/)
- The webcam steps say to use AUTO or POWER SUPPLY OFF/COMM ON, and not POWER SUPPLY ON/COMM OFF, which disables data. — [Fujifilm X-M5 manual: Using the Camera as a Webcam](https://fujifilm-dsc.com/en/manual/x-m5/connections/webcam/)
- POWER MANAGEMENT settings: AUTO POWER OFF (5 MIN, 2 MIN, 1 MIN, 30 SEC, 15 SEC, OFF); PERFORMANCE (BOOST, NORMAL, ECONOMY); and AUTO POWER OFF TEMP. With STANDARD, the camera warns, then shuts down at the standard temperature. HIGH allows higher temperatures and longer recording, but warns of low-temperature burns, so use it on a tripod. — [Fujifilm X-M5 manual: Power Management](https://fujifilm-dsc.com/en/manual/x-m5/menu_setup/power_management/)
- The X-M5 uses the small NP-W126S. One reviewer estimates about 50 minutes at 4K/30p recording. — [Fujiframe X-M5 review](https://fujiframe.com/articles/fuji-x-m5-review)
- The optional FAN-001 cooling fan attaches to the back and extends continuous video recording. — [Fujifilm X-M5 product page](https://www.fujifilm-x.com/global/products/cameras/x-m5/)
- Fujifilm's CP-W126 DC coupler page has a compatibility list that does **not** include the X-M5. The AU page says to use it with the AC-9V/AC-9VS adapter. — [Fujifilm CP-W126 page](https://www.fujifilm-x.com/global/products/accessories/cp-w126/); [Fujifilm CP-W126 (AU)](https://www.fujifilm-x.com/en-au/products/accessories/cp-w126/)
- Third-party NP-W126 dummy-battery kits (e.g., Neewer, DC 8V/3A) claim continuous AC power, but their lists don't include the X-M5. — [Neewer NP-W126 dummy battery kit](https://neewer.com/collections/20-off-products-1/products/neewer-np-w126-np-w126s-replacement-dummy-battery-charger-kit-66605402)
- A UVC list says Fujifilm UVC cameras can generally be powered by USB-C with Power Delivery, or by a dummy battery. — [diiorio.me UVC list](https://diiorio.me/posts/uvc-cameras/)
- A guide recommends a rehearsal "with the screen open for airflow". It also says the battery charges only when the camera is off, and that POWER SUPPLY OFF/COMM ON helps isolate USB power issues. — [Camera Lookout X-M5 webcam setup](https://cameralookout.com/fujifilm-x-m5-livestreaming-webcam-setup/)

### Inferences
- A Mac port supplies the camera's running power, which likely covers most or all of the draw in webcam mode, but the battery may still slowly drain on long calls. Keep the NP-W126S inserted. The manual implies the battery is part of the power path, though it doesn't say whether one is required. A full battery plus USB power should comfortably cover typical 30 to 90 minute calls. Monitor the level for marathon sessions.
- Dummy battery: the X-M5 battery sits in the bottom compartment. Whether a coupler cable can exit with the door closed, or with the door open, is unverified. Third-party NP-W126 couplers fit electrically (same battery family), but neither Fujifilm nor the sellers confirm X-M5 fit.
- Flip the LCD out (selfie position) during calls. It doubles as a monitor and improves airflow away from the body. Set PERFORMANCE to NORMAL rather than BOOST to reduce heat and drain.

### Gaps
- No official or community data on X-M5 heat or shutdowns during long UVC sessions. I found no Reddit or forum reports specific to the X-M5.
- No confirmation that a dummy battery or CP-W126 fits the X-M5's battery door. No statement on whether USB-C PD from a Mac fully sustains the camera indefinitely in webcam mode.
- Whether AUTO POWER OFF triggers during UVC streaming, as opposed to tethering, is not stated. Set it to OFF as a precaution.

## 4. Recommended image settings for a professional look (home office, window/mixed light, sometimes dim, 60 Hz Brazil)

### Takeaway
Kit lens XC15-45mm f/3.5-5.6 OIS PZ at about 15-18 mm, at the widest aperture (f/3.5 at 15 mm). Movie-style exposure: shutter 1/60 (or 1/120) to stay in sync with Brazil's 60 Hz lighting, which flickers at 120 Hz. Auto ISO capped around 3200-6400. Fixed Kelvin WB (or AWB if window light changes a lot). REALA ACE or PROVIA for natural skin; ETERNA or CLASSIC Neg. for a softer, cinematic look. AF-C with face/eye detection on. Most of these are standard video-practice recommendations rather than X-M5-documented webcam settings; they are labeled as inferences below.

### Cited Findings
- Kit lens: the XC15-45mm F3.5-5.6 OIS PZ, shown with the X-M5 body. — [Fujifilm X-M5 product page](https://www.fujifilm-x.com/global/products/cameras/x-m5/); [Wex listing (X-M5 with XC 15-45mm f3.5-5.6 OIS PZ)](https://www.wexphotovideo.com/fujifilm-x-m5-digital-camera-body-with-xc-15-45mm-f3-5-5-6-ois-pz-lens-black-3201997/)
- AF: deep-learning face and eye detection. Fujifilm's video recommendation is AF-C with Wide/Tracking. — [Fujifilm X-M5 product page](https://www.fujifilm-x.com/global/products/cameras/x-m5/)
- Film simulations available include PROVIA/STANDARD, REALA ACE, CLASSIC Neg., ETERNA and PRO Neg. Std, plus Color Chrome, Grain and WB shift on the red and blue axes. Portrait Enhancer (Weak/Medium/Strong) and Background Defocus are vlog features. — [Fujifilm X-M5 product page](https://www.fujifilm-x.com/global/products/cameras/x-m5/); [Fujiframe X-M5 review](https://fujiframe.com/articles/fuji-x-m5-review)
- Digital stabilization crops by 1.32x, and 4K/60 crops by about 1.17-1.18x (sources differ). That matters for wide framing at 15 mm, so keep digital IS **off** on a fixed mount. — search summary of [Park Cameras review](https://www.parkcameras.com/blog/reviews/fujifilm-x-m5-camera-review_x-14-10) and [Photography Blog review](https://www.photographyblog.com/reviews/fujifilm_x_m5_review)
- For legacy webcam use, Fujifilm suggests turning on "PREVIEW EXP./WB IN MANUAL MODE" if exposure seems off. This is useful for a manual-exposure C slot so the feed matches the set exposure. — [Fujifilm X Webcam manual](https://fujifilm-dsc.com/en-int/manual/webcam/)
- Older Fujifilm bodies have a FLICKER REDUCTION option for fluorescent-type lighting; the X-T5 also has "Flickerless S.S. Setting". I could not confirm the X-M5's exact option names. — [Unofficial Fuji X guide on flicker](https://jmplisson.substack.com/p/flicker-reduction-vs-flickerless); [X-T3 manual MOVIE SETTING](https://fujifilm-dsc.com/en/manual/x-t3/menu_shooting/movie_setting/)

### Inferences (recommended webcam C-slot; verify on the camera)
- **Framing:** 15-18 mm at about 0.8-1.2 m (head and shoulders, eyes on the upper third). Raise the camera to eye level. The power zoom lens extends and retracts at power-on, so check framing after each power cycle.
- **Aperture:** f/3.5 (widest at 15 mm) to gather light and soften the background a little. Depth of field at 15 mm is deep anyway, so Background Defocus may add separation.
- **Shutter:** **1/60** or **1/120** in Brazil (60 Hz mains, so lights flicker at 120 Hz). Avoid 1/50 and other non-multiples, which can band under LED or fluorescent light. 1/60 suits 30p. Leave auto shutter off if possible.
- **ISO:** Auto ISO with a max of 3200 (6400 when dim). Use exposure compensation of 0 to +1/3 for brighter skin. Alternatively, use A mode at f/3.5 with Auto ISO and a minimum shutter of 1/60, if the shutter setting carries into UVC.
- **White balance:** a fixed Kelvin value stops color shifting during the call. Use about 5000-5600 K for daylight from a window, or about 3200-4000 K for warm indoor bulbs in the evening. Mixed light favors a fixed value matched to the dominant source, or AWB (white priority) if the light changes through the day. Better still, add a daylight LED key light so you can lock 5600 K.
- **Film simulation:** REALA ACE (neutral, accurate skin) or PROVIA as safe defaults. ETERNA (low contrast, muted) for a cinematic, flattering look, though it can look flat in dim light. CLASSIC Neg. adds character but shifts skin. Avoid Velvia, which oversaturates skin. Suggested tone settings: Highlight -1, Shadow -1, Color 0, Sharpness -1, Noise Reduction 0 or -1, Grain off, Color Chrome off or weak. Portrait Enhancer Weak if it is available in that mode.
- **AF:** AF-C with face/eye detection ON (Wide/Tracking), or MF locked on the face for zero hunting. Turn off any AF-assist or focus-check aids that might show in the output.
- **Avoid in webcam mode:** F-Log2 (flat profile), digital IS (crops), any on-screen info (UVC is clean, unlike HDMI). Clean HDMI and a capture card are not needed.
- **Audio:** use a dedicated USB mic or the Mac's mic. Camera audio over UAC is unconfirmed, and if it does appear, select only one mic in the app to avoid echo.

### Gaps
- No X-M5-specific test of which film sim or tone settings carry into the UVC stream.
- X-M5 flicker-reduction menu name and location not confirmed.

## 5. Mounting and Mac practicalities

### Takeaway
Use a desk arm or small tripod at eye level with a 1/4"-20 mount, and a 1 m or shorter data-rated USB-C cable straight to the Mac. Fujifilm says the camera works with any conferencing app. Mirroring is a self-view setting in the apps.

### Cited Findings
- USB cable 1 m or shorter, suitable for data transfer. — [X-M5 manual: Connecting via USB](https://fujifilm-dsc.com/en/manual/x-m5/connections/connect_usb/)
- USB WEBCAM models are "recognized as a webcam by a USB device, so it can be used with all web conferencing apps". Apps Fujifilm tested with its webcam products include Zoom, Teams, Google Meet (Chrome/Edge), Skype, LINE and OBS Studio. If one app misbehaves, try its browser version or a USB 2.0 cable. — [Fujifilm Digital Cameras FAQ](https://digitalcamera-support-en.fujifilm.com/digitalcameraengpcdetail?aid=000006518&p=a065i00000975qpAAA)
- Legacy X Webcam guidance: quit other apps that grab the camera (X Acquire, Capture One tether, X RAW STUDIO) before streaming. After calls, switch the connection mode back to a non-tether mode so the camera behaves normally on other USB hosts. — [Fujifilm X Webcam manual](https://fujifilm-dsc.com/en-int/manual/webcam/)
- The Tripod Grip TG-BT1 has record and zoom controls and is designed for the X-M5's vlog use. — [Fujifilm X-M5 product page](https://www.fujifilm-x.com/global/products/cameras/x-m5/)
- Guide recommendations: a 1 m, 10 Gb/s USB-C cable (StarTech USB31CC1M); rehearse with the screen open. — [Camera Lookout X-M5 webcam setup](https://cameralookout.com/fujifilm-x-m5-livestreaming-webcam-setup/)

### Inferences
- In macOS, the camera should appear as a video device named after the camera. Select it in Zoom (Settings > Video > Camera), Meet (Settings > Video), FaceTime or Photo Booth (Video menu), or OBS (Video Capture Device). Turn off "Mirror my video" in Zoom only if you want the self-view unflipped; other people always see the unmirrored image.
- macOS Continuity Camera and app-side effects (Center Stage, Portrait, Studio Light via Control Center Video Effects) may also be available for any camera on Apple silicon. This is not verified for the X-M5.
- Keep the camera's USB-C cable strain-relieved: tape or clip it to the arm. The port is on the grip side, so a right-angle USB-C plug helps when the LCD is flipped out.
- Since CONNECTION MODE stays on USB WEBCAM, plugging the camera into the Mac only to copy files will start the webcam instead. Switch to USB CARD READER, or use the SD card or XApp, for file transfer.

### Gaps
- No Mac-specific X-M5 reports found (e.g., macOS 15/26 behavior, whether a Video Effects button appears, actual resolutions offered to Zoom and OBS).
