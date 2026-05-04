def water_plants(plant_list):
    """
    Simulates a watering system to demonstrate resource cleanup.

    Iterates through a list of plants. If an invalid plant (non-string)
    is encountered, the specific error is caught and handled.
    Crucially, the 'finally' block ensures the system closes safely
    regardless of whether the operation succeeded or failed.
    """
    lend = ""
    print("Opening watering system")
    try:
        for plant in plant_list:
            print("Watering " + plant)
    except TypeError:
        print("Error: Cannot water None - invalid plant!")
        lend = "\n"
        return
    finally:
        print("Closing watering system (cleanup)")
        print(f"{lend}", end="")

    print("Watering completed successfully!", end="\n\n")


def test_watering_system():
    """
    Validates the watering system's error handling and cleanup.

    Runs two test cases:
    1. A valid list (success path).
    2. A list containing None (failure path), ensuring cleanup still occurs.
    """
    print("Testing normal watering...")
    water_plants(["tomato", "lettuce", "carrots"])
    print("Testing with error...")
    water_plants(["tomato", None, "Cucumber"])


if __name__ == "__main__":
    print("=== Garden Watering System ===", end="\n\n")
    test_watering_system()
    print("Cleanup always happens, even with errors!")
