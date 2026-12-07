# Lumo Proposal System · export kit v1.3

Every screen of the Lumo Proposal System design workshop, rendered at 2x, plus the system source the proposal engine draws from. Exported 7 December 2026 from the design canvas, which stays the source of truth.

- Design canvas (public link): https://claude.ai/artifact/AqF6UbsNextjTmhxCVzXHr
- Slide index and system spec: https://claude.ai/artifact/Lpfw1xJ9fQjQzpX7eqz5U9 (TBMC account, ask Sam for access)

## Start here

| You are | Open |
| --- | --- |
| Anyone, for a quick look | `00-overview/`: one PDF and one contact sheet per section |
| Designer (Jake) | `01` to `08` for every screen at full size, `10-assets/` for the photography and creatives |
| Sales and account managers | `00-overview/01-slide-library.pdf` and `02-co-brand.pdf` |
| Engineers | `11-system-source/` and `manifest.csv` |

## What is in it

| Folder | What | Files |
| --- | --- | --- |
| `00-overview` | A PDF and a contact sheet for each section | 18 |
| `01-slide-library` | All 37 slide types plus the schedule (A1) and one-pager (A2), in each style: `editorial`, `grid`, `signal` | 117 |
| `02-co-brand` | Sample decks for Air NZ, One NZ, Whittaker's and Z in their own skins, plus the lockups | 39 |
| `03-site-imagery` | HD composites of creative on Lumo sites, before and after, and the site audit | 5 |
| `04-foundations` | Type, colour, grounds and the layout rules, per style | 4 |
| `05-components` | The parts slides are built from, per style | 3 |
| `06-graph-engine` | Charts for time, rank, split, range, count, moments and proof | 6 |
| `07-diagram-kit` | Time, process, distance and the network map | 4 |
| `08-wiring` | Which brief pack field feeds each slide slot | 1 |
| `09-workshop-history` | How the look was decided, round by round | 45 |
| `10-assets` | Site composites, co-brand creative on site, and the creatives on their own | 69 |
| `11-system-source` | `tokens.json`, the engine's template code (`engine/`), the depth sets, the slide types and `brief_pack.schema.json` | 16 |

## Sizes and naming

- 16:9 slides are 3840 × 2160 px (1920 × 1080 at 2x). A4 pages (one-pager, formats) are 2480 × 3508 px.
- Slide library files are named by slide type number and job, for example `editorial/28-buys.png`. Numbers match the slide index (LPS v1.3).
- Co-brand files carry the style letter: `E` Editorial, `G` Grid, `S` Signal.
- `manifest.csv` lists every screen with its section and size.

## Rules for using it

- **Every figure is a sample.** Prices, reach and traffic numbers are illustrative until Lumo prices the schedule from Vault. Slides mark them with Sample or Confirm chips. Never quote them to a client.
- **The co-brand decks use real client brands as samples.** Keep them inside Lumo; don't send them to those clients.
- **Type is Geist and Geist Mono**, free under the SIL Open Font License from Vercel (vercel.com/font). Install them before opening any source file.
- **Change the look on the canvas, not in this kit.** The kit is an export; re-export after changes.

## How it was made

Each canvas board was rendered in Chromium at device scale 2 with the Geist fonts loaded, using the same harness as the canvas render checks. The site composites and creatives are the HD sources used on the canvas.
