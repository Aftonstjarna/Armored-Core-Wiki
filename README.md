# Armored Core Wiki

Hub repository for the **Armored Core** player reference wiki — missions, parts, hidden parts, Human Plus mechanics, rankings, endings, movement and Kaze physics, secret button combos, and PC port guides verified directly against retail *Armored Core* disc assets (`SCUS-94182`) and decompiled source code.

> [!NOTE]
> Wiki pages and reference tables were compiled and verified directly against retail *Armored Core* game files and port source code with AI assistance.

## Browse the Wiki

- **[Armored Core Wiki (GitHub Pages)](https://aftonstjarna.github.io/Armored-Core-Wiki/)** — public site built with Material for MkDocs, featuring clickable sortable tables and full-text search across all 196 pages.
- **[Armored Core Wiki (GitHub Wiki)](https://github.com/Aftonstjarna/Armored-Core-Wiki/wiki)** — editable Markdown source wiki.

Key sections:

- **[Home](https://aftonstjarna.github.io/Armored-Core-Wiki/)** — overview and game index
- **[Armored Core (1997)](https://aftonstjarna.github.io/Armored-Core-Wiki/Armored-Core-1997/)** — series hub and quick facts
- **[Missions](https://aftonstjarna.github.io/Armored-Core-Wiki/AC1-Missions/)** — Raven Test and all 47 playable campaign missions sorted by play order
- **[Parts](https://aftonstjarna.github.io/Armored-Core-Wiki/AC1-Parts/)** — all 138 obtainable parts across 11 categories with per-part subpages, stats, verbatim lore, acquisition, and Kaze viability
- **[Hidden Parts and Secrets](https://aftonstjarna.github.io/Armored-Core-Wiki/AC1-Hidden-Parts-and-Secrets/)** — all 11 hidden pickups, 3 clear rewards, 7 shop unlocks, and secret button combos
- **[Human Plus](https://aftonstjarna.github.io/Armored-Core-Wiki/AC1-Human-Plus/)** — debt reset trigger, enhancement levels, rename override, and *Struggler* toggle
- **[Progression and Endings](https://aftonstjarna.github.io/Armored-Core-Wiki/AC1-Progression-and-Endings/)** — 15 ranked Ravens, Murakumo vs. Chrome route split, completion math, Free Play, cutscenes, and Versus mode
- **[Movement and Kaze](https://aftonstjarna.github.io/Armored-Core-Wiki/AC1-Movement-and-Kaze/)** — frame root-motion startup physics, 8-way launch speeds, and the Kaze (風) stagger-break glitch
- **[PC Port Guide](https://aftonstjarna.github.io/Armored-Core-Wiki/AC1-PC-Port-Guide/)** — setup, controls, settings, memory card import, custom music/cutscenes, LAN VS, cheats, and 27 offline achievements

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
