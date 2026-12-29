from signal_logic import count_vehicles, green_time


def test_motorcycles_are_counted():
    assert count_vehicles(["motorcycle", "car", "person"]) == 2


def test_green_time_is_clamped():
    assert green_time(0) == 10
    assert green_time(12) == 24
    assert green_time(500) == 60
