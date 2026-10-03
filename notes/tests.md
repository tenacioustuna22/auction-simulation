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

### test_first_price_bid_five_bidders

### test_first_price_bid_leaves_values_unchanged

### test_truthful_bid_equals_values

### test_truthful_bid_returns_copy
