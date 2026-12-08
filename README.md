# Nature Color Palettes

A reusable AI agent skill (`SKILL.md`) and WCAG-verified color token library built from **nature- and fruit-inspired 4-color combinations** (`Skin / Flesh / Interior / Pit or Leaves`) plus scientific mineral/botanical palettes.

## What's Inside

- `SKILL.md` — Instructions for AI coding agents (Antigravity, Claude Code, Cursor, Codex, etc.) to pick, apply, and contrast-check 4-role nature palettes.
- `data/palettes.json` — 12 structured palettes (10 fruit palettes + 2 scientific/botanical palettes) with both original swatches and WCAG AA-verified UI tokens (`bg`, `surface`, `ink`, `muted`, `accent`, `accent_ink`, `highlight`).
- `references/palettes.md` — Quick reference catalog and bright-accent usage guidance.
- `scripts/check_contrast.py` — Zero-dependency Python script to validate WCAG 2.1 contrast ratios and export CSS variables or Tailwind v4 `@theme` blocks.

## Palettes Included

- **Fruit Palettes:** Blueberry, Kiwi, Pomegranate, Mango, Dragonfruit, Peach, Passionfruit, Lemon, Grape, Strawberry
- **Scientific & Botanical Palettes:** Azurite & Quartz, Eucalyptus & Bark

## Installation

### Antigravity (Global Skill)
Copy this folder into your global skills directory:
```text
~/.gemini/config/skills/nature-color-palettes/
```

### Project-Local (Antigravity / Claude Code / Agent Skills)
Copy into your repository's `.agents/skills/nature-color-palettes/` or `.claude/skills/nature-color-palettes/` folder.

## CLI Usage

Verify WCAG 2.1 contrast ratios across all palettes:
```bash
python scripts/check_contrast.py
```

Export CSS custom properties for a palette:
```bash
python scripts/check_contrast.py --id blueberry --format css
```

Export Tailwind v4 `@theme` tokens:
```bash
python scripts/check_contrast.py --id azurite-quartz --format tailwind
```

## License

MIT License — see [LICENSE](LICENSE).
