# CleverHand decks

Three slide decks in [Marp](https://marp.app) Markdown, on the aightech brand
(`~/dev/aightech-brand/BRAND.md`): keywords and short sentences, one idea per slide.

| Deck | For | Slides |
|---|---|--:|
| [`overview.md`](overview.md) | anyone: what CleverHand is, what it does, where it stands | 13 |
| [`technical.md`](technical.md) | engineers: bus, enumeration, boards, v3, firmware, host, limits | 22 |
| [`business.md`](business.md) | partners and funders: buyer, market gap, offer, risks, path to first sale | 12 |

## Build

```sh
./build.sh            # <deck>.html + dist/<deck>.pdf, dark "Bench" theme
./build.sh --light    # also dist/<deck>-light.pdf, light "Datasheet" theme for projectors and print
./build.sh --assets   # first regenerate theme assets, KiCad renders and images
```

Needs node (npx fetches `@marp-team/marp-cli`) and a Chromium for PDF. `--assets` also needs
`kicad-cli` (KiCad 10), python3 with Pillow and numpy, the brand repo at `~/dev/aightech-brand`,
and the submodules checked out. Outputs are git-ignored.

Live preview in VS Code: install the Marp extension and add to the workspace settings
`"markdown.marp.themes": ["./docs/decks/theme/cleverhand.css"]` and
`"markdown.marp.enableHtml": true`.

## Layout

| Path | What |
|---|---|
| `theme/cleverhand.css` | Marp theme: brand tokens, 1920 × 1080 grid, cover / divider / statement classes |
| `theme/cleverhand-light.css` | light variant, imports the theme and swaps the tokens |
| `theme/assets/` | graticule, EMG bursts, CleverHand marks (`scripts/make_assets.py`) |
| `img/kicad/` | 3D renders and brand-coloured copper plots of the boards (`scripts/render_boards.sh`) |
| `img/render/` | Blender renders, panel photo, scope captures, GUI screenshot (`scripts/prep_images.py`) |
| `scripts/make_chain_svg.py` | the chain diagram, printed as inline SVG to paste into a slide |

## Writing slides

- One Archivo headline per slide, sentence case. Title first, then at most five short lines.
- Values in backticks with units and a space: `` `24-bit` ``, `` `4 kHz` ``, `` `t_sel ≥ 1 µs` ``.
- Spec chips instead of badges: `<span class="chip s">ADS1298 · 8 ch · 24-bit</span>`
  (`s` = Signal for EMG, `c` = Copper, none = neutral). Keep a chip row on one line.
- Blocks: `<div class="cols">` (add `c3` or `w2`), `<div class="panel">`, `<div class="stats">`,
  `<p class="cap">` for captions, `######` for a mono eyebrow.
- Slide classes: `<!-- _class: cover -->`, `divider`, `statement`.
- Renders on the side: `![bg right:36% 72%](img/...)`; give a size so they clear the footer.
- State the limits. No banned words (BRAND.md §7). Numbers come from the repos; open items
  say "to measure" or "to set", never a guess.
