
from km_wachter import calculate_wear, check_maintenance

def test_wear_calculation():
    assert abs(calculate_wear(14900, 15000) - 99.333333) < 0.001
    assert calculate_wear(0, 15000) == 0
    assert calculate_wear(12000, 15000) == 80

def test_maintenance_warning():
    assert check_maintenance(14900, 15000) == "WARNING: Maintenance required"
    assert check_maintenance(5000, 15000) == "Vehicle condition normal"

def test_invalid_limit():
    try:
        calculate_wear(1000, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Expected ValueError")

if __name__ == "__main__":
    test_wear_calculation()
    test_maintenance_warning()
    test_invalid_limit()
    print("All 5 checks passed!")
