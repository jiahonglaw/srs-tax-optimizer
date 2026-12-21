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

## Technical Details:

The optimal tax allocation is mainly influenced by the marginal tax rate. This dynamic gives the applicable tax rates and tax payable a property similar to a simple curve with small inflection popints. Jensen's inequality is thus relevant and suggests that an even split will bring the most optimal balance between tax efficiency and cashflow for the taxpayer, as shifting withdrawal amounts between withdrawal periods will not yield any incremental benefits in tax efficiency to the tax payer.

The following details should be clear for this section:

1. IRAS charges income tax on SRS withdrawal with a concession: Only 50% of withdrawals will be assessed for tax. This is shown in the total_tax_for_schedule function at 0.5 * w, where w = withdrawals done during one year of tax assessment.

2. Given IRAS's treatment of leftover SRS monies after 10 calendar years from first withdrawal, and the timing differences between the deadline of the last SRS withdrawal and the scope of the years of assessment, we have capped the maximum possible withdrawals to be 10 + 1 = 11. Any higher number would not be accepted by the calculator. If the user wants to plan monthly withdrawals, it is better to calculate the amount to be withdrawn in that year and divide it by the available months in that year. (ranges from 1 to 12)

Test suite covers both naive and cached calculations at 20k, 85k and 1.1m to ensure tax calculation accuracy. Both calculations are done to compare processing speed and while individual functions take microseconds, which makes little difference to users if this was the only function, we already are seeing higher time complexity in our buildout.

This is shown via find_optimal_n, which already calls total_tax_even_split once per candidate N, which itself loops over every withdrawal year. This nested loop structure already gives a time complexity of O(k^2), which represents the total number of times tax is calculated across different candidate withdrawal periods. We also plan on using scipy in the future which will further compound per-call speed. We are still experimenting with ways to improve the time complexity of the loops used.

Considering future buildout demands on time complexity, we decided on adopting the cached calculation function in exchange for closer monitoring and validation of the IRAS tax tables, which we expect to be an infrequent cost to developers since we have tests in place to validate the accuracy of the table. 

Test suite also covers the optimizer that calculates withdrawals based on a Jensen inequality structure. We tested on a 440000 total SRS balance withdrawn over 11 years as well as a 120k balance covering 1-11 years for an optimal withdrawal, with confirmation that the shortest and optimal period of 3 years was used, through independent manual calculation using Excel.

Footnote:

IRAS, except in very specific cases involving unincorproated businesses for individuals, often follows a 1 Jan - 31 December calendar year for assessing the income subject to tax. However, individuals can choose when to make their first withdrawal throughout the year for 10 calendar years from date of first withdrawal. Depending on the timing when their first withdrawal is made, it is highly likely that the withdrawal periods can cover 11 tax calculable years. (e.g. The first tax year can cover SRS from 1 Jul - 31 Dec, and the last tax year can cover 1 Jan - 30 Jun, with the other 9 years covering the full calendar year). At the end of the 10th year based on the first SRS withdrawal date, IRAS deems that any money left in the SRS account is withdrawn and thus subject to tax based on its existing rules and concessions. 


## Roadmap:

Currently we assume that the taxpayer has no other taxable income. Given Singapore's high property ownership and the likely presence of taxable rental income, this will be stress-tested in a future version. Likewise, tax is also one part of financial planning, so this will be incorporated into a modelling phase later. The planned roadmap is as follows:

### v1.5/v2:

- Non-equal withdrawals and incorporation of other income, to be solved by
scipy's SLSQP optimizer

- Cross checking of this feature against the current even-split closed-form as a correctness baseline (i.e. when other_income = 0 and equal withdrawals, SLSQP's answer should match what v1 already gives)

Note: Once other_income is implemented, revisit whether early termination (i.e stopping the candidate search once tax reaches $0) is still valid. v1's version of this optimization assumed zero other_income across all years, which breaks once a candidate's calendar-year footprint can overlap with a known future income event in some years but not others. This needs to be re-derived against the v2 model, not assume to carry over.

### v3/v4:

- Contribution phase modelling (deduction-rate-now vs withdrawal-rate-later, plus investment growth assumptions) The plan will consider situations where a taxpayer:

a. Contributes but never invests.
b. Contributes and invests SRS money regularly into safer instruments (T-bills, SSB etc.)
c. Contributes and invests SRS money regularly into more volatile instruments (e.g. equities), to start off with consistent compounding first.

### v5:

Surface multiple near-optimal withdrawal schedules to the user rather than silently picking one. For simple cases (e.g. ties in tax outcome, as already observed in the $120,000 example), show the top 3 by tax outcome with the shortest-N tiebreak highlighted as the default. For more complex cases (post-v2, with other income or non-equal withdrawals), ties or near-ties may reflect genuine tradeoffs rather than interchangeable options — surfacing the fuller option space becomes more important there.

## Setup
\`\`\`bash
git clone https://github.com/jiahonglaw/srs-tax-optimizer.git
cd srs-tax-optimizer
python -m venv .venv
source .venv/Scripts/activate  # Git Bash; use .venv\Scripts\activate.bat for cmd
python -m pip install -r requirements.txt
python -m pytest test_cal.py -v
\`\`\`