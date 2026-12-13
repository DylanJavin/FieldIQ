import flight_math

temperatures = [75.5, 38.2, 42.3, 65.0]

equipment = [
    "Brushless Motor",
    "LiPo Battery",
    "Flight Controller",
    "Electronic Speed Controller"
]

def status_checker(temperature: float) -> bool:
        """Checks whether the given temperature is above the threshold

        Args:
            temperature: The temperature to check.

        Returns:
            Boolean: Whether the given temperature is above the threshold.
        """

        return temperature > 80.0

def avg_temp(temps: list[float]) -> float:
    """Calculates the average temperature from the given list of temperatures.

    Args:
        temps: A list of temperatures.

    Returns:
        Float: The average temperature.
        """

    average = sum(temps) / len(temps)
    return average

def total_equipment(equipments: list[str]) -> int:
    """Calculates the total number of equipment in the given list of equipments.

    Args:
        equipments: A list of equipments.

    Returns:
        Integer: The total number of equipment.
    """
    return len(equipments)

def equipment_status(temp: float, threshold: float) -> str:
    """Checks whether the given temperature is above the threshold.

    Args:
        temp: The temperature to check.
        threshold: The threshold to check the temperature to.

    Returns:
        String: The status of the equipment.
    """
    if temp > threshold:
        return "Needs inspection"
    else:
        return "Normal"




def main() -> None:
    print("Flight Math stuff below:")

    print(f"Needs inspection: {status_checker(85.5)}")
    print(f"Needs inspection: {status_checker(75.5)}")
    print(f"Average temperature: {avg_temp(temperatures)}°C")
    print(f"Average temperature: {avg_temp([10.0, 20.0, 30.0])}°C")
    print(f"Total equipment: {total_equipment(equipment)}")
    print(f"Equipment status: {equipment_status(75.5, 70.5)}")
    print(f"Equipment status: {equipment_status(38.2, 45.5)}")

    distance = flight_math.calculate_distance(60.0, 0.5)
    speed = flight_math.calculate_speed(45.0, 0.75)
    time = flight_math.calculate_flight_time(90.0, 60.0)
    time_as_minutes = time * 60.0

    print(f"Flight distance: {distance} km")
    print(f"Flight speed: {speed} km/h")
    print(f"Flight time: {time} hours")
    print(f"Bonus Flight time: {time_as_minutes} minutes")

if __name__ == "__main__":
    main()

