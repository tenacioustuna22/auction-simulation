# plots.py

Source: [src/auction_sim/plots.py](../src/auction_sim/plots.py)

## plot_mean_revenue

This is for plotting the average revenue of both first and second priced auctions, as well as the theoretical expected revenue for different amounts of bidders. Using our output from simulate_across_n, we get our dictionary of results, with every reported n being a datapoint for the average revenue recieved by the seller at that point. The means are calculated with .mean within the respective dictionaries for every n as well as auction type, iterate through with a for loop. The theoretical EV line is only shown at the smallest n, to the largest n passed in from our simulate_across_n dictionary. Also worth mentioning that the theory gets its own grid since it has known values for every n, unlike our simulations which are only the computed revenues. We only return a figure, rather letting the analysis document decide what to do with it.

## plot_revenue_histograms

Plots two overlayed histograms of every revenue for one single n. Only outlines so that they do not block each other. It takes in the result from simulate_across_n again, as well as an amount of n, set to 2 by default. The amount of bidders must be within the dictionary. There are 50 separate bins, made by 51 edges, all from 0 to 1, so that they can be easily compared between each other. This will do a good job of explaining the variance between the two auction types. Once again, only returns a figure to allow for later decision on if it should be rendered, saved, etc.

## plot_revenue_variance

Similar to plot_mean_revenue, it takes in the same output arguement, and plots variance against the amount of bidders. There will be two lines, for first and second priced auctions, and a point on those lines represent the variance that occured at the given n_bidders. We use .var with m-1 degrees of freedom to calculate the variance. We use m-1 because we know what the last deviation is because it is pinned down by the sample mean.