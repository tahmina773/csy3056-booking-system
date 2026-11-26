import pytest
from src.validator import validate_booking

def test_normal_booking():
    # Normal behavior: booking 2 seats when 10 are available
    assert validate_booking(2, 10) == True

def test_invalid_zero_seats():
    # Edge case: trying to book 0 seats should raise an error
    with pytest.raises(ValueError):
        validate_booking(0, 10)

def test_boundary_exact_capacity():
    # Boundary value: booking exactly the remaining capacity
    # This will initially FAIL because of our deliberate defect!
    assert validate_booking(5, 5) == True