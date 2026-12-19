# Claude handoff • 2026-12-18

All entries pending review. Source W1 and revision links are in SESSION_LOG.md. Wiki v2.1.1 context, price curve v2.1.0. No website edits made.

## Verified wiki proposals

None. Append tested plot tiers incrementally with patch, screenshot reference, procedure, before/after values and uncertainty.

## Open research questions

**Q-R01 • High • CALCULATED • wiki.js Rebirth odds**  
The calculator shows reciprocal expected copies per roll set. With Life 1 and two independent slots, Plasma appears with probability 5/9. Reciprocal expected copies is 1.5 rebirths per copy if every copy is kept. Mean wait for at least one appearance is 1.8 rebirths at fixed odds. Confirm choice versus award rules, slot count and duplicates before revising labels. Reproduce with model.odds and record the offer and inventory delta. Suggested labels are “Chance offered at least once” and “Expected copies if all rolls are kept.”

**Q-R02 • High • CALCULATED • wiki.js rebirthPrice**  
Compare Life 25 and 26 in the calculator, 1.76e21 versus 5.10e22 (about 29×). Obtain matching live quotes. Preserve the discontinuity unless contradicted. Check 700 and 1001 separately.

**Q-P01 • High • UNKNOWN • plot and cap**  
v2.1.1 mentions a $10Oc expansion and HUD capacity. No complete tier table established in this review. Follow P01/P02 in mechanics/FIELD_GUIDE.md. Publish only observed tier rows and label unknown maxima.

## Website tool recommendations

**T01 • High • CALCULATED • Crafting / data/items.json**  
Display direct cost and recursive cost after unreserved stock. Fixture in progression/DECISIONS.md gives 15,000 direct and 77,000 total for Netrozite. Test one owned Goliath for 68,300. Verify consumption and output quantity first.

**T02 • High • HYPOTHESIS • layout planner / MPA**  
Use separate placement, passage, trigger and delivery indicators. Keep unsupported edges unknown. Show full routing area next to item-only MPA. Reproduce with layouts/example.json and F01/F02. Only promote a path after full flow evidence.

For new entries include stable ID, date, patch, priority, evidence status, page/path, gap, proposed wording/table, evidence, reproduction, calculations, implementation notes, uncertainty and review state. Require Andrew or Claude confirmation to close.

## Current source refresh

**W2 â€¢ 2026-12-18 â€¢ DOCUMENTED â€¢ wiki source revision 9b018d227e8f3c125675d34e3a93de8ae59cd053**

The public wiki source remains structured around `data/items.json`, `wiki.js`, `data/updates.js` and static HTML/CSS. The current `data/items.json` still contains 202 items. The latest source commit adds Dragon's Breath as Tier X to rebirth odds. No wiki edit is proposed from this refresh; verify the live deployment separately because the available web reader could not load the GitHub Pages URL.

### T03 — Replacement preview | High | Pending review

2026-12-19, patch unknown, layout planner. [P01-T03](SESSION_LOG.md#p01-t03) and [player confirmation](ANDREW_ANSWERS.md): placing Selectives over Basics sold the Basics during onboarding (OWNER_CONFIRMED). Show displaced items, disposition, price and sale proceeds before applying an edit. Net cash cost = purchase price minus proceeds. Leave net cost unknown if proceeds are unknown. Never add sold units to inventory. Check a replacement preview with production paused if permitted. Free-roam behavior and other item types remain unknown.
