# diagnostics.py

Source: [src/auction_sim/diagnostics.py](../src/auction_sim/diagnostics.py)

## z_score

Calculates the z-score by taking the average recorded revenue and subtracting the expected revenue, and then dividing that difference by the standard error. It takes in the 1D revenue array for a given simulation, as well as the expected average revenue from those auctions. We calculate the SE with the formula sd / sqrt(n), by using .std with ddof = 1, and len to get every auction in that simulation.