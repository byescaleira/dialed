# Dialed 1.0 roadmap

Size L. Each phase is an M change, with analysis and REASONS Canvas approved before code, and ends in a PR to `development`. State of each phase: draft → approved → in progress → delivered.

Phase 1 is a hardware gate: everything after it depends on what the X-M5 really accepts.

Revision of 2026-12-08, with the day's research (index in [research/README.md](research/README.md)):
- the remote control left 1.0 (decision no. 1);
- gear got a phase of its own;
- the Bluetooth connection became a phase 1 question;
- sharing, reading the recipe from the photo and taking it to the editor gained scope.

| Phase | Delivery | Done when | State |
| --- | --- | --- | --- |
| 1 | **Proof on the camera and foundation.** `bin/new-app Dialed`, `CatalogKit` and `CameraLink`, with no interface. `CatalogKit` decodes the v4 catalog (recipes, situations, lenses, filters, flashes, measurement protocols and kits) and `generated/recipes.json`, applies the `constraints` and the `macros`, and ports the validator and the look × condition engine to Swift, tested against the 232 results of the script. `CameraLink` covers USB through ImageCaptureCore with PTP commands, Bluetooth pairing through AccessorySetupKit and the settings backup over Bluetooth ([connection](research/2026-12-08-camera-link-features.md)). An own maker notes reader reads the recipe from original JPEG and RAF files, with tests on real X-M5 files. | **On the real X-M5, over USB:** the app reads and writes a bank, checks the read-back and saves and restores a restore point. **Over Bluetooth:** the question "does the Bluetooth backup carry C1–C4?" has a recorded answer. **On the photos:** known values confirm the EXIF tags (WB fine tune, the two NRs) and the ranges without confirmation, and the reader returns the same recipe each photo was made with. **Banks:** a bank written as video ("Custom Mode Setting") works in video mode; the default of "Auto Update Custom Setting" and what FS1–FS3 do with C1–C4 are noted. **Record:** result in an ADR, with the PTP codes marked `verified` in the catalog and the firmware tested. | draft |
| 2 | **Library and recipe.** The 244 recipes with search and filters by facet (light, place, subject, weather, mood, color, B&W), editorial collections, "your most used" counted only on the device, detail with the source look and the adaptation to light, `constraints` alerts, level switch (Beginner/Medium/Pro) in Settings. A recipe only shows if the body has the simulation (`filmSimulations`). | All Pro level parameters editable; the Beginner level shows only the recipe and the why; filtering "night + city" returns only clean, valid recipes. | draft |
| 3 | **Send to the camera.** Connection guide (USB mode RAW CONV./BACKUP RESTORE), diagnosis in plain language (wrong mode, cable, Lightning iPhone, camera busy with another app), warranty and "unofficial" warning before the first write, restore point before writing, sending a recipe to C1–C4 and reading it back. The app warns when the camera firmware is newer than the last one tested. If phase 1 proves Bluetooth, it comes in as a second channel, with USB-C as the default (decision no. 3). | Sending confirmed on the X-M5 on all 4 banks; restore works; the warning shows only the first time; clear error without a cable, in the wrong mode and with untested firmware. | draft |
| 4 | **The moment and the request.** Hour-by-hour weather through WeatherKit (decision no. 2), sun phase, `lightResolver` and scoring by facets: the 3 best recipes with the reason. On iOS 27 with Apple Intelligence, "describe what you want" and "use this photo" through Foundation Models, which returns facets and intentions; the engine builds the recipe (see `recipe-method.md` §4). It is the Beginner's home screen, which starts with "what are you going to shoot". "Light now" widget with the suggested recipe. | The case "cloudy Montjuïc at 1 pm, landscape" returns a gray sky look first, and "city at night" returns a clean recipe; the text request never generates an invalid recipe (tests with fixed model answers); without Apple Intelligence, facet search covers the same request. | draft |
| 5 | **Kits, import and sharing.** The 4 Medium controls (`macros`), building and sending a C1–C4 kit at once, the person's own recipes and kits in their iCloud, typing a recipe from a blog for own use, reading the recipe from an original Fujifilm photo through `PHAssetResource`, converting X-Trans IV → V. Sharing the recipe as an own file (`Transferable`), link, QR and 4:5 and 9:16 card with the photo, with attribution. Exporting the recipe as an approximate XMP preset for Lightroom (decision no. 4). App Intents for "apply recipe to the bank", "which recipe for this light" and "going-out checklist", with a Control in Control Center. | "Travel four" kit sent in one tap; an own recipe survives changing iPhones; a photo from the X-M5 becomes the same recipe it was made with, and a recompressed photo warns that it lost the data; a link or QR opened on another iPhone validates and shows the same recipe; the preset imports into Lightroom mobile; a Shortcut applies a recipe to a bank. | draft |
| 6 | **Gear in the math.** Profiles of the catalog lenses (safe shutter speed without IBIS, minimum focus distance, thread), filters (ND needed per situation, "ND missing" or "ND near the X", fit rule, polarizer and black mist), flashes (range from the guide number, HSS warning above 1/180, bounce or diffuser, menu steps and compatibility status). Guided tests for the person to measure their own gear, with the result only on the device ([gear-method.md](gear-method.md)). | "Waterfall at midday" with the person's 1.5–5 ND says how many stops to use and warns when ND is missing; "portrait with flash" says the range at the situation's aperture and ISO; a filter smaller than the thread is refused; a measurement made by the person replaces the catalog value. | draft |
| 7 | **Situations, video and learn.** About 40 photo situations and 15 video ones, each with AF, drive, metering, minimum shutter speed by lens and up to 3 common mistakes. New situations (product, interiors, snow, beach, rain) marked "general technique, not tested on the X-M5". Video: looks (simulation + video settings), 50/60 Hz region, and battery and heat warning with the official numbers. Learn tab: cards by level and genre (among them "simulation dial × C banks" and "is it worth it without IBIS"), TipKit tips in place of the control and an exposure simulator. After-the-click guides: import by cable, RAW on iPhone, F-Log2 on iPad (link to the official LUT), webcam and export to social media. Editing guides by level, with the note "how to edit keeping this look" on each recipe ([professional editing](research/2026-12-08-pro-editing.md)). Research of 2026-12-07 and 2026-12-08. | "City at night" with the XC15-45 and with a prime without OIS suggests different minimum shutter speeds; in Barcelona the video situations come out at 25/50p and 1/50; a situation without a source shows marked as "to test"; each recipe has the editing note. | draft |
| 8 | **Polish and launch.** Short, optional onboarding, Settings with the attribution line in About, 10 languages, site with the compatibility page by firmware, store texts and screenshots, store checklist (name and icon without brand, generic keywords, privacy policy, purpose strings for Bluetooth, local network and Photos, optional location), privacy "Data Not Collected". No paywall in 1.0. | Texts translated; store checklist complete; build on TestFlight; publishing only with the user's ok. | draft |

