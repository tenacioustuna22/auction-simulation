# 01-revenue-equivalence.qmd

Source: [analysis/01-revenue-equivalence.qmd](../analysis/01-revenue-equivalence.qmd)

## setup
Import all of our needed functions and dependancies. Create the label for this chunk, "setup". Set the seed now so that it stays consistent, the designated amount of auctions, and how many bidders we want to simulate for. All caps at the top of the document further signifies that these are the values are permenant and never reassigned.

## run-simulation
This code chunk is running the simulation, across every auction, for every bidder count, for the specified seed. It is important to note that rng was generated outside of simulate_across_n, so that bidder counts still get fresh draws, while still being reproducible.The result will be the simulate_across_n dictionary output, which we will then later use to investigate our results.

## summary-table
Now we are summarizing the results. Specify to Quarto we want the output as is so that it is treated as text, which will then be read as Markdown and formatted into HTML. Title at the top describes what everything proceeding row is for. Within a for loop iterating over every n_bidders. Define first_price and second_price so that they are easily callible. Then disply the amount of bidders, the expected revenue at that amount, then the means and variances, all rounded to 4 decimal places. After the for loop, join the rows together, making a new line for every n_bidder.

## sampling-error-table
Similar to the summary table above it. Create table as is, with the title for every subsequent row following. We then loop through all the bidders, get the expected revenue at that bidder count, then use a nested for loop to go through the different auction types and append the rows with the information specified at the top of the table. This is also where we calculate the standard error for each auction.

## plots
Each plot creates a figure object which we then save as a png in the output folder. Jupyter also automatically shows any figure, so they are still printed as well.

## plot-mean-revenue
Plotting the mean revenue across all n.

## plot-revenue-histograms
Plotting the two revenue histograms at specifically n = 2.

## plot-revenue-variance
Plotting the variance in revenue between the two auction types.

## auction-by-auction-table
This is to check if the first and second price's individual auctions give the same revenue for any single one. We create the table as is, and then the titles for the columns. After that we loop through all of the different bidder counts, 2, 5, and 10 here, and then create the difference variable, which is every first priced auction's revenue subtracted by the second price's revenue. Then we create a row for the specific bidder count, and using mean we find the share of the auctions that first price revenue was higher with difference > 0, and the amount of the time second priced revenue was higher with difference < 0. We take all of the auctions that gave the same revenue aswell, and the average difference to 5 decimal places. That gets iterated through for every bidder count, and then we join those rows together.

## robustness-z-scores
First we create 1-10 as seeds. We then make a for loop for both the specified bidder_counts, 2, 5, and 10, as well a nested for loop for the different auction types, first and second. Those will make up the columns, with the seeds making up the rows. We first simulate_across_n with the generator from that seed, and then use those computed revenues to compute the z-score for each of those 6 columns, writing the result into the appropriate cell.

## robustness-table
First we render asis, so Quarto passes it straight to Markdown. The header is seed, as well as all of the different bidder amounts and the type of auction for that bidder count. Lines creates a list of text lines that will make up the printed output. It adds one line per seed, the seed's number along with its six z-scores. After that, it then adds a blank line four summary bullet points. Finally they are all printed, one per line. within_2 is counting the total amounts within 2 standard errors's, and beyond_3 is the amount of results beyond 3 standard errors. Then we print them, along wit hthe average z score of both first and second priced auctions.