# CSE325-2026-L12-H9SR-T2
import pytest

from discount import apply_discount

ORACLE_SET = [
    (200, 10, 180.0),
    (100, 0, 100.0),
    (100, 100, 0.0),
    (19.99, 15, 16.99),  # new: kills the rounding mutants
    (200, 12.5, 175.0),  # new: fractional percent
]


@pytest.mark.parametrize("price, percent, expected", ORACLE_SET)
def test_valid_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected


# new: 101 kills the "> 101" mutant; match= kills the message mutants
@pytest.mark.parametrize("percent", [150, 101, -5])
def test_out_of_range_raises(percent):
    with pytest.raises(ValueError, match="^percent out of range$"):
        apply_discount(100, percent)


def test_negative_price_not_rejected():
    # Spec gap: price is never required to be positive. Documents current behaviour.
    assert apply_discount(-50, 10) == -45.0
