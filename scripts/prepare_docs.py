#!/usr/bin/env python3
"""Prepare MkDocs docs/ and navigation YAML from a GitHub Wiki checkout."""

import argparse
import re
import shutil
from pathlib import Path

SKIP_FILES = {"_Sidebar.md", "_Footer.md", "_Header.md"}
ALERT_TYPES = {"NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"}
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
PART_LINK_RE = re.compile(r"\|\s*\[([^\]]+)\]\((AC1-Part-[^)#\s]+)\)")
ACPP_PART_LINK_RE = re.compile(r"\|\s*\[([^\]]+)\]\((ACPP-Part-[^)#\s]+)\)")


def yaml_quote(text: str) -> str:
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def convert_github_alerts(text: str) -> str:
    lines = text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        m = re.match(r"^>\s*\[!([A-Z]+)\]\s*$", lines[i])
        if m and m.group(1) in ALERT_TYPES:
            kind = m.group(1).lower()
            out.append(f"!!! {kind}")
            i += 1
            body = []
            while i < len(lines) and lines[i].startswith(">"):
                content = re.sub(r"^>\s?", "", lines[i])
                body.append(f"    {content}" if content else "")
                i += 1
            if not body:
                out.append("    ")
            else:
                out.extend(body)
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def rewrite_wiki_links(text: str, page_map: dict[str, str]) -> str:
    def replace(match: re.Match) -> str:
        label, target = match.group(1), match.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return match.group(0)
        if "#" in target:
            stem, anchor = target.split("#", 1)
            suffix = f"#{anchor}"
        else:
            stem, suffix = target, ""
        if stem in page_map:
            return f"[{label}]({page_map[stem]}{suffix})"
        return match.group(0)

    return LINK_RE.sub(replace, text)


def parse_missions_from_sidebar(wiki_dir: Path, available: set[str]) -> list[tuple[str, str]]:
    sidebar = wiki_dir / "_Sidebar.md"
    missions = []
    if sidebar.exists():
        text = sidebar.read_text(encoding="utf-8")
        in_missions = False
        for line in text.splitlines():
            if line.strip().startswith("### "):
                in_missions = line.strip() == "### AC1 Missions"
                continue
            if in_missions:
                m = re.match(r"^-\s*\[([^\]]+)\]\((AC1-Mission-[^)#\s]+)\)", line.strip())
                if m and m.group(2) in available:
                    missions.append((m.group(1), m.group(2)))
    if not missions:
        for stem in sorted(s for s in available if s.startswith("AC1-Mission-")):
            missions.append((stem, stem))
    return missions


def parse_ravens_from_sidebar(wiki_dir: Path, available: set[str]) -> list[tuple[str, str]]:
    sidebar = wiki_dir / "_Sidebar.md"
    ravens = []
    if sidebar.exists():
        text = sidebar.read_text(encoding="utf-8")
        in_ravens = False
        for line in text.splitlines():
            if line.strip().startswith("### "):
                in_ravens = line.strip() == "### AC1 Ranked Ravens"
                continue
            if in_ravens:
                m = re.match(r"^-\s*\[([^\]]+)\]\((AC1-Raven-[^)#\s]+)\)", line.strip())
                if m and m.group(2) in available:
                    ravens.append((m.group(1), m.group(2)))
    if not ravens:
        for stem in sorted(s for s in available if s.startswith("AC1-Raven-")):
            ravens.append((stem, stem))
    return ravens


def parse_part_categories(
    wiki_dir: Path,
    available: set[str],
    filename: str = "AC1-Parts.md",
    link_re: re.Pattern = PART_LINK_RE,
) -> list[tuple[str, list[tuple[str, str]]]]:
    parts_md = wiki_dir / filename
    categories: list[tuple[str, list[tuple[str, str]]]] = []
    if not parts_md.exists():
        return categories
    current_name = None
    current_items: list[tuple[str, str]] = []
    for line in parts_md.read_text(encoding="utf-8").splitlines():
        hm = re.match(r"^##\s+(.+)$", line.strip())
        if hm:
            heading = hm.group(1).strip()
            if heading in ("Technical Data", "References", "See also"):
                if current_name and current_items:
                    categories.append((current_name, current_items))
                current_name = None
                current_items = []
                continue
            if current_name and current_items:
                categories.append((current_name, current_items))
            current_name = heading
            current_items = []
            continue
        if current_name and line.startswith("|"):
            pm = link_re.search(line)
            if pm and pm.group(2) in available:
                lbl = pm.group(1).strip().strip("`")
                current_items.append((lbl, pm.group(2)))
    if current_name and current_items:
        categories.append((current_name, current_items))
    return categories


