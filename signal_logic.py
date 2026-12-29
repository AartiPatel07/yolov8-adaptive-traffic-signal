"""Pure signal-timing logic, kept separate from the UI so it can be tested."""

VEHICLE_CLASSES = {"car", "bus", "truck", "motorcycle"}  # COCO class names


def count_vehicles(labels):
    return sum(1 for label in labels if label in VEHICLE_CLASSES)


def green_time(vehicle_count, min_time=10, max_time=60, seconds_per_vehicle=2):
    return min(max(min_time, vehicle_count * seconds_per_vehicle), max_time)
