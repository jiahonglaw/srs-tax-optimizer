import pytest
import time
from tax_calculations import compute_tax_naive, compute_tax_cached, brackets
from tax_optimizer import total_tax_for_schedule, total_tax_even_split, find_optimal_n

# Test if tax rate calculations are correct.

def test_income_at_zero_bracket():
    assert compute_tax_naive(20000, brackets) ==pytest.approx(0,abs=0.01)

def test_income_at_mid_bracket():
    assert compute_tax_naive(85000, brackets) ==pytest.approx(3925,abs=0.01)

def test_income_at_top_open_bracket():
    assert compute_tax_naive(1100000, brackets) ==pytest.approx(223150,abs=0.01)

def test_cached_at_zero_bracket():
    assert compute_tax_cached(20000, brackets) ==pytest.approx(0,abs=0.01)

def test_cached_at_mid_bracket():
    assert compute_tax_cached(85000, brackets) ==pytest.approx(3925,abs=0.01)

def test_cached_at_top_open_bracket():
    assert compute_tax_cached(1100000, brackets) ==pytest.approx(223150,abs=0.01)


# Test if optimizers are working correctly.


def test_optimizer_tax_schedule():
    
    withdrawals = [40000] * 11
    other_income = [0] * 11
    n = 11
    total_balance = 40000*n
    assert total_tax_for_schedule(withdrawals,other_income,brackets) == pytest.approx(total_tax_even_split(total_balance,n,brackets))


def test_optimal_n():
    result = find_optimal_n(440000,list(range(1,12)), brackets)
    assert result == 11

def test_find_optimal_n_rejects_too_many_withdrawals():
    with pytest.raises(ValueError):
        find_optimal_n(440000,[5,20],brackets)


def test_optimal_n_2():
    result = find_optimal_n(120000,list(range(1,12)), brackets)
    assert result == 3


def test_case_1_five_years():
    assert total_tax_even_split(440000, 5, brackets) == pytest.approx(4150, abs=0.01)

