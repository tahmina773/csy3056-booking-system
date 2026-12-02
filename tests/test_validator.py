import pytest
from src.validator import check_availability, calculate_total_price, create_reservation


def test_standard_availability():
    assert check_availability(2, 10) is True


def test_standard_pricing_no_discount():
    assert calculate_total_price(3, 20.0) == 60.0


def test_boundary_exact_capacity():
    # Exact remaining capacity should be accepted
    assert check_availability(5, 5) is True


def test_boundary_over_capacity_by_one():
    assert check_availability(6, 5) is False


def test_boundary_group_discount_threshold():
    # Groups of 5 or more receive a 10% discount (5 * 20 * 0.9 = 90.0)
    assert calculate_total_price(5, 20.0) == 90.0


@pytest.mark.parametrize("invalid_size", [0, -1, -10])
def test_invalid_party_sizes_raise_value_error(invalid_size):
    with pytest.raises(ValueError):
        check_availability(invalid_size, 10)


def test_non_integer_party_size_raises_type_error():
    with pytest.raises(TypeError):
        check_availability("four", 10)


def test_integration_confirmed_group_booking():
    result = create_reservation(party_size=5, remaining_capacity=5, ticket_price=20.0)
    assert result["confirmed"] is True
    assert result["remaining_after"] == 0
    assert result["total_price"] == 90.0