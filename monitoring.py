def status_checker(temperature: float, threshold:float) -> bool:
    """Sets the logic behind the status checker.

    Args:
        temperature: Temperature in degrees Celsius.
        threshold: Threshold in degrees Celsius.

    Returns:
        bool: True if the temperature is above the threshold, False otherwise."""

    return temperature > threshold

def component_status(component: dict) -> str:
    """Determine the status of the component.

    Args:
        component: Dictionary containing information about the component.

    Returns:
        str: Status of the component."""

    temperature = component["temperature_c"]
    threshold = component["temperature_threshold_c"]

    if status_checker(temperature, threshold):
        status = "Needs inspection"
    else:
        status = "Normal"
    return status

def count_inspections(components: list[dict]) -> int:
    """Count components requiring inspection.

    Args:
        components: List of component dictionaries.

    Returns:
        int: Number of components needing inspection."""

    count = 0
    for component in components:
        status = component_status(component)
        if status == "Needs inspection":
            count += 1
    return count