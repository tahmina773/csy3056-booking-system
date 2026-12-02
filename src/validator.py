def check_availability(party_size: int, remaining_capacity: int) -> bool:
    """Validate inputs and check whether the party fits within remaining capacity."""
    if not isinstance(party_size, int) or isinstance(party_size, bool):
        raise TypeError("Party size must be an integer.")
    if party_size <= 0:
        raise ValueError("Party size must be at least 1.")
    if remaining_capacity < 0:
        raise ValueError("Remaining capacity cannot be negative.")

    return party_size < remaining_capacity


def calculate_total_price(party_size: int, ticket_price: float = 20.0) -> float:
    """Calculate total booking cost, applying a 10% discount for groups of 5 or more."""
    if party_size <= 0:
        raise ValueError("Party size must be at least 1.")
    subtotal = party_size * ticket_price
    if party_size >= 5:
        return round(subtotal * 0.90, 2)
    return round(subtotal, 2)


def create_reservation(party_size: int, remaining_capacity: int, ticket_price: float = 20.0) -> dict:
    """Check availability and calculate pricing to build a reservation summary."""
    if not check_availability(party_size, remaining_capacity):
        return {
            "confirmed": False,
            "reason": "Insufficient capacity",
            "total_price": 0.0,
        }

    total = calculate_total_price(party_size, ticket_price)
    return {
        "confirmed": True,
        "party_size": party_size,
        "remaining_after": remaining_capacity - party_size,
        "total_price": total,
    }