# Nature & Fruit Color Palette Catalog

All 12 palettes are stored in [data/palettes.json](../data/palettes.json) with two complementary views:
- **`swatches`**: The original 4 sampled nature colors (`Skin / Flesh / Interior / Pit or Leaves`).
- **`tokens`**: WCAG-verified UI role tokens (`--bg`, `--surface`, `--ink`, `--muted`, `--accent`, `--accent-ink`, `--highlight`).

## 1. Fruit-Inspired UI Palettes

| ID | Name | Original 4 Swatches | UI Tokens (`bg` / `surface` / `ink` / `accent` / `highlight`) | Best For |
| :--- | :--- | :--- | :--- | :--- |
| `blueberry` | **Blueberry** | `#0E2463`, `#588DCF`, `#BDCCF9`, `#EEEFEA` | `#EEEFEA` / `#BDCCF9` / `#0E2463` / `#0E2463` / `#588DCF` | Portfolios, SaaS, scientific & data apps |
| `kiwi` | **Kiwi** | `#94DD08`, `#C2DD83`, `#FCEDCD`, `#795844` | `#FCEDCD` / `#C2DD83` / `#2E2118` / `#795844` / `#94DD08` | People/HR platforms, wellness, climate tech |
| `pomegranate` | **Pomegranate** | `#5C102D`, `#A9002D`, `#F6E6BE`, `#260514` | `#F6E6BE` / `#EAD5A5` / `#260514` / `#A9002D` / `#5C102D` | Editorial sites, arts, boutique journals |
| `mango` | **Mango** | `#F5A608`, `#D87104`, `#F9F2D7`, `#371A0B` | `#F9F2D7` / `#F2E4B8` / `#371A0B` / `#371A0B` / `#F5A608` | Food & beverage, craft brands, warm showcases |
| `dragonfruit` | **Dragonfruit** | `#C8FA20`, `#DA0175`, `#FCF8EC`, `#201D22` | `#FCF8EC` / `#F3ECE0` / `#201D22` / `#DA0175` / `#C8FA20` | Creative studios, campaigns, bold launches |
| `peach` | **Peach** | `#F14222`, `#F5A278`, `#FDF1E1`, `#3A231F` | `#FDF1E1` / `#F5A278` / `#3A231F` / `#C92E12` / `#F14222` | Consumer apps, creators, lifestyle sites |
| `passionfruit` | **Passionfruit** | `#471068`, `#F5BF20`, `#F7F5E0`, `#271209` | `#F7F5E0` / `#F5BF20` / `#271209` / `#471068` / `#F5BF20` | Product marketing, fintech, wellness |
| `lemon` | **Lemon** | `#FAE20B`, `#FDF0C6`, `#045E33`, `#6F4735` | `#FDF0C6` / `#EFE0AD` / `#033B20` / `#045E33` / `#FAE20B` | Outdoor gear, sustainability, botanical brands |
| `grape` | **Grape** | `#400157`, `#851FAF`, `#ECBDFC`, `#F1E8FD` | `#F1E8FD` / `#ECBDFC` / `#2C013D` / `#851FAF` / `#400157` | AI tools, sleek SaaS, hardware showcases |
| `strawberry` | **Strawberry** | `#BB0221`, `#F483A7`, `#FCF8ED`, `#244F1A` | `#FCF8ED` / `#F3EBDC` / `#1D2419` / `#BB0221` / `#F483A7` | Performance hardware, bold editorial |

## 2. Mineral & Botanical Palettes (Scientific & Academic)

| ID | Name | Original 4 Swatches | UI Tokens (`bg` / `surface` / `ink` / `accent` / `highlight`) | Best For |
| :--- | :--- | :--- | :--- | :--- |
| `azurite-quartz` | **Azurite & Quartz** | `#163056`, `#0F766E`, `#E6EEF4`, `#F8FAFC` | `#F8FAFC` / `#E6EEF4` / `#163056` / `#0F766E` / `#163056` | Chemistry/Pharma portfolios, AI/ML research |
| `eucalyptus-bark` | **Eucalyptus & Bark** | `#1E2A23`, `#2E6F5E`, `#DCE7E1`, `#F6F7F2` | `#F6F7F2` / `#DCE7E1` / `#1E2A23` / `#2E6F5E` / `#2E6F5E` | Materials science, environmental labs |

## Usage Notes for High-Chroma Fruit Accents

- **Bright hero sections (`kiwi`, `mango`, `lemon`, `dragonfruit`):** Place `--highlight` (`#94DD08`, `#F5A608`, `#FAE20B`, `#C8FA20`) as a section background and set text in `--ink` (`#2E2118`, `#371A0B`, `#033B20`, `#201D22`). Do not set white text on yellow or lime surfaces.
- **Peach vermilion:** The raw swatch `#F14222` works well for large display borders/illustrations; for readable button labels with `#FDF1E1` text, `tokens.accent` uses `#C92E12` (`4.85:1` contrast).
- **Dark-mode inversion:** Swap `--bg` and `--ink` (for example, `#0E2463` ground with `#EEEFEA` ink and `#588DCF` accent in `blueberry`, or `#201D22` ground with `#FCF8EC` ink and `#C8FA20` accent in `dragonfruit`).
