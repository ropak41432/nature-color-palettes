---
name: nature-color-palettes
description: >-
  Apply nature- and fruit-inspired 4-role UI color palettes (Blueberry, Kiwi,
  Pomegranate, Mango, Dragonfruit, Peach, Passionfruit, Lemon, Grape,
  Strawberry, Azurite & Quartz, Eucalyptus & Bark) with semantic CSS/Tailwind
  tokens and WCAG 2.1 contrast verification. Use whenever the user asks for
  nature-inspired colors, organic/fruit color combinations, cohesive 4-color
  UI themes, Tailwind/CSS palette tokens, or wants to style a portfolio,
  landing page, or web app without generic defaults.
---

# Nature Color Palettes

Use nature-derived 4-role color systems to give websites, portfolios, and web apps distinctive figure-ground contrast and balanced colour proportions.

## Why 4-Role Nature Palettes Work

Natural specimens (fruit, minerals, botanicals) already solve visual hierarchy through four consistent roles:

1. **Ground (`--bg`):** Calm, warm or cool off-white interior (`Core / Pith / Quartz`) covering 70–90% of the canvas.
2. **Surface (`--surface`):** One tonal step from the ground (`Bloom / Pistachio / Feldspar`) for cards, panels, and input fills.
3. **Ink (`--ink`, `--muted`):** Deep organic anchor (`Pit / Seeds / Deep Rind / Azurite`) for readable typography, never pure `#000000` unless the palette calls for stark contrast.
4. **Accent & Highlight (`--accent`, `--accent-ink`, `--highlight`):** Saturated signature color (`Skin / Flesh / Mineral`) reserved for primary CTAs, active states, or bold hero bands (<5% of a light screen).

## Workflow

1. **Pick a palette** matching the project tone from [the palette catalog](./references/palettes.md) or [data/palettes.json](./data/palettes.json):
   - *Editorial, scientific, or SaaS portfolios:* `blueberry`, `azurite-quartz`, `eucalyptus-bark`, `pomegranate`, `lemon`
   - *Bold creative, consumer, or campaign launches:* `dragonfruit`, `passionfruit`, `grape`, `strawberry`
   - *Warm hospitality, craft, or friendly product UI:* `mango`, `peach`, `kiwi`
2. **Export ready-to-use tokens** with [scripts/check_contrast.py](./scripts/check_contrast.py):
   - CSS variables: `python scripts/check_contrast.py --id blueberry --format css`
   - Tailwind v4 `@theme`: `python scripts/check_contrast.py --id blueberry --format tailwind`
3. **Verify WCAG 2.1 contrast** before shipping any custom overrides:
   - Run `python scripts/check_contrast.py` (checks all palettes; exit code `0` means every text pair >= `4.5:1` and UI accent >= `3.0:1`).
4. **Apply proportion discipline:**
   - Never put white text on bright fruit highlights (`#94DD08`, `#F5A608`, `#FAE20B`, `#C8FA20`); always pair them with the palette's dark `--ink` (`>= 7:1` contrast).
   - Use `--highlight` as a full-bleed hero band or badge fill with `--ink` text, while keeping `--accent` + `--accent-ink` for interactive buttons and links.
   - Do not invent extra intermediate greys; use `--muted` for secondary text and `--surface` for subtle panels.
