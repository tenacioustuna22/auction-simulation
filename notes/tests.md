# Tests

Source: [tests/](../tests/)

## test_values.py


### test_uniform_values_shape
This is to make sure the array's shape is correct. We pass in the the default Numpy rng generation, 1000 auctions and 5 bidders for each, and then use assert to check that the shape of the array matches those dimensions. Does not test for shape of the distribution, that is only appended within uniform_values.

### test_uniform_values_range
Tests that the values are all within our domain by making sure the minimum is >= 0 and the max is <1.

### test_uniform_values_reproducible
Makes sure that using the same seeds gives the same results. Runs uniform_values on the same seed twice, and then checks to make sure the arrays are identical.


## test_strategies.py


### test_first_price_bid_two_bidders
Test to make sure that the bids align with what we expect them to be given the states being 2 bidders, first price auction, and the given values. Then we just check to make sure that the array obtained from first_price_equilibrium_bid is equal to the array we specify.

### test_first_price_bid_five_bidders
Same test as before, but now with only one auction and 5 bidders instead of 2.

### test_first_price_bid_leaves_values_unchanged
Tests to ensure that the values array is unchanged after we create the bids array. Does this by making a copy, named original, running first_price_equilibrium_bid(values), and then testing to ensure the arrays still align.

### test_truthful_bid_equals_values
Ensures that the bids for truthful_bid are equal to the bidder's values because that is the dominant strategy.

### test_truthful_bid_returns_copy
Tests to ensure that the trutyhful_bid makes a copy of the values instead of using the same array. Does this by modifying one of the first observation of the truthful_bid array, and then checking that same poisition in the values array.

## test_formats.py

### test_first_price_revenue_is_highest_bid

### test_second_price_revenue_is_second_highest_bid

### test_second_price_revenue_with_tie_at_top

### test_second_price_revenue_leaves_bids_unchanged

### test_revenue_has_one_entry_per_auction
