import yaml
import pytest

income_tax_table = yaml.safe_load(open('tax_table.yaml'))
brackets = income_tax_table['2024_edition_rows']

def compute_tax_naive(income, brackets):
    # Establishing variables
    applicable_bracket = None
    tax = 0

    #
    for i, bracket in enumerate(brackets):
        lower = bracket['min_income']
        
        if i + 1 >= len(brackets):
            upper = income
        else:
            upper = min(brackets[i+1]['min_income'],income)

        if income > lower:
            tax += bracket['tax_rate']*(upper-lower)

        else:
            break

    return tax


def compute_tax_cached(income, brackets):
    pass






if __name__ == "__main__":
    print(compute_tax_naive(20000,brackets))
    print(compute_tax_naive(85000,brackets))
    print(compute_tax_naive(1100000,brackets))
