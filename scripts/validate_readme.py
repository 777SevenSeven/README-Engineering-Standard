#!/usr/bin/env python3
"""README Engineering Standard — automated structural validator.

Checks quantifiable rules from the standard. Editorial quality still
requires human/agent semantic review.

Usage:
    python validate_readme.py [path/to/README.md] [--json]

Exit code 0 = no errors, 1 = errors found.
"""

import json
import re
import sys
from pathlib import Path

LIMITS = {
    "h1_max": 1,
    "h1_min": 1,
    "sections_ideal_max": 12,      # hard editorial ceiling for main sections (H2)
    "heading_levels_max": 3,       # H1..H{n}
    "images_max": 8,               # generous ceiling; ideal is 1-2
    "gifs_max": 3,
    "videos_max": 3,               # linked thumbnails count
    "links_max": 40,               # generous ceiling; ideal 5-12
    "badges_max": 10,              # generous; ideal 3-5
    "tables_max": 8,
}

HEADING_RE = re.compile(r"^(#{1,6})\s+", re.MULTILINE)
IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)[^)]*\)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)[^)]*\)")
BADGE_RE = re.compile(r"img\.shields\.io|shields\.io/badge|badge/[^)]*\.svg")
VIDEO_RE = re.compile(r"youtube\.com/watch|youtu\.be/|vimeo\.com/", re.I)


def analyze(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")

    headings = HEADING_RE.findall(text)
    levels = sorted({len(h) for h in headings})
    h1 = levels.count(1) if 1 in levels else 0
    h2 = sum(1 for h in headings if len(h) == 2)

    images = IMG_RE.findall(text)
    gifs = [i for i in images if i.lower().endswith((".gif", ".webp")) or "gif" in i.lower()]
    links = [l for l in LINK_RE.findall(text) if not l.startswith(("#", "mailto:"))]
    badges = len(BADGE_RE.findall(text))
    tables = len(re.findall(r"^\|.+\|\s*$", text, re.MULTILINE)) // 3  # rough: header+sep+rows /3
    videos = len(VIDEO_RE.findall(text))

    # images without alt text
    no_alt = len(re.findall(r"!\[\s*\]\(", text))
    # empty alt but present brackets are okay only if truly decorative; flag empty
    empty_alt = len(re.findall(r"!\[\]\(", text))

    issues, warnings = [], []

    if h1 > LIMITS["h1_max"]:
        issues.append(f"H1 count is {h1} (max {LIMITS['h1_max']})")
    if h1 == 0:
        issues.append("No H1 found")
    if h2 > LIMITS["sections_ideal_max"]:
        warnings.append(f"H2 sections: {h2} (ideal <= {LIMITS['sections_ideal_max']})")
    if levels and max(levels) > LIMITS["heading_levels_max"] + 1:
        warnings.append(f"Heading depth reaches H{max(levels)} (ideal <= H{LIMITS['heading_levels_max']+1})")

    # skipped heading levels
    present = set(levels)
    for a, b in zip(sorted(present), sorted(present)[1:]):
        if b - a > 1:
            issues.append(f"Skipped heading level: H{a} -> H{b}")

    if len(images) > LIMITS["images_max"]:
        warnings.append(f"Images: {len(images)} (ideal 1-2, ceiling ~{LIMITS['images_max']})")
    if len(gifs) > LIMITS["gifs_max"]:
        warnings.append(f"GIFs: {len(gifs)} (ideal <=1)")
    if videos > LIMITS["videos_max"]:
        warnings.append(f"Video links: {videos} (ideal 1-2)")
    if len(links) > LIMITS["links_max"]:
        warnings.append(f"External/doc links: {len(links)} (ideal 5-12)")
    if badges > LIMITS["badges_max"]:
        warnings.append(f"Badges detected: ~{badges} (ideal 3-5)")
    if no_alt + empty_alt > 0:
        warnings.append(f"Images with empty/missing alt text: {no_alt + empty_alt}")

    # local image/link path existence
    missing = []
    base = path.parent
    for m in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)[^)]*\)", text):
        target = m.group(1).split("#")[0]
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if target and not (base / target).exists():
            missing.append(target)
    if missing:
        issues.append(f"Missing local files referenced: {missing[:10]}")

    return {
        "file": str(path),
        "counts": {
            "h1": h1, "h2_sections": h2, "heading_levels": levels,
            "images": len(images), "gifs": len(gifs), "links": len(links),
            "badges_approx": badges, "video_links": videos,
        },
        "issues": issues,
        "warnings": warnings,
    }


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    target = Path(args[0]) if args else Path("README.md")
    if not target.exists():
        print(f"File not found: {target}", file=sys.stderr)
        return 1

    result = analyze(target)
    if "--json" in sys.argv:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"README structural report: {result['file']}")
        print(json.dumps(result["counts"], indent=2))
        for w in result["warnings"]:
            print(f"  WARN  {w}")
        for i in result["issues"]:
            print(f"  ERROR {i}")
        if not result["issues"] and not result["warnings"]:
            print("  OK    No structural issues found.")
        print("\nNote: this checks structure only. Editorial quality requires semantic review.")
    return 1 if result["issues"] else 0


if __name__ == "__main__":
    sys.exit(main())
