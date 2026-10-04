# 01-revenue-equivalence.qmd

Source: [analysis/01-revenue-equivalence.qmd](../analysis/01-revenue-equivalence.qmd)

## setup

Import all of our needed functions and dependancies. Create the label for this chunk, "setup". Set the seed now so that it stays consistent, the designated amount of auctions, and how many bidders we want to simulate for. All caps at the top of the document further signifies that these are the values are permenant and never reassigned.

## run-simulation

This code chunk is running the simulation, across every auction, for every bidder count, for the specified seed. It is important to note that rng was generated outside of simulate_across_n, so that bidder counts still get fresh draws, while still being reproducible.The result will be the simulate_across_n dictionary output, which we will then later use to investigate our results.

## summary-table
