# strategies.py

Source: [src/auction_sim/strategies.py](../src/auction_sim/strategies.py)

## first_price_equilibrium_bid

Defining the first price auction's equilibrium bids takes in the array of each bidders value of that item, and then creates their optimal bid using the derived formula of the equilibrium bidding strategy, which is ((n-1) / n) * v. n_bidders is defined here by values.shape[1], which is how many columns there are within values. Note that shape[0] would be the auctions, because Python uses 0 base counting. Our return is then a new matrix of each bidder's bid, which is calculated using that exact equation mentioned above. Importantly, we do not change the values matrix, as we will still need that for other auction types in the future. Another note, these bids are only in equilibrium for a first priced auction where the values are uniformly distributed.

## truthful_bid

The dominant strategy in a second priced auction will always be to bid your own valuation of the object. Because of that, the matrices of the bids and values will be identical, so we can just copy the matrix of values here. It is important to copy and not just use values because if there were a later function that would modify these bids, it would then corrupt the values for other auctions. Best practice to keep them separate.