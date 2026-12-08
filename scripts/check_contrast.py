#!/usr/bin/env python3
"""
Validate WCAG 2.1 contrast ratios and export CSS/Tailwind tokens for nature-color-palettes.
"""

import argparse
import json
import os
import sys


def hex_to_rgb(hex_str: str):
    h = hex_str.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Invalid hex color: {hex_str}")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    def channel(c):
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast_ratio(hex1: str, hex2: str) -> float:
    l1 = relative_luminance(hex_to_rgb(hex1))
    l2 = relative_luminance(hex_to_rgb(hex2))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def load_palettes():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(base, "data", "palettes.json"), "r", encoding="utf-8") as f:
        return json.load(f)["palettes"]


def check_palette(p):
    t = p["tokens"]
    checks = [
        ("ink on bg (body >= 4.5)", t["ink"], t["bg"], 4.5),
        ("muted on bg (secondary >= 4.5)", t["muted"], t["bg"], 4.5),
        ("ink on surface (card >= 4.5)", t["ink"], t["surface"], 4.5),
        ("accent_ink on accent (button >= 4.5)", t["accent_ink"], t["accent"], 4.5),
        ("accent on bg (UI >= 3.0)", t["accent"], t["bg"], 3.0),
    ]
    all_ok = True
    rows = []
    for label, fg, bg, req in checks:
        ratio = contrast_ratio(fg, bg)
        ok = ratio >= req
        if not ok:
            all_ok = False
        rows.append((label, fg, bg, ratio, req, ok))
    return all_ok, rows


def emit_css(p):
    t = p["tokens"]
    lines = [
        f"/* {p['name']} ({p['id']}) - Nature Color Palettes */",
        ":root {",
        f"  --bg: {t['bg']};",
        f"  --surface: {t['surface']};",
        f"  --ink: {t['ink']};",
        f"  --muted: {t['muted']};",
        f"  --accent: {t['accent']};",
        f"  --accent-ink: {t['accent_ink']};",
        f"  --highlight: {t['highlight']};",
        "}",
    ]
    return "\n".join(lines)


def emit_tailwind(p):
    t = p["tokens"]
    lines = [
        f"/* {p['name']} ({p['id']}) - Tailwind v4 @theme */",
        "@theme {",
        f"  --color-bg: {t['bg']};",
        f"  --color-surface: {t['surface']};",
        f"  --color-ink: {t['ink']};",
        f"  --color-muted: {t['muted']};",
        f"  --color-accent: {t['accent']};",
        f"  --color-accent-ink: {t['accent_ink']};",
        f"  --color-highlight: {t['highlight']};",
        "}",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Inspect and verify nature-color-palettes.")
    parser.add_argument("--id", help="Palette id to export or check (omit to check all).")
    parser.add_argument("--format", choices=["check", "css", "tailwind", "json"], default="check")
    args = parser.parse_args()

    palettes = load_palettes()
    if args.id:
        matches = [p for p in palettes if p["id"] == args.id.lower()]
        if not matches:
            print(f"Palette '{args.id}' not found. Available: {[p['id'] for p in palettes]}", file=sys.stderr)
            sys.exit(2)
        palettes = matches

    if args.format == "css":
        print("\n\n".join(emit_css(p) for p in palettes))
        return
    if args.format == "tailwind":
        print("\n\n".join(emit_tailwind(p) for p in palettes))
        return
    if args.format == "json":
        print(json.dumps(palettes, indent=2))
        return

    failures = 0
    for p in palettes:
        ok, rows = check_palette(p)
        status = "PASS" if ok else "WARN"
        print(f"[{status}] {p['name']} ({p['id']})")
        for label, fg, bg, ratio, req, passed in rows:
            mark = "OK" if passed else "FAIL"
            print(f"  {mark:4s} {ratio:5.2f}:1 (req {req:.1f}:1) | {label}: {fg} on {bg}")
        if not ok:
            failures += 1
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