## Decisions of 2026-12-08

The four recommendations below were accepted by the user on 2026-12-08. They become ADRs in `adr/` when phase 1 creates the folder.

1. **The remote control with live view leaves 1.0.**
   - **Why:** the official XApp and Shutter+ already do it, Wi-Fi is the most unstable part, and Dialed's difference is the decision, not the remote.
   - **In place of the remote:** the app guides XApp (location, transfer) and phase 6 becomes gear.
2. **Weather through WeatherKit.**
   - **Why:** it is Apple's, needs no third party and gives 500 thousand calls per month per developer account ([integrations](research/2026-12-08-integrations-sharing.md)).
   - **Open-Meteo:** needs no account; it stays as a reserve if the quota is not enough.
3. **If Bluetooth writes recipes in phase 1, it comes into 1.0.**
   - **How:** in phase 3, as a second channel, with USB-C as the default. If it does not write, Bluetooth stays only for pairing and location.
4. **1.0 exports a Lightroom preset.**
   - **How:** the approximate XMP preset, with the warning that the camera is the source of the look.
   - **LUT .cube:** stays for later, because generating it well needs renders from the camera itself.

## After 1.0

- **Remote control with live view**, as a Pro candidate.
- **Recipe .cube LUT** and **own "recipe from any photo" model**, both made with RAWs rendered by the camera itself with the catalog recipes (`recipe-method.md` §8). Before that, an experiment measures whether the USB batch holds up to the volume.
- **Other Fujis**, starting with the 5th-generation bodies with the same 20 simulations (X-T50, X-T30 III, X-E5, X100VI); only the exposure tips change ([other Fujis](research/2026-12-08-other-fujis.md)).
- **Optional community** with real "popular", only with consent, updated privacy label and the moderation that rule 1.2 asks for.
- **Photo transfer** through the phase 1 channel, if it makes sense after guiding XApp.

## Free × Pro

Everything free in 1.0, no paywall (the user's decision, 2026-12-06; ADR in phase 1). Pro candidates after real use: one-tap kits, remote with live view and a trip plan by city and hour.

## Risks

1. **The X-M5 refuses the write.** If phase 1 fails on USB, the app becomes a guide, with the recipe shown step by step to type into the camera.
2. **New firmware breaks the connection.** The X-M5's 1.20 changed pairing and left Camera Remote behind. Each firmware is tested and listed on the compatibility page, and the app warns before writing with untested firmware.
3. **Warranty and App Store.** The warning shows before the first write. There is precedent in the store (Fuji X Weekly, Fuji Recipes), but approval may change.
4. **Ranges without confirmation in the manual:** WB shift ±9, Monochromatic ±18, limits of AUTO ISO and the shutter. Confirm on the camera in phase 1.
5. **Foundation Models.** It only works with Apple Intelligence on, and the quality with a reference photo has not been measured by anyone. Facet search is the default path, and the AI only comes in if it beats the engine on the test scenes.
6. **Video banks.** The manual confirms that each bank C1–C4 is valid for photo or video ("Custom Mode Setting"). It is not known whether sending over USB writes that field; if it does not, the app explains the step on the camera.
7. **Reading the recipe from the photo.** The ImageIO Fuji dictionary has no defined keys, so the reader is our own and may be wrong on new firmware or on simulations like Acros. The tests use real files and the app says when it does not recognize a field.
8. **Content volume.** About 55 situations, video looks, lens profiles, filters, flashes, cards and guides, in 10 languages. Situations without a source come out marked "to test", and new content goes through the same catalog validator.
