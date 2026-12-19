# Drillbit-Co-Ai-playtest-research

Phase 0 • December 18, 2026 • wiki snapshot v2.1.1 • no gameplay data yet

Read AGENTS.md and CURRENT_STATE.md first. Run these from the research root with Python 3.11+ and no additional dependencies.

    python simulations/check.py
    python simulations/model.py

On Windows, py -3 can replace python. The first command compares 55 category/field checksums with the reviewed wiki snapshot and exercises the calculations. The second prints forecast examples. These scripts never operate Roblox.

## Data dictionary

All three database CSVs are DOCUMENTED extracts tied to source W1 in SESSION_LOG.md. Match by icon filename stem, preserving wiki spelling. Import numeric columns as text first. Keep unknowns empty. A missing limit must never be treated as unlimited.

- items.csv covers all 202 IDs. Size is the two tooltip dimensions in tiles. Orientation and actual clearance need measurement. Cash per ore is before modifiers. Interval is seconds per batch. Batch assumes one unless a multi-drop label specifies two. Ore size is the wiki scalar with physical units unresolved. Speed is studs per second. Multi is a factor, additive and bounds are cash, max uses is the documented upgrade count. Zero speed differs from missing speed. Conditional text, special effects, costs and ownership are outside this numeric extract.
- recipes.csv records one output per row, crystal cost and space-separated quantity:ID pairs. rolls.csv records the earliest current Life and tier per item in the wiki calculator.
- mechanics and progression explain calculations. experiments holds blank field forms. layouts holds a synthetic example. optimization and tool_design define evaluation and validation. Only reviewed evidence belongs in evidence. Archive superseded snapshots with their source revisions.
- For a new wiki revision, compare the changed items, recipes, tier list, prices, update notes and field definitions first. Regenerate checksums from the independently reviewed source in source order, never from the research copy to make tests pass. Retain old results by patch.

## Transfer

This package contains research-root files only. Compare the latest main against the last inspected SHA in SESSION_LOG.md. If the only file is still the title-only README, merge this expanded README and add the new files. Otherwise review differences individually. Never unpack blindly over a working tree. Use a clean clone, confirm the owner and origin, run the checks, inspect the staged diff and file list, then commit and push main. Verify the remote SHA. Keep the ZIP and all private data outside the checkout.
