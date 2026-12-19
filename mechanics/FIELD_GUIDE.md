# Measuring a complete ore path

## P01 and P02

Take a top-down view before buying anything. Note compass reference or fixed landmark, HUD cap, Life, balances, visible plot bounds, build grid and next offers. Use the preview of a known 1×1 Quarter Conveyor if available. Check the last valid and first invalid placement at each edge. Cross-check with a known 2×2 footprint and count grid steps independently. Note any holes, reserved tiles or forced tutorial placement. Record the first usable corner as origin, +x right and +z away in that view, +y up. Use tiles horizontally, studs vertically. Document camera reference and measurement error. If a purchase would erase the only baseline, pause.

Before and after ONE approved change, capture both upgrade menus, HUD, anchor tile and placed-item offsets. Compute usable area by counting buildable cells, delta area by subtraction, paid cost from controlled balance changes, and cumulative cost per currency. Divide price by added area or cap only for positive deltas. Preserve exact labels even when rounded. Track expansion direction, origin shift, prerequisites and confirmation of maximum. Repeat checks after an authorized rebirth. A greyed-out button alone cannot establish a maximum.

## F01 through F03

Record patch, server class, visible modifiers, build orientation, Life, inventory variant and frame rate. Disable unrelated sources where permitted. Recheck dropper pause after every rejoin. Use the placement hitbox setting and beams as guides. A rendered beam does not establish contact.

1. Establish the shortest feasible Stone Dropper → Basic Furnace route. Record every adapter. Observe 10 isolated ores if possible, then three 60-second settled windows. Log starting and ending in-flight counts. Drain the line for cohort tracking and exclude other payouts. Reject obscured windows with reasons.
2. Add Basic Upgrader, hold the source and destination constant and repeat. Return to control to detect drift. Record clipping, bounced ore, misses, trigger value and received cash separately. If no intermediate value is visible, use a matched furnace comparison and label inference.
3. For each device measure grid envelope, blocking volume, support, free opening, trigger and ports separately. At zero rotation define forward along local +z. Record all legal rotations. Sweep lateral offset one allowed step at a time, both directions and elevations where possible. Include reverse, side and edge passes. Rotate the entire route to distinguish device asymmetry from world direction.
4. Probe documented ore sizes 0.6, 0.8, 0.9, 1, 1.2, 1.4, 1.5, 1.6, 1.8, 2 and 2.2 as available. Match shape, velocity, batch, effect and orientation. Test identical nominal size from different sources. Do not infer all smaller sizes fit. Record nearest tested bounds. Compare centered, uncentered and jammed flow.
5. For a binary reliability claim log numerator and denominator. Zero failures in 30 independent trials still permits roughly 9.5% failure at a one-sided 95% bound, from 1 − 0.05^(1/30). Clustered drops are not independent. Report window variation and repeat on a separate session before VERIFIED. Never verify untested orientations.

## C01 and E01

Using a reversible low-value route, approach cap gradually. Record attempted versus actual emissions, oldest ore survival, counter delay and first spawn after clearing one slot. Compare a two-ore batch with exactly one free slot. Repeat with a clone source when available. Separate disappearance from furnace payout and from finite lifetime.

Use known values just below, equal to and above a threshold. For Selective Upgrader test $1,000 exactly before and after adding $10. For Overdrive compare no predecessor, a successful additive, a multiplier, a failed conditional and a capped duplicate. Check whether the last successful effect or last physical contact is copied. Compare identical coordinates with reversed placement order and with spaced beams. For timed Fire, vary travel time around four seconds and compare immune ore. Preserve negative results.
