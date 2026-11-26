def process_value(value):
    
   def validate_booking(party_size, remaining_capacity):
    if party_size <= 0:
        raise ValueError("Party size must be at least 1.")
    
    # DELIBERATE DEFECT: This should be <= but we are using < to trigger a test failure later
    if party_size < remaining_capacity:
        return True
    else:
        return False
    
    return value