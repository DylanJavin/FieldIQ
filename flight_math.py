def calculate_distance(speed: float, time: float) -> float:
    """Calculate the distance traveled..

    Args:
        speed (float): The speed of the flight in kilometers per hour.
        time (float): The time of the flight in hours.

    Returns:
        float: The distance traveled in flight in kilometers.
    """
    return speed * time

def calculate_speed(distance: float, time: float) -> float:
    """Calculate the speed of the flight.

    Args:
        distance (float): The distance traveled in kilometers.
        time (float): The time of the flight in hours.

    Returns:
        float: The speed of the flight in kilometers per hour.
    """
    return distance / time

def calculate_flight_time(distance: float, speed: float) -> float:
    """Calculate the time it would take to travel the distance via the speed.

    Args:
        distance (float): The distance traveled in kilometers.
        speed (float): The speed of the flight in kilometers per hour.

    Returns:
        float: The time it would take to travel the distance via the speed.
    """
    return distance / speed


def main() -> None:
    """The main function."""
    print("FieldIQ Flight Mathematics - Module Test")

    distance = calculate_distance(60.0, 0.5)
    speed = calculate_speed(45.0, 0.75)
    time = calculate_flight_time(90.0, 60.0)

    print(distance)
    print(speed)
    print(time)

if __name__ == "__main__":
    main()