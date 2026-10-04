# plots.py

Source: [src/auction_sim/plots.py](../src/auction_sim/plots.py)

## plot_mean_revenue

This is for plotting the average revenue of both first and second priced auctions, as well as the theoretical expected revenue for different amounts of bidders. Using our output from simulate_across_n, we get our dictionary of results, with every reported n being a datapoint for the average revenue recieved by the seller at that point. The means are calculated with .mean within the respective dictionaries for every n as well as auction type, iterate through with a for loop. The theoretical EV line is only shown at the smallest n, to the largest n passed in from our simulate_across_n dictionary. Also worth mentioning that the theory gets its own grid since it has known values for every n, unlike our simulations which are only the computed revenues. We only return a figure, rather letting the analysis document decide what to do with it.

## plot_revenue_histograms
