# Layout exchange v1

See layouts/example.json. Synthetic bounds are arbitrary. Index x,z from zero at the minimum occupied corner after rotation. Use clockwise degrees from above. Heights in studs, dimensions in tiles, ore size in source units. Preserve nulls. Production exports must include patch, catalog SHA, currency strings, unlocks, instance-specific ports, evidence IDs and an explicit override for any uncertain route.

Tests for Claude

1. Example fits the rectangle and uses eight distinct tiles. Geometry alone must return unknown delivery. Reject declaring it verified.
2. Change b.x to 7. Its width 2 exceeds the eight-tile plot. Reject. Move it back and reduce available furnaces to zero. Reject stock.
3. Overlap two projected footprints. Count shared area once but defer collision legality to tested volume rules. Unknown support or untested ore sizes yield a warning.
4. Reverse the edge. Never inherit forward connectivity. A directed cycle without a reachable sale path cannot yield steady sale income.
5. Serialize and reload large cash amounts as decimal strings. Keep unknown limits distinct from zero. Invalidate affected predictions when patch or item behavior changes.
