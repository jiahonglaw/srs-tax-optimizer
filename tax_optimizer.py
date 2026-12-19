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

    min_entry = min(results, key=lambda r:r[1])

    optimal_n = min_entry[0]
    

    return optimal_n



if __name__ == "__main__":
    print(find_optimal_n(440000,range(1,12),brackets))
    for i in range(1,12):
        print(total_tax_even_split(800000, i, brackets))


