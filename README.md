# srs-tax-optimizer
Contains code that optimizes tax expenses from SRS withdrawals, together with a suggested withdrawal sequence to minimize taxes

v1.
## Problem

I saw an AI prototype created to address an SRS withdrawal strategy. However it is based on a fixed 10 withdrawals. While Singapore tax law allows for withdrawals up to 10 calendar years (actually implying up to 11 withdrawals due to possible differences between an SRS calendar year and a tax calendar year for a Year of Assessment), this is too simplistic an approach for differing financial accounts, some of whom may benefit more from a shorter withdrawal period if their balances are lower.

## Solution
Given a balance, compute the tax-minimizing even-split withdrawal schedule across the legal withdrawal window.

## Impact

We tested our algorithm against two cases:

Case 1 - SRS account balance: $440,000

Withdrawing it over 5 years incurs tax of $4,150. Withdrawing it over 11 withdrawals in 10 calendar years makes it tax free, which saves the $4,150.


Case 2 - SRS account balance: $120,000

No difference in taxes if withdrawals are done over 3 to 11 cycles, but the algorithm now chooses the shortest period to handle withdrawals. (.e.g if tax payable at 3 withdrawals is 0 and 11 withdrawals also gives the same tax payable, the algorithm chooses 3 withdrawals.)