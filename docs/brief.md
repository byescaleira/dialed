# Dialed brief

One page with the problem, the audience, the promise, the store name and the alternatives. The recipe method is in [recipe-method.md](recipe-method.md) and the gear method in [gear-method.md](gear-method.md). The research lives in [research/README.md](research/README.md):
- **2026-12-06:** camera control, market and recipe creation.
- **2026-12-07:** photo, video, lenses, audience, teaching and "after the click".
- **2026-12-08:** gear, protocol, other Fujis, communities, store and warranty, connection, integrations, editing software and professional editing.

Decisions that come out of this go in `adr/`.

## Problem

"I bought a Fujifilm for the colors, and I still shoot everything on Auto." The person knows recipes and manual mode exist, but:
- choosing the right recipe for today's light is guesswork;
- moving the recipe to the camera means typing 15 settings into small menus;
- aperture, shutter speed and ISO are still a mystery, and the lens, filter and flash they own change the math;
- connecting the camera to the phone is complaint no. 1 in every store: pairing, drops and slow transfer ([communities](research/2026-12-08-fuji-audience-communities.md)).

## Audience

**Main audience:** people who own a 5th-generation Fujifilm and want its colors without studying the manual. The first camera is the X-M5, with the kit lens, and that is the first user's case. People who already travel with the camera and want the right look in each place and at each hour are also included.

**Secondary audience:** people who edit in Lightroom or Capture One. This group gets a bridge: the approximate preset of the recipe and the guide on how to edit while keeping the look. The app does not become an editor.

## Positioning

"Tell us what you are shooting. Your camera is ready."

Dialed's difference is the decision, not the sending. Writing recipes to the camera is no longer new: at least three apps do it over a cable, and two advertise Bluetooth. None of them says which recipe and which exposure to use in this situation, with this lens and this filter, and why.

- **The right look for now.** The app chooses the recipe by the light and the sky of the hour, the scene and the person's taste, and says why in one sentence.
- **Own recipes that adapt.** 36 original looks, each one adjusted for 13 light conditions: 244 validated recipes, cataloged by light, place, subject, weather, mood and color. On iOS 27, the person can also describe what they want or show a photo; the AI picks the look and the engine builds the recipe, always valid.
- **The gear the person owns goes into the math.** The lens defines the safe shutter speed without IBIS and the minimum focus distance. The filter defines the ND that is missing and whether it fits the thread. The flash defines the range and when HSS is needed. Everything comes from the catalog, with a source, or from the measurement the person makes themselves.
- **All four banks at once.** C1–C4 go to the camera in one tap over the USB-C cable, validated before sending: the app refuses DR400 with ISO below 640, for example. Before writing, it saves a restore point; afterwards, it checks by reading back each setting.
- **A connection that explains.** The app points out the wrong USB mode, the cable, or the Lightning iPhone, and the firmware not yet tested, and says what to do. The compatibility page is by firmware.
- **Exposure in three levels.**
  - Beginner: picks the situation.
  - Medium: moves four simple controls.
  - Pro: all the recipe and exposure settings, with the reason for each.

  At every level the app respects the camera's physical dial and says so on screen.
- **Photo and video, with the why.** Situations by genre (street, portrait, concert, night sky, snow, product, vlog, vertical…) with focus, drive and the safe shutter speed for the mounted lens. Videos come in 25/50p for Europe, with battery and heat warnings. The app teaches in place of the control, one sentence per setting, no course.
- **From the camera to the editor and social media.** The recipe is shared as a file, link, QR or a card with the photo, and is read back from the JPEG or the original RAF. It also becomes an approximate preset for Lightroom. The guides cover importing by cable, RAW on iPhone, F-Log2 and editing by level without losing the look.

Honest limit: the P/A/S/M mode belongs to the physical dial. The app adjusts the values inside the mode and never promises to change the dial.

## Store name

| Language | Name (≤ 30) | Subtitle (≤ 30) |
| --- | --- | --- |
| en-US | Dialed: Film Recipes & Camera (29) | Set your camera in one tap (26) |

The name was chosen by the user on 2026-12-06 and still has to be free in App Store Connect.
- **Fujifilm brand:** it does not go in the name, the icon or the keywords. It appears only nominatively in the store text ("works with FUJIFILM X-M5"), with the attribution line: trademarks of FUJIFILM Corporation, app not affiliated.
- **Simulations:** the names (Velvia, Provia, Classic Neg…) are registered trademarks and appear only as a reference to the camera setting ([store, brand and warranty](research/2026-12-08-store-brand-warranty.md)).

## Competitors

| Alternative | What it does well | Where Dialed wins |
| --- | --- | --- |
| No app: camera menus, blog in the browser | Free, full control | One tap instead of 15 settings per bank; the choice by the light of now |
| Fuji X Weekly | 400+ recipes; sends a recipe over USB-C (X-M5 since 2026-08); free, Patron at US$ 19.99/year | Choice by weather, scene and gear; all 4 banks at once; exposure for beginners; own open catalog |
| Fuji Recipes | Reads and writes recipes over Bluetooth (lists the X-M5) and USB-C; from US$ 8.99/month to US$ 89.99 lifetime | Free; explained recommendation; validation before sending |
| Huginn | Sends over Bluetooth to C1–C7 (beta) | Closest technical competitor; Dialed wins on choosing by the moment and guided exposure |
| FUJISTYLE, Simulated Film, FxjiMate | Community or QR, cards and frames, import from JPG | Choice by the moment; sending that warns when it fails; "your most used" without collecting data |
| Film Recipes, Fuji Frame, FilmDesk | Large libraries, AI, sending over USB | Explained recommendation, usage levels, AI that never generates an invalid recipe |
| FUJIFILM XApp | Official: transfer, remote, backup, location and firmware | Recipes, banks, exposure and gear; Dialed guides XApp instead of repeating it |
| Shutter+ | Full X-M5 remote, intervalometer, Apple Watch; US$ 29.99/year | Does not compete: Dialed prepares the camera, and the remote stays with those who already do it well |

## Business and platforms

- **Model:** everything free in 1.0, no paywall (the user's decision, 2026-12-06). This goes against the freemium standard and becomes an ADR in phase 1. Competitors charge from US$ 14.99/year to US$ 89.99, and the expensive subscription is a repeated complaint. Pro is decided after real use.
- **No community in 1.0.** Public feed and profiles require moderation under App Store rule 1.2. Sharing is by file, link, QR and card.
- **Warranty:** Fujifilm says unlicensed software may void the warranty. The app shows the warning before the first write and stores the confirmation on the device.
- **Platforms:**
  - 1.0 on iPhone and iPad, which connect to the camera.
  - Mac with the same code (ImageCaptureCore exists on macOS).
  - visionOS only with the catalog and the guides, without a connection.
- **Apple system:** Shortcuts and Siri through App Intents, a Control in Control Center, a "light now" widget, and the person's recipes and kits in their own iCloud. Apple does not offer MCP on iOS; App Intents are the path for agents.
- **Recipes:**
  - the embedded catalog only has original recipes (CC BY 4.0);
  - third-party recipes come in as a link, or as a recipe the person types or imports from their own photo, for their own use;
  - no converting third-party recipes into presets and no hosting Fujifilm's LUTs.
- **Code:** no GPL or LGPL library inside the app (libgphoto2, LibRaw, darktable). libfuji (MIT) serves as a protocol reference, with credit.