def parse_section_links(
    wiki_dir: Path,
    available: set[str],
    section_heading: str,
    prefix: str,
) -> list[tuple[str, str]]:
    sidebar = wiki_dir / "_Sidebar.md"
    items: list[tuple[str, str]] = []
    if sidebar.exists():
        text = sidebar.read_text(encoding="utf-8")
        in_sec = False
        pat = re.compile(rf"^-\s*\[([^\]]+)\]\(({re.escape(prefix)}[^)#\s]+)\)")
        for line in text.splitlines():
            if line.strip().startswith("### "):
                in_sec = line.strip() == f"### {section_heading}"
                continue
            if in_sec:
                m = pat.match(line.strip())
                if m and m.group(2) in available:
                    items.append((m.group(1), m.group(2)))
    if not items:
        for stem in sorted(s for s in available if s.startswith(prefix)):
            items.append((stem, stem))
    return items


def build_nav_yaml(wiki_dir: Path, page_map: dict[str, str]) -> str:
    available = set(page_map.keys())
    used: set[str] = set()
    lines = ["nav:"]

    if "Home" in available:
        lines.append(f"  - Home: {page_map['Home']}")
        used.add("Home")

    ac1_guides = [
        ("Overview", "Armored-Core-1997"),
        ("Missions", "AC1-Missions"),
        ("Mission Route Tree", "AC1-Mission-Route-Tree"),
        ("Parts", "AC1-Parts"),
        ("Hidden Parts and Secrets", "AC1-Hidden-Parts-and-Secrets"),
        ("Human Plus", "AC1-Human-Plus"),
        ("Progression and Endings", "AC1-Progression-and-Endings"),
        ("Ranked Ravens", "AC1-Ranked-Ravens"),
        ("Unranked Ravens", "AC1-Unranked-Ravens"),
        ("World and Glossary", "AC1-World-and-Glossary"),
        ("Localization Differences", "AC1-Localization-Differences"),
        ("Movement and Kaze", "AC1-Movement-and-Kaze"),
        ("Combat and Mechanics", "AC1-Combat-and-Mechanics"),
        ("PC Port Guide", "AC1-PC-Port-Guide"),
        ("Modding Guide", "AC1-Modding-Guide"),
    ]
    present_guides = [(lbl, stem) for lbl, stem in ac1_guides if stem in available]
    if present_guides:
        lines.append("  - Armored Core (1997):")
        for lbl, stem in present_guides:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    missions = parse_missions_from_sidebar(wiki_dir, available)
    if missions:
        lines.append("  - AC1 Missions:")
        for lbl, stem in missions:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    part_cats = parse_part_categories(wiki_dir, available)
    if part_cats:
        lines.append("  - AC1 Parts:")
        for cat_name, items in part_cats:
            lines.append(f"      - {yaml_quote(cat_name)}:")
            for lbl, stem in items:
                lines.append(f"          - {yaml_quote(lbl)}: {page_map[stem]}")
                used.add(stem)

    ravens = parse_ravens_from_sidebar(wiki_dir, available)
    if ravens:
        lines.append("  - AC1 Ranked Ravens:")
        for lbl, stem in ravens:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    unranked_ravens = parse_section_links(wiki_dir, available, "AC1 Unranked Ravens", "AC1-Unranked-Raven-")
    if unranked_ravens:
        lines.append("  - AC1 Unranked Ravens:")
        for lbl, stem in unranked_ravens:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    acpp_guides = [
        ("Overview", "Armored-Core-Project-Phantasma"),
        ("Missions", "ACPP-Missions"),
        ("Mission Route Tree", "ACPP-Mission-Route-Tree"),
        ("Parts", "ACPP-Parts"),
        ("Arena", "ACPP-Arena"),
        ("Story Ravens", "ACPP-Story-Ravens"),
        ("Hidden Parts and Secrets", "ACPP-Hidden-Parts-and-Secrets"),
        ("Progression and Endings", "ACPP-Progression-and-Endings"),
        ("PC Port Guide", "ACPP-PC-Port-Guide"),
    ]
    present_acpp = [(lbl, stem) for lbl, stem in acpp_guides if stem in available]
    if present_acpp:
        lines.append('  - "Armored Core: Project Phantasma (1998)":')
        for lbl, stem in present_acpp:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    acpp_missions = parse_section_links(wiki_dir, available, "ACPP Missions", "ACPP-Mission-")
    if acpp_missions:
        lines.append("  - ACPP Missions:")
        for lbl, stem in acpp_missions:
            if stem in used:
                continue
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    acpp_part_cats = parse_part_categories(wiki_dir, available, "ACPP-Parts.md", ACPP_PART_LINK_RE)
    if acpp_part_cats:
        lines.append("  - ACPP Parts:")
        for cat_name, items in acpp_part_cats:
            lines.append(f"      - {yaml_quote(cat_name)}:")
            for lbl, stem in items:
                lines.append(f"          - {yaml_quote(lbl)}: {page_map[stem]}")
                used.add(stem)

    acpp_arena = parse_section_links(wiki_dir, available, "ACPP Arena", "ACPP-Arena-")
    if acpp_arena:
        lines.append("  - ACPP Arena:")
        for lbl, stem in acpp_arena:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    acpp_story_ravens = parse_section_links(wiki_dir, available, "ACPP Story Ravens", "ACPP-Story-Raven-")
    if acpp_story_ravens:
        lines.append("  - ACPP Story Ravens:")
        for lbl, stem in acpp_story_ravens:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    if "Research" in available:
        lines.append(f"  - Research: {page_map['Research']}")
        used.add("Research")

    extras = sorted(available - used)
    if extras:
        lines.append("  - Other Pages:")
        for stem in extras:
            lines.append(f"      - {yaml_quote(stem.replace('-', ' '))}: {page_map[stem]}")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wiki-dir", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--base-config", required=True, type=Path)
    parser.add_argument("--out-config", required=True, type=Path)
    parser.add_argument("--assets-dir", default=Path("site_assets"), type=Path)
    args = parser.parse_args()

    wiki_dir: Path = args.wiki_dir
    out_dir: Path = args.out_dir
    if not wiki_dir.is_dir():
        raise SystemExit(f"Wiki directory not found: {wiki_dir}")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for subdir in ("javascripts", "stylesheets", "images"):
        src = args.assets_dir / subdir
        if src.is_dir():
            shutil.copytree(src, out_dir / subdir)

    wiki_images = wiki_dir / "images"
    if wiki_images.is_dir():
        shutil.copytree(wiki_images, out_dir / "images", dirs_exist_ok=True)

    md_files = sorted(f for f in wiki_dir.glob("*.md") if f.name not in SKIP_FILES)
    page_map = {f.stem: ("index.md" if f.stem == "Home" else f.name) for f in md_files}

    for f in md_files:
        text = f.read_text(encoding="utf-8")
        text = convert_github_alerts(text)
        text = rewrite_wiki_links(text, page_map)
        (out_dir / page_map[f.stem]).write_text(text, encoding="utf-8")

    base_yml = args.base_config.read_text(encoding="utf-8").rstrip()
    nav_yml = build_nav_yaml(wiki_dir, page_map)
    args.out_config.write_text(f"{base_yml}\n\n{nav_yml}", encoding="utf-8")

    print(f"Prepared {len(md_files)} pages in {out_dir} and wrote {args.out_config}.")


if __name__ == "__main__":
    main()
