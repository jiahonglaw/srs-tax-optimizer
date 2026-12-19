# DESIGN NOTE (v1): plain functions, not a class.
# None of these functions need to hold state between calls — each one
# takes everything it needs as arguments and returns a result, with no
# shared data that needs to persist across multiple calls.
#
# TODO (v2, revisit once the dashboard integration exists): if the
# dashboard's actual calling pattern turns out to need a stateful
# "session" — e.g. configure total_balance/brackets once, then call
# many optimizer questions against that same configuration without
# re-passing them every time — that would justify wrapping this in a
# class. Not building that speculatively now: YAGNI until a second
# real consumer with that calling pattern actually exists.


import yaml
from tax_calculations import compute_tax_cached, brackets

def total_tax_for_schedule(withdrawals, other_income,brackets):
    """
    withdrawals: list of N numbers, one per year.
    other_income: a list of N other_income, one per year, to be computed separately. 
    brackets: List of dictionaries containing min_income, tax_rate, tax_baseline.
    """
    
    total_tax = 0
    for w, o in zip(withdrawals, other_income):
        total_tax += compute_tax_cached(0.5 * w + o, brackets)
    return total_tax


def total_tax_even_split(total_balance, n, brackets):
    """
    withdrawals: list of N numbers, one per year.
    other_income: a list of N other_income, one per year, to be computed separately. 
    brackets: List of dictionaries containing min_income, tax_rate, tax_baseline.
    """
    withdrawals = [total_balance/n] * n
    other_income = [0] * n
    return total_tax_for_schedule(withdrawals, other_income, brackets)



def find_optimal_n(total_balance,candidate_ns, brackets):
    """
        total_balance: SRS balance to withdraw
        candidate_ns: a list of n years used to pace withdrawals. 
        brackets: List of dictionaries containing min_income, tax_rate, tax_baseline.
    """

    max_withdrawals = 11
    error_log = []

    for n in candidate_ns:
        if n > max_withdrawals:
            error_log.append(n)

    if error_log:
        raise ValueError(f"The following exceed {max_withdrawals} max withdrawals: {error_log}")

    results = []
    ns_unique = list(set(candidate_ns))

    for n in ns_unique:
        total_tax = total_tax_even_split(total_balance, n, brackets)
        results.append((n, total_tax))

    min_entry = min(results, key=lambda r:(r[1],r[0]))

    optimal_n = min_entry[0]
    

    return optimal_n

