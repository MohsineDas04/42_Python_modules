def check_plant_health(plant_name, water_level, sunlight_hours):
    """
    Validates a plant's health metrics.

    Enforces strict rules for plant care:
    - Name must not be empty.
    - Water level must be between 1 and 10.
    - Sunlight hours must be between 2 and 12.

    Raises and catches a ValueError if any metric is invalid.
    """
    try:
        if not plant_name:
            raise ValueError("Plant name cannot be empty!")
        if water_level > 10:
            raise ValueError(f"Water level {water_level} is too high (max 10)")

        if water_level < 1:
            raise ValueError(f"Water level {water_level} is too low (min 1)")

        if sunlight_hours > 12:
            raise ValueError(
                f"Sunlight hours {sunlight_hours} is too high (max 12)")

        if sunlight_hours < 2:
            raise ValueError(
                f"Sunlight hours {sunlight_hours} is too low (min 2)")

        print(f"Plant '{plant_name}' is healthy!\n")

    except ValueError as e:
        print(f"Error: {e}\n")


def test_plant_checks():
    """
    Runs a series of tests to verify the validator's error handling.
    """
    print("Testing good values...")
    check_plant_health("tomato", 8, 8)
    print("Testing empty plant name..")
    check_plant_health("", 8, 8)
    print("Testing bad water level...")
    check_plant_health("tomato", 15, 8)
    print("Testing bad sunlight hours...")
    check_plant_health("tomato", 8, 0)
    print("All error raising tests completed!")


if __name__ == "__main__":
    print("=== Garden Plant Health Checker ===\n")
    test_plant_checks()
