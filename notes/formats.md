# formats.py

Source: [src/auction_sim/formats.py](../src/auction_sim/formats.py)

## first_price_revenue

Our goal is to return the revenue for the seller under the first priced auction. The arguement we take in is bids, which is the array of all the auctions and bidders. The return will be a list of revenues. Those revenues will be the highest bid from the bids array taken in as an arguement by taking the max and specifying axis=1, which specifies we take the max of each row, so the max for each auction.

## second_price_revenue

