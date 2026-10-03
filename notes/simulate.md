# simulate.py

Source: [src/auction_sim/simulate.py](../src/auction_sim/simulate.py)

## run_auctions

This is the function that puts everything together for the simulation. We take in three arguements, values, an array, strategy a function, and auction_format another function. Those arguements are specified and taken in one at a time in two separate calls, once for first price and another for second price. We are using the same randomly generated values for each simulated auction format, but the format, and the corrosponding strategies will change between first and second priced auctions. To get the array of everyone's bids, we pass in the array of values into each strategy, which will give us a new array of everyone's bids resulting from the optimal strategy. Finally, we return the 1D array for each auction type by pluggin in those bids into the type of auction we want to run.

## simulate_paired

Now we define the different arguements that are needed in our simulations and then run them. Now that we are integrating everything together, we call the functions defined earlier, bringing them into the file at the top of the page. Arguements include rng, n_auctions, n_bidders, and value_dist. Explanations for rng, n_auctions, and n_bidders are found in values.md. Our last arguement, value_dist, is dictating the distribution of our values, which is currently defaulted to uniform_values. Value_dist is called when we define value, applying that uniform random distribution to every bidders value of every auction. Importantly, those values do not change for the different auction types, as we use the same "values" for both run_auction functions. Finally, we return a dictionary with entries for both first and second priced auctions, including their revenues of each auction inside of that. Important note, the rng continues advancing, not refreshed, to ensure new draws every time.

## simulate_across_n

Simulate_across_n is to run simulate_paired across different amounts of bidders. The new arguement, bidder_counts, is a sequence for all the different bidder amounts we want to simulate. Inside the function we build the results dictionary, first by defining it empty with "{}", and then walking through each bidder_count and adding it to the results. Our return will be a dictionary of every bidder_count. Within that there will be another dictionary for each type of auction, containing each individual auction's revenue.