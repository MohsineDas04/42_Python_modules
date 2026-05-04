class GardenError(Exception):
    """
    Base exception class for all garden-related errors.
    """
    pass


class PlantError(GardenError):
    """
    Base exception class for plant erros.
    """
    pass


class WaterError(GardenError):
    """
    Base exception class for all water errors.
    """
    pass


def plant_error_test():
    """
    Demonstrates raising and catching a specific PlantError.
    """
    try:
        print("Testing PlantError...")
        raise PlantError("The tomato plant is wilting!")
    except PlantError as err:
        print(f"Caught PlantError: {err}", end="\n\n")


def water_error_test():
    """
    Demonstrates raising and catching a specific WaterError.
    """
    try:
        print("Testing WaterError...")
        raise WaterError("Not enough water in the tank!")
    except WaterError as err:
        print(f"Caught WaterError: {err}", end="\n\n")


def test_all():
    """
    Demonstrates exception polymorphism.

    Shows that catching the parent exception (GardenError) catches
    any specific child exceptions (PlantError, WaterError).
    """
    print("Testing catching all garden errors...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as err:
        print(f"Caught a garden error: {err}")

    try:
        raise WaterError("Not enough water in the tank!")
    except GardenError as err:
        print(f"Caught a garden error: {err}", end="\n\n")

    print("All custom error types work correctly!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    plant_error_test()
    water_error_test()
    test_all()
