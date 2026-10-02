# values.py

Source: [src/auction_sim/values.py](../src/auction_sim/values.py)

## uniform_values

This function is to generate uniformly distributed values for the bidders, those values being within [0,1). 
The first thing that we do is specify the typehints for our arguements and outputs. The arguements include rng, n_auctions, and n_bidders. rng, which is defined by a random number generator, will take in the seed before the function is called. Second, n_auctions, is the amount of auctions that we want to run, and last n_bidders, the amount of bidders we want in the simulation. Our return will give us an array, with every row being an auction and each column a bidder. We also specify the distribution to be uniform from [0,1).