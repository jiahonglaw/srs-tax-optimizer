import pytest
import time
from tax_calculations import compute_tax_naive, compute_tax_cached, brackets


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
def test_optimizer