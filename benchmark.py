import timeit
from tax_calculations import compute_tax_naive, compute_tax_cached, brackets

incomes_to_test = [20000,85000, 150000, 560000, 1100000]
number_of_runs = 20000

for income in incomes_to_test:
    naive_time = timeit.timeit(
        lambda: compute_tax_naive(income,brackets),
        number = number_of_runs
    )

    cached_time = timeit.timeit(
            lambda: compute_tax_cached(income,brackets),
            number = number_of_runs
    )

    print(f"Income: {income}")
    print(f" Naive: {naive_time:.6f}s total, {naive_time/number_of_runs*1e6:.3f} µs/call")
    print(f" Cached: {cached_time:.6f}s total, {cached_time/number_of_runs*1e6:.3f} µs/call")
    print()