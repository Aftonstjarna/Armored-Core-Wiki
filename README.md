# Armored Core Wiki

Hub repository for the **Armored Core** player reference wiki — missions, parts, hidden parts, Human Plus mechanics, rankings, endings, movement and Kaze physics, secret button combos, and PC port guides verified directly against retail *Armored Core* disc assets (`SCUS-94182`) and decompiled source code.

> [!NOTE]
> Wiki pages and reference tables were compiled and verified directly against retail *Armored Core* game files and port source code with AI assistance.

## Browse the Wiki

- **[Armored Core Wiki (GitHub Pages)](https://www.unofficial-armored-core.wiki/)** — public site built with Material for MkDocs, featuring clickable sortable tables and full-text search across all 465 pages.
- **[Armored Core Wiki (GitHub Wiki)](https://github.com/Aftonstjarna/Armored-Core-Wiki/wiki)** — editable Markdown source wiki.

Key sections:

- **[Home](https://www.unofficial-armored-core.wiki/)** — overview and game index
- **[Armored Core (1997)](https://www.unofficial-armored-core.wiki/Armored-Core-1997/)** — series hub and quick facts
- **[Missions](https://www.unofficial-armored-core.wiki/AC1-Missions/)** — Raven Test and all 47 playable campaign missions sorted by play order
- **[Mission Route Tree](https://www.unofficial-armored-core.wiki/AC1-Mission-Route-Tree/)** — campaign flowchart, window progression, alignment split, and branch lockouts
- **[Parts](https://www.unofficial-armored-core.wiki/AC1-Parts/)** — all 138 obtainable parts across 11 categories with per-part subpages, stats, verbatim lore, acquisition, and Kaze viability
- **[Hidden Parts and Secrets](https://www.unofficial-armored-core.wiki/AC1-Hidden-Parts-and-Secrets/)** — all 11 hidden pickups, 3 clear rewards, 7 shop unlocks, and secret button combos
- **[Human Plus](https://www.unofficial-armored-core.wiki/AC1-Human-Plus/)** — debt reset trigger, enhancement levels, rename override, and *Struggler* toggle
- **[Progression and Endings](https://www.unofficial-armored-core.wiki/AC1-Progression-and-Endings/)** — 15 ranked Ravens, Murakumo vs. Chrome route split, completion math, Free Play, cutscenes, Versus mode, and 23 mail messages
- **[Ranked Ravens](https://www.unofficial-armored-core.wiki/AC1-Ranked-Ravens/)** — all 15 ranked Ravens with retail emblems, verbatim Nest bios, Official Data Book profiles and AC builds, per-Raven subpages, and all 10 player rank bios
- **[Unranked Ravens](https://www.unofficial-armored-core.wiki/AC1-Unranked-Ravens/)** — all 10 non-ranked and unmanned (CHAOS) campaign enemy AC units with Official Data Book profiles, verbatim dialogue, AP, combat profiles, and mission links
- **[World and Glossary](https://www.unofficial-armored-core.wiki/AC1-World-and-Glossary/)** — official *Armored Core Official Data Book* setting terminology (`用語解説`) with verbatim Japanese alongside English translations
- **[Localization Differences](https://www.unofficial-armored-core.wiki/AC1-Localization-Differences/)** — comparison of the 1997 English localization against Japan Rev 1 across tone rewrites, censorship, Raven/AC names, mission titles, briefings, and part descriptions
- **[Movement and Kaze](https://www.unofficial-armored-core.wiki/AC1-Movement-and-Kaze/)** — frame root-motion startup physics, 8-way launch speeds, and the Kaze (風) stagger-break glitch
- **[PC Port Guide](https://www.unofficial-armored-core.wiki/AC1-PC-Port-Guide/)** — `v0.7.0` setup, experimental ARM64/macOS/Android ports, `.slangp` shaders, MSAA, JP/PT-BR locale packs, controls (gamepad + KB & Mouse aim + native typing), settings, memory card import, custom music/cutscenes, experimental mod loader, LAN VS, cheats, and 44 offline achievements
- **[Modding Guide](https://www.unofficial-armored-core.wiki/AC1-Modding-Guide/)** — experimental mod loader reference for modders: `mod.json`, load order, layered overrides, custom parts and blade waves, Nest mail rewards, custom JSON missions, save sidecars, and [ac-psx-modding](https://github.com/Aftonstjarna/ac-psx-modding) authoring tools

Armored Core: Project Phantasma (1998):

- **[Project Phantasma (1998)](https://www.unofficial-armored-core.wiki/Armored-Core-Project-Phantasma/)** — hub, differences from AC1, and archive manifest
- **[ACPP Missions](https://www.unofficial-armored-core.wiki/ACPP-Missions/)** and **[Mission Route Tree](https://www.unofficial-armored-core.wiki/ACPP-Mission-Route-Tree/)** — all 17 campaign missions across 14 windows
- **[ACPP Parts](https://www.unofficial-armored-core.wiki/ACPP-Parts/)** — all 160 obtainable parts (`138` returning, `22` new, `21` AC1-import-only)
- **[ACPP Arena](https://www.unofficial-armored-core.wiki/ACPP-Arena/)** — all 49 AI opponents with extracted 64×64 emblems, builds, 9 reward parts, 13 stages, and 50 player rank bios
- **[ACPP Story Ravens](https://www.unofficial-armored-core.wiki/ACPP-Story-Ravens/)** — non-Arena story Ravens Sumika and Stinger with verbatim dialogue, mission appearances, and AP values
- **[ACPP Hidden Parts and Secrets](https://www.unofficial-armored-core.wiki/ACPP-Hidden-Parts-and-Secrets/)** — 0 field pickups, Arena rewards, 13 new shop parts, import-only H+/Overweight, button combos, and camo patterns
- **[ACPP Progression and Endings](https://www.unofficial-armored-core.wiki/ACPP-Progression-and-Endings/)** — completion math, Mission 6 branching, ending trigger, AC1 save import, and 14 mail messages
- **[ACPP PC Port Guide](https://www.unofficial-armored-core.wiki/ACPP-PC-Port-Guide/)** — Phase 1 status of the standalone `acpp` target (`armored-core-pp-pc`)

## How GitHub Pages Mirroring Works

The [Deploy GitHub Pages](.github/workflows/deploy-pages.yml) workflow runs automatically on every wiki edit (`gollum`), on pushes to `main`, or via manual dispatch. It checks out `Armored-Core-Wiki.wiki.git`, runs `scripts/prepare_docs.py` to rewrite wiki links and generate the navigation tree, builds the site with `mkdocs build --strict`, and attaches `tablesort.js` for client-side column sorting.

### Local Preview

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
python3 scripts/prepare_docs.py \
  --wiki-dir /path/to/Armored-Core-Wiki.wiki \
  --out-dir docs \
  --base-config mkdocs.base.yml \
  --out-config mkdocs.generated.yml
.venv/bin/mkdocs serve -f mkdocs.generated.yml
```
