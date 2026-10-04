Computers cannot generate truly random numbers. 

The purpose of a seed is that we can reproduce results. If a seed is within a function, the values will be generated from the start every time the function is called. If we want to continue generating unique numbers we must discard them, which can be done by defining the seed once, outside of the function. Kind of like a deck of cards being delt, but there are infinite cards and duplicates.

In Python, assignment does not copy, meaning that b = a does not make a separate matrix for b. Rather, that same matrix has a second name. Change b and a changes as well, this does not happen in R. Because of this if we want two identical matrices we must use .copy() to make a second matrix.

In Python negative indexes mean to take the specified number from the last element, whereas in R they are saying to drop the specified element. [-2] would return the second to last element in python, and would drop the second element in R.

partition vs sort: partition does enough work to sort the specified values, whereas sort goes through the entire array.

Dictionaries hold values under labels, called "keys". They are written with curly braces {"first_price": array1, "second_price": array2}. result["first_price"] would return that array. Keys can be numbers as well, in which case they are looked up by label, not position, and without quotations.

Python uses indentation to signify the loop's body, whereas R uses {}

np.random.default_rng(0): 0 is the seed. default_rng is numpy's recommended randomness generation. This will be our rng, and then after we can append a .uniform, .normal, etc, to change the randomness distribution.

.var(ddof=1): numpy uses ddof of 0 by default, so specify where applicable.

in a Quarto document asis means to hand over the chunk untouched, so the render comes from Markdown rather than the chunk.

when Quarto runs the code, the working directory is the folder the .qmd lives in.