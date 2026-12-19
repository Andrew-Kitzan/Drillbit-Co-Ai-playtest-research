# 2026-12-18 Pacific - Phase 0

- W1 - [wiki revision](https://github.com/Andrew-Kitzan/Drillbit-Co-Wiki/tree/9b018d227e8f3c125675d34e3a93de8ae59cd053). Reviewed rendered GitHub data/items.json, wiki.js and root README, plus the [live wiki](https://andrew-kitzan.github.io/Drillbit-Co-Wiki/) update history, Crafting, MPA, Rebirth and Crates. Latest visible game notes v2.1.1. Live site deployment SHA not independently established. Price model labeled v2.1.0. Wiki source is documentation, not server code.
- R1 - [research main](https://github.com/Andrew-Kitzan/Drillbit-Co-Ai-playtest-research/tree/ad5ac81f1763b7169dd357eddae56097136b260b). One commit with only README.md and its title. No existing checkpoint to merge at inspection.
- G1 - [Roblox listing](https://www.roblox.com/games/119296091834097/Drillbit-and-Co). Confirms land and ore capacity as progression levers. Listing mentions a Cell Furnace benefit while W1 v2.0.0 describes removal of Cell Furnaces. Exclude from default options pending current entitlement evidence.
- Recovered opening from supplied truncated text and procedures from prior saved instructions. No exact 28-section source available. Reviewed prior topic summaries for gaps.
- Transcribed numerical fields, recipe graph and Life pool. Fixed transcription differences before packaging. The independent source checksum uses 32-bit rolling h = 31h + character code over pipe-joined field values within each type, null as empty. Covers IDs, sizes and nine stats by type. Batch exceptions checked separately. Recipe and roll rows checked for references, with sample arithmetic. Recheck raw values before making purchase decisions.

Results are DOCUMENTED or CALCULATED. Zero observed trials. No remote changes.

Migration update - Rebuilt AGENTS.md as a 28-section working edition. No gameplay authorization.

# 2026-12-18 Pacific - Official migration

- M1 - Inspected the existing workspace. It contained an empty local Git repository on main with no commits or remote and no project files beyond .git. Added origin for Andrew-Kitzan/Drillbit-Co-Ai-playtest-research and fetched main without changing the remote.
- M2 - Checked out origin/main at ad5ac81f1763b7169dd357eddae56097136b260b, preserving its initial README commit. Merged all 30 files from Drillbit-Ready.zip. Archive SHA-256 matched c49100f05d506c73f4c20df5e3fe33d28a2159d1899e98e89f42bbd154547121.
- M3 - Read all operating instructions and research files. AGENTS.md contains 28 numbered sections. No gameplay, Roblox launch, wiki checkout, wiki edit or account action was performed.
- M4 - Ran python simulations/check.py: PASS, including 55 source-column checks, 202 items, 16 recipes, 30 rolls, and model assertions. Ran python simulations/model.py successfully; outputs include Netrozite from scratch at 77,000 crystals and the documented odds, price and efficiency forecasts.
- M5 - Migration pushed to research main and confirmed at 513fe9daade9b08e69f8feb471de271be967ab4e.

- W2 - Read-only refresh of the current public sources. Wiki repository main is still at revision 9b018d227e8f3c125675d34e3a93de8ae59cd053, with the latest commit adding Dragon's Breath as Tier X to rebirth odds. Current data/items.json contains 202 items. Source structure still uses data/items.json, wiki.js, data/updates.js and static HTML/CSS; no wiki checkout or edits were made. The live GitHub Pages URL was not readable through the available web reader, so deployment state remains unverified.
- G2 - Read-only Roblox listing review: the game is described as a sandbox tycoon where cash buys better buildings, land and ore capacity, with mobile, PC and console support. The listing currently says there are no running experiences and lists Hard Hat Dropper, Builder's Club Upgrader and Hoarded Treasure Upgrader benefits. Treat listing claims as DOCUMENTED, not gameplay-verified.

# 2026-12-19 Pacific - Phase 1 preflight

- Fetched main and confirmed M5. Offline catalog and model checks passed again. No field observations collected.
- [Roblox Terms of Use, section 9.2(4)](https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use) restrict service access connected with AI use. Keep direct AI control and live observation paused. Use human-reported measurements for offline calculations. P01 remains pending.

## P01-T01

2026-12-19 Pacific, unknown patch, Life 1. Player controlled all inputs. OBSERVED from intermittent window views. No raw images published. Only the first visible state is known.

- Inventory (E) prompt: $0, 0c, $0/sec. Ore 2/50, then 4/50, then 2/50. Cause of loss unknown.
- Conveyors category, first Conveyor, placement prompt. Tooltip size (2, 2), speed 12. Q back, R rotate, Z undo, X redo. A blue guide spanned a gap.
- Next inventory prompt: belt connected, two opposing machines and paired +$75 labels at the red pad. HUD $300 and $150/sec, later $1.5K and $150/sec. Ore counts included 4/50 and 6/50. No controlled timing or item ID inspection.
- OWNER_CONFIRMED: two Coal Droppers feed one Basic Furnace. CALCULATED from W1: 2 × $75 × 1/s × 1 = $150/sec at full delivery, matching the HUD. Keep separate from F01 single Stone forecast.

## P01-T02

2026-12-19 Pacific, same tutorial, unknown patch. OBSERVED: first Upgraders entry Basic Upgrader, (4, 2), +$10, speed 12, $100 displayed placement price. At the prompt to place another, HUD read $170/sec. After the second, paired +$95 and $190/sec appeared. One-stage $85 is inferred. Both advance forecasts 2 × (75 + 10n) matched HUD (absolute error 0, 0% for n=1,2). No timed cash test or proof of unlimited stacking. Nominal marginal payback $100 / ($20/sec) = 5 s excluding downtime.

## P01-T03

2026-12-19 Pacific, same tutorial. Selective Upgrader tooltip (2, 2), speed 12, +$100, $0–$1K, shop $1.25K. Next observed paired +$275, HUD $550/sec. Placement actions between snapshots. One-Selective forecasts $390/s (retain both Basics) and $370/s (retain one) missed by +$160/s (29.1%) and +$180/s (32.7%) respectively. HYPOTHESIS after seeing result: two active Selectives and no Basic bonus give 2 × (75 + 200) = 550. Confirm counts and inventory changes.
