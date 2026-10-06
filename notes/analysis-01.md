# 01-revenue-equivalence.qmd

Source: [analysis/01-revenue-equivalence.qmd](../analysis/01-revenue-equivalence.qmd)

## setup

Import all of our needed functions and dependancies. Create the label for this chunk, "setup". Set the seed now so that it stays consistent, the designated amount of auctions, and how many bidders we want to simulate for. All caps at the top of the document further signifies that these are the values are permenant and never reassigned.

## run-simulation

This code chunk is running the simulation, across every auction, for every bidder count, for the specified seed. It is important to note that rng was generated outside of simulate_across_n, so that bidder counts still get fresh draws, while still being reproducible.The result will be the simulate_across_n dictionary output, which we will then later use to investigate our results.

## summary-table

Now we are summarizing the results. Specify to Quarto we want the output as is so that it is treated as text, which will then be read as Markdown and formatted into HTML. Title at the top describes what everything proceeding row is for. Within a for loop iterating over every n_bidders. Define first_price and second_price so that they are easily callible. Then disply the amount of bidders, the expected revenue at that amount, then the means and variances, all rounded to 4 decimal places. After the for loop, join the rows together, making a new line for every n_bidder.

## plots

Each plot creates a figure object which we then save as a png in the output folder. Jupyter also automatically shows any figure, so they are still printed as well.

## plot-mean-revenue

Plotting the mean revenue across all n.

## plot-revenue-histograms

Plotting the two revenue histograms at specifically n = 2.

## plot-revenue-variance

Plotting the variance in revenue between the two auction types.

## robustness-z-scores

## robustness-table
