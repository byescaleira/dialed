<div align="center">

# Dialed

**Tell us what you are shooting. Your camera is ready.**

An iPhone app that sets up a Fujifilm X-M5 for you: the right film-simulation recipe for the light you have now, the four custom banks C1–C4 in one go, and exposure in three levels (Beginner, Medium, Pro). This repository holds the open research and the open recipe catalog behind it.

![status](https://img.shields.io/badge/status-research%20%26%20catalog-d23a22)
![camera](https://img.shields.io/badge/camera-FUJIFILM%20X--M5-1d5562)
![catalog](https://img.shields.io/badge/catalog-v3-1d5562)
![content](https://img.shields.io/badge/content-CC%20BY%204.0-5d6063)
![code](https://img.shields.io/badge/code-MIT-5d6063)
![vault](https://img.shields.io/badge/Obsidian-vault-7c3aed)

[Research](docs/research/README.md) · [Catalog](catalog/README.md) · [Recipe method](docs/recipe-method.md) · [Gear method](docs/gear-method.md) · [Brief](docs/brief.md) · [Roadmap](docs/roadmap.md)

</div>

> [!NOTE]
> The app itself is not built yet. Phase 1 of the [roadmap](docs/roadmap.md) proves on a real camera what the iPhone can change before any screen is designed. Research, brief and roadmap are written in Brazilian Portuguese; the catalog and code are in English.

## What is here

| Part | What it holds |
| --- | --- |
| [`docs/research/`](docs/research/README.md) | Every research report, with a source, a date and a confidence level for each claim. Photo by genre, video, lenses, filters, flashes, how to measure gear, the Fuji audience, teaching in the app, what happens after the shot, recipe creation, and how the X-M5 can be controlled. |
| [`catalog/`](catalog/README.md) | One JSON catalog with a schema: the X-M5 and its 20 film simulations, every parameter with its range, the camera's rules (DR × ISO and more), 34 lens profiles, filters, flashes and the rules to combine them, 41 photo situations, 15 video situations, 4 bank kits, the scoring rules, and home measurement protocols. |
| `catalog/generated/` | 232 photo recipes and 74 video recipes built from original looks by `scripts/build_recipes.py`, on top of the 12 hand-written ones. |
| [`scripts/`](scripts) | `build_recipes.py` builds the recipes; `validate_catalog.py` checks the schema, the camera's limits, shutter speeds that hold without in-body stabilization, video modes per region, the kits, filter and flash data, and the ND each video situation needs in full sun. |

```mermaid
flowchart LR
  R[docs/research] --> M[docs/recipe-method.md]
  R --> GM[docs/gear-method.md]
  GM --> C
  M --> L[catalog/source: looks, light conditions, taxonomy]
  L --> B[scripts/build_recipes.py]
  B --> G[catalog/generated: photo and video recipes]
  C[catalog/catalog.json: camera, lenses, situations, kits] --> V[scripts/validate_catalog.py]
  G --> V
```

## Open it in Obsidian

The whole repository is an Obsidian vault. Open the repository folder as a vault and start at [`docs/research/README.md`](docs/research/README.md).

- Each note has properties (`title`, `date`, `kind`, `cameras`, `topics`, `language`), and [`research.base`](docs/research/research.base) turns them into a filterable table.
- Topic pages for photo, video, recipes, lenses, filters and flash, banks, audience and the app live in [`docs/research/topics/`](docs/research/topics).
- New research starts from [`docs/research/_templates/research.md`](docs/research/_templates/research.md). `cameras` takes any Fujifilm body, so the vault can grow beyond the X-M5.
- Links are plain relative Markdown, so everything also reads on GitHub.

## Build and check the catalog

```sh
python3 -I scripts/build_recipes.py
python3 -I scripts/validate_catalog.py
```

Python 3 only, no dependencies. Run the validator after every change; add `--verbose` to see the informational notes.

## Rules for the content

- **Only original recipes are bundled.** Recipes by other authors appear by name and link only; their settings stay on the author's page.
- **No third-party images.** The research links to photos and never copies them.
- **Every claim has a source.** Anything not yet confirmed on a real camera is marked `verified: false` or `needsFieldTest: true`.

## License

Code under the [MIT License](LICENSE). Research and catalog under [CC BY 4.0](LICENSE-CONTENT.md).

Dialed is an independent project and is not affiliated with or endorsed by FUJIFILM Corporation. FUJIFILM, X-M5 and the film simulation names are trademarks of their owners, used here only to describe compatibility.
