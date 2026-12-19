# Forecasts from W1 • no live validation

## Rebirth

Use current Life. Lives 1–7 cost 25K, 25M, 50B, 100T, 25 quadrillion, 25 quintillion and 250 quintillion cash. Lives 8–25 interpolate with (Life − 6)/22 from 2.5e20 toward 2e21. The curve switches at 26 to normalized logistic interpolation in log price through 700, then geometric growth through 1001 and a 1e51 plateau. See simulations/model.py for coefficients and three-significant-digit rounding. Decimal arithmetic may differ from JavaScript at rounding boundaries. Capture the quoted and charged price separately. W1 describes a 20-second cooldown and seeded rolls. Verify timer start and whether the roll uses departing Life.

Weights per eligible item in tiers I, II, III, IV and X are proportional to 8, 7, 6, 5 and 4. Divide by the sum over eligible items. Life 1 has three equal possibilities. At Life 4 two more tier I and one tier II enter, reducing Plasma Upgrader from 1/3 to 8/47 per roll. At Life 75 Electric Overdrive enters, Alien Invasion at 100 and Dragon's Breath at 500. Distinguish eligibility from actual award. Do not use repeated rejoins as independent observations.

Log each offered set including duplicates, slots, choices and final inventory delta. If slots are independent with replacement, chance of seeing a specific item at least once is 1−(1−p)^s. Only if all copies are kept is expected copies per rebirth s×p. For choosing one, estimate actual picks conditional on offers and goal. Recompute as Life advances. Do not convert fixed odds into guaranteed time.

## Crafting and decisions

Netrozite requires four each of Prismakunzite, Necrocrystal and Painite Goliath. Assuming one output per craft and consumed ingredients, cost from zero is 15,000 + 4 × (2,000 + 4,800 + 8,700) = 77,000 crystals. Leaf demand is 12 each of Prismatic Enhancer, Kunzite Dropper, Necrotite Dropper and Firecrystal Dropper plus 20 Painite Droppers. Owning one unreserved Goliath saves 8,700 crystals and five Painite Droppers. Plasma Overdrive instead requires 25 Electric Overdrives, 20 Plasma Upgraders and seven Alien Invasions plus 25,000 crystals. Its earliest ingredient threshold via the documented rebirth pool is Life 100.

Keep equipped or reserved items out of spendable inventory. Compare choosing an ingredient with the alternative income boost using time saved to the next cash goal, replacement time and loss of current throughput. If the boost saves 90 seconds and the ingredient avoids 120 seconds of separate farming, ingredient wins by 30 seconds under equal weighting. If farming overlaps cash accumulation, recompute elapsed time using the longer parallel task. This example is synthetic. Default to showing both options when unknowns reverse the ranking.

W1 Crates lists Basic at 30 crystals and Unreal at 60, with Magnificent from rebirth at 5%. Tier percentages do not specify individual item odds. Never infer uniform item selection. Track event, legacy, private-server and paid access separately. No purchases are authorized by these calculations.
