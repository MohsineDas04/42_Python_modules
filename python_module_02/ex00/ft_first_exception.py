def check_temperature(temp_str: str):
    """
    Validates temperature input for agricultural monitoring.

    Takes a string input, attempts to convert it to an integer, and checks
    if it falls within the safe range for plants (0-40 degrees Celsius).
    Prints appropriate error messages for invalid input or unsafe temperatures.

    Args:
        temp_str : The temperature input to validate.
    """
    print(f"Testing temperature: {temp_str}",)
    try:
        num = int(temp_str)
        if num > 40:
            print(f"Error: {num}°C is too hot for plants (max 40°C)",
                  end="\n\n")
            return
        elif num < 0:
            print(f"Error: {num}°C is too cold for plants (min 0°C)",
                  end="\n\n")
            return
        print(f"Temperature {num}°C is perfect for plants!", end="\n\n")
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number", end="\n\n")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===", end="\n\n")
    check_temperature("25")
    check_temperature("abc")
    check_temperature("100")
    check_temperature("-50")
    print("All tests completed - program didn't crash!")
