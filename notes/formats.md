# formats.py

Source: [src/auction_sim/formats.py](../src/auction_sim/formats.py)

## first_price_revenue

Our goal is to return the revenue for the seller under the first priced auction. The arguement we take in is bids, which is the array of all the auctions and bidders. The return will be a 1D array of revenues. Those revenues will be the highest bid from the bids array taken in as an arguement by taking the max and specifying axis=1, which specifies we take the max of each row, so the max for each auction.

## second_price_revenue

The  revenue of a scond priced auction will the be the second highest bid. The arguement taken in again will be the array of bids from each auction. Once again our return will be a 1D array with every auction's revenue to the seller. To find the second highest bid we use partition to create a new matrix, leaving bids untouched. Specify that we want the second to last value to be sorted, and axis = 1 again to specify each row. The bracket at the end specifies to take every row, the second to last column, creating our 1D array. Self explanatory, but worth noting simulation errors with less than 2 bidders.
