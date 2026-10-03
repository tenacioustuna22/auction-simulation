# simulate.py

Source: [src/auction_sim/simulate.py](../src/auction_sim/simulate.py)

## run_auctions

This is the function that puts everything together and runs the simulation. We take in three arguements, values, an array, strategy a function, and auction_format another function. Those arguements are specified and taken in one at a time in two separate calls, once for first price and another for second price. We are using the same randomly generated values for each simulated auction format, but the format, and the corrosponding strategies will change between first and second priced auctions. To get the array of everyone's bids, we pass in the array of values into each strategy, which will give us a new array of everyone's bids resulting from the optimal strategy. Finally, we return the 1D array for each auction type by pluggin in those bids into the type of auction we want to run.

## simulate_paired

