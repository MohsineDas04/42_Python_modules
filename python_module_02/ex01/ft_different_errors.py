def garden_operations():
    """
    Demonstrates the handling of specific Python exception types.

    Intentionally triggers and handles four distinct exception types:
    - ValueError: For invalid data conversions
    - ZeroDivisionError: For invalid mathematical operations
    - FileNotFoundError: For missing file resources
    - KeyError: For accessing missing dictionary keys
    """
    try:
        print("Testing ValueError...")
        a = "aaa"
        int(a)
    except ValueError as err:
        print(f"Caught ValueError: {err}")
    print("\n")
    try:
        print("Testing ZeroDivisionError...")
        result = 10 / 0
        print(f"{result}")
    except ZeroDivisionError as err:
        print(f"Caught ZeroDivisionError: {err}")
    print("\n")
    try:
        print("Testing FileNotFoundError...")
        filename = "test.txt"
        with open(filename, 'r') as f:
            content = f.read()
            print(f"{content}")
    except FileNotFoundError as err:
        print(f"Caught FileNotFoundError: {err}")
    print("\n")
    try:
        print("Testing KeyError...")
        plant_data = {"plant": "Rose", "height": 25, "age": 15}
        print(plant_data["type"])
    except KeyError as err:
        print(f"Caught KeyError: {err}", end="\n\n")


def test_error_types():
    """
    Demonstrates handling multiple exception types with a single handler.

    Uses a tuple of exception classes in the except block to catch
    any one of several potential errors that might occur in the try block.
    """
    print("Testing multiple errors together...")
    try:
        a = "aaa"
        int(a)

        result = 10 / 0
        print(f"{result}")

        filename = "test.txt"
        with open(filename, 'r') as f:
            content = f.read()
            print(f"{content}")

        plant_data = {"plant": "Rose", "height": 25, "age": 15}
        print(plant_data["type"])
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError) as err:
        print(f"Caught an error: {err}")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    garden_operations()
    test_error_types()
