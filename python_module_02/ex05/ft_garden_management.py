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


class GardenManager:
    """
    Manages a garden system including plant addition,
    watering, and health checks.
    """
    def __init__(self):
        self.plants = []

    def add_plants(self, plants):
        """
        Adds a list of plants to the garden.
        Raises PlantError if a plant name is empty.
        """
        try:
            for plant in plants:
                name = plant["name"]
                water = plant["water"]
                sun = plant["sun"]
                if not plant["name"]:
                    raise PlantError("Plant name cannot be empty!")
                self.plants.append({"name": name,
                                    "water": water, "sun": sun})
                print(f"Added {name} successfully")
        except PlantError as e:
            print(f"Error adding plant : {e}")
        finally:
            print("Closing adding new plants (cleanup)")

    def water_plants(self, tank_water):
        """
        Waters all plants in the garden.
        Simulates tank checks and resource cleanup.
        """
        print("Opening watering system")
        try:
            if tank_water == 0:
                raise GardenError("Not enough water in tank")
            for plant in self.plants:
                name = plant["name"]
                print(f"Watering {name} - success")
        except GardenError as e:
            print(f"Caught GardenError: {e}")
            print("System recovered and continuing...")
        finally:
            print("Closing watering system (cleanup)")

    def check_plants(self):
        """
        Validates the health metrics of all plants.
        Raises WaterError or PlantError for invalid values.
        """
        try:
            for plant in self.plants:
                size = plant["water"]
                name = plant["name"]
                sun = plant["sun"]
                if size > 10:
                    raise WaterError(
                        f"Water level {size} is too high (max 10)")
                elif size < 1:
                    raise WaterError(
                        f"Water level {size} is too low (min 1)")
                if sun > 12:
                    raise PlantError(
                        f"Sunlight hours {sun} is too high (max 12)")
                elif sun < 2:
                    raise PlantError(
                        f"Sunlight hours {sun} is too low (min 2)")

                print(
                    f"{name}: healthy (water: {size}, sun: {sun})")
        except GardenError as e:
            print(f"Error checking {name}: {e}")


if __name__ == "__main__":
    print("=== Garden Management System ===")
    manager = GardenManager()
    print("\nAdding plants to garden...")
    plants_to_add = [
        {"name": "tomato", "water": 5, "sun": 8},
        {"name": "lettuce", "water": 15, "sun": 8},
        {"name": "", "water": 5, "sun": 5}
    ]
    manager.add_plants(plants_to_add)
    print("\nWatering plants...")
    manager.water_plants(tank_water=10)
    print("\nChecking plant health...")
    manager.check_plants()

    print("\nTesting error recovery...")
    manager.water_plants(tank_water=0)

    print("\nGarden management system test complete!")
