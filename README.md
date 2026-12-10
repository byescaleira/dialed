<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/header-dark.svg">
  <img src="docs/readme/header-light.svg" alt="Dialed. Open film recipes and research for the X-M5" width="100%">
</picture>

<p align="center">
<img alt="Status" src="https://img.shields.io/badge/status-under%20construction-1E8A3C?labelColor=232227">
<img alt="Camera" src="https://img.shields.io/badge/camera-Fujifilm%20X--M5-1E8A3C?labelColor=232227">
<img alt="Catalog" src="https://img.shields.io/badge/catalog-v4-1E8A3C?labelColor=232227">
<img alt="Vault" src="https://img.shields.io/badge/vault-Obsidian-1E8A3C?labelColor=232227">
<img alt="Python" src="https://img.shields.io/badge/python-3-3776AB?labelColor=232227&logo=python&logoColor=white">
<img alt="License" src="https://img.shields.io/badge/license-MIT%20%7C%20CC%20BY%204.0-62626a?labelColor=232227">
</p>

<p align="center">
Open film recipes and research for the Fujifilm X-M5, in an Obsidian vault and a JSON catalog.<br>
The groundwork for an iPhone app that will set up the camera. The app is not built yet.
</p>

<p align="center">
<a href="#-status">Status</a> · <a href="#-features">Features</a> · <a href="#-getting-started">Getting started</a> · <a href="#-documentation">Documentation</a> · <a href="#-license">License</a>
</p>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/mark-dark.svg"><img src="docs/readme/mark-light.svg" alt="" width="24"></picture> Status

Under construction. The app is not built yet and is not on the App Store. This repository holds the research, the catalog, the brief and the roadmap. Phase 1 of the [roadmap](docs/roadmap.md) tests on a real X-M5 what the iPhone can change, before any screen is designed.

| | |
| --- | --- |
| Camera | Fujifilm X-M5 |
| Catalog | Schema 4.0.0, updated 2026-12-08 |
| Built with | A JSON catalog with a JSON Schema, Python 3 scripts with no dependencies, an Obsidian vault |
| Planned app | iPhone and iPad first |
| Made for | People with an X-M5 who want its colors without studying the manual |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/mark-dark.svg"><img src="docs/readme/mark-light.svg" alt="" width="24"></picture> Features

- **A research vault.** 26 dated reports on photo by genre, video, lenses, filters, flashes, measuring gear, the audience, teaching, editing and how the X-M5 can be controlled. Every claim has a source, a date and a confidence level.
- **One catalog with a schema.** The X-M5 and its 20 film simulations, 24 parameters with their ranges, the camera's rules, 34 lens profiles, 7 filters, 9 flashes, 41 photo situations, 15 video situations, 4 kits for the C1–C4 banks and 9 home measurement protocols.
- **Recipes built from original looks.** 12 hand-written photo recipes, 232 generated from 36 looks and 13 light conditions, and 74 video recipes.
- **A validator.** It checks the schema, the camera's limits, shutter speeds that hold without in-body stabilization, video modes per region, the kits, the filter and flash data, and the ND each video situation needs in full sun.
- **Only original content.** Recipes by other authors appear by name and link only, and the research links to photos instead of copying them. Anything not yet confirmed on a real camera is marked `verified: false` or `needsFieldTest: true`.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/mark-dark.svg"><img src="docs/readme/mark-light.svg" alt="" width="24"></picture> Getting started

1. Clone the repository. Python 3 is the only requirement.
2. Build the recipes and check the catalog. Run the validator after every change; `--verbose` adds the informational notes.

   ```sh
   python3 -I scripts/build_recipes.py
   python3 -I scripts/validate_catalog.py
   ```

3. To browse the research, open the repository folder as an Obsidian vault and start at [`docs/research/README.md`](docs/research/README.md). The links are plain relative Markdown, so everything also reads on GitHub.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/mark-dark.svg"><img src="docs/readme/mark-light.svg" alt="" width="24"></picture> Documentation

| Document | What it holds |
| --- | --- |
| [Research](docs/research/README.md) | The index of the reports, the topic pages and the template for new research |
| [Catalog](catalog/README.md) | Every block of `catalog.json` and what changed in each version |
| [Recipe method](docs/recipe-method.md) | How the catalog and the generated recipes are made |
| [Gear method](docs/gear-method.md) | How lens, filter and flash combine, and how to measure each one at home |
| [Brief](docs/brief.md) | The problem, the audience, the promise and the alternatives |
| [Roadmap](docs/roadmap.md) | The phases up to 1.0 and the decisions of 2026-12-08 |
| [All documents](docs/README.md) | The index of `docs/` |

The brief, the roadmap and the methods are in English, like the catalog data and the code. The research records in `docs/research/` stay in Brazilian Portuguese, as they were written.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/readme/mark-dark.svg"><img src="docs/readme/mark-light.svg" alt="" width="24"></picture> License

The code in `scripts/` is under the [MIT License](LICENSE). The research and the catalog, generated recipes included, are under [CC BY 4.0](LICENSE-CONTENT.md). The pages, recipes, photos and LUTs of other authors that the research links to belong to them.

Dialed is an independent project and is not affiliated with or endorsed by FUJIFILM Corporation. FUJIFILM, X-M5 and the film simulation names are trademarks of their owners, used here only to describe compatibility.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/footer-dark.svg">
  <img src="docs/readme/footer-light.svg" alt="byescaleira" width="100%">
</picture>

<p align="center"><sub>Part of <a href="https://byescaleira.com">byescaleira</a></sub></p>
