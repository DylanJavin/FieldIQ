def total_components(components: list[dict]) -> int:
    """Total number of components inspection.

    Args:
        components (list[dict]): List of components inspection.

    Returns:
        int: Number of components inspection."""

    total = 0

    for component in components:
        total += 1

    return total

def average_temperature(components: list[dict]) -> float:
    """Calculate average temperature over all component's inspection.

    Args:
        components (list[dict]): List of components inspection.

    Returns:
        float: Average temperature over all component's inspection."""
    temperatures = []

    for component in components:
        temperatures.append(component["temperature_c"])

    return sum(temperatures) / len(temperatures)

def highest_temperature(components: list[dict]) -> float:
    """Calculate the highest temperature over all component's inspection.

    Args:
        components (list[dict]): List of components inspection.

    Returns:
        float: Highest temperature over all component's inspection."""
    temperatures = []

    for component in components:
        temperatures.append(component["temperature_c"])

    return max(temperatures)

def lowest_temperature(components: list[dict]) -> float:
    """Calculate the lowest temperature over all component's inspection.

        Args:
            components (list[dict]): List of components inspection.

        Returns:
            float: Lowest temperature over all component's inspection."""
    temperatures = []

    for component in components:
        temperatures.append(component["temperature_c"])

    return min(temperatures)

def total_operating_hours(components: list[dict]) -> float:
    """Calculate the total operating hours over all component's inspection.

    Args:
        components (list[dict]): List of components inspection.

    Returns:
        float: Total operating hours over all component's."""
    total = 0

    for component in components:
        total += component["operating_hours"]
    return total


def temperature_range(components: list[dict]) -> float:
    """Calculate the temperature range over all component's inspection.

    Args:
        components (list[dict]): List of components inspection.

    Returns:
        float: Temperature range over all component's inspection."""
    max_temp = highest_temperature(components)
    min_temp = lowest_temperature(components)

    return max_temp - min_temp