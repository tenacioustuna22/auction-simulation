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

when Quarto runs the code, the working directory is the folder the .qmd lives in./

Powers: use ** instead of ^

Ranges and slices: exclude the end, but include the beginning. So range(0,10) would be from 0 to 9, and np.arange(2, 11) is 2-10, and x[0:3] is the first three items, partly due to 0 base counting.

slice syntax: start:stop:step, so x[2:10:3] would give the third, sixth, and ninth of the array.

float-point rounding: 0.1 + 0.2 == 0.3 is false because of float point errors. Use np.isclose and assert_allclose instead of == to avoid that error.

true false arrays: np.sum(x > 0) gives a count of all of the x's that are greater than 0, counting all the "true" values. np.mean(x > 0) gives the total amount of trues divided by the total amount of x's.

axis arguements: axis=1 works across each row, giving one result per row, and axis=0 works down each column.

loop helpers: enumerate(x) gives you the position, and then the item, so enumerate(["a", "b"]) would give the position of a and then the position of b, (0, "a"), (1, "b"). zip goes through two sequences at the same time, taking one item from each per step. So having two different sequences, zip allows you to pairs them by position. If they are of different lengths, zip stops at the shorter one of the two. for i, (a, b) in enumerate(x): on each step, i is the item's position (0, 1, 2…), and the item itself, a pair, is split into a and b.

list comprehensions: [n * 2 for n in [1, 2, 3]] gives a new list, each with that function applied to it, so [2, 4, 6].

division: / gives decimals, // is whole number division

missing values: Python uses None, NumPy uses np.nan for missing numbers. np.nan == np.nan is False, so check with np.isnan(x)

virtual environment: the .venv folder is aprivate copy of python and this project's libraries, kept separate from the rest of the computer. To rebuild the enviroment after cloning, use py -3.12 -m venv .venv, activate with .\.venv\Scripts\Activate.ps1, then pip install -r requirements.txt. Terminal prompt should have (.venv) if it is activated.

function vs method: functions have the x inside the parenthesis np.sort(x), ex: np.partition(bids, -2, axis=1), methods have the x before the . x.sort(). ex: values.copy(). The difference is that a method can change x, whereas a NumPy function will never change x.

mutable default arguements: Don't use lists or directories as defaults, because they are only created once when the function is defined, and then pile up after multiple calls.

type hints: Just for readability and VSCode, Python does not stop you if you pass something different from the typehint.

