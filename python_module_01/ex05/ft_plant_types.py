class Plant:
    """
    Base class representing a generic plant in the garden.
    """
    def __init__(self, name, height, age):
        """
        Initializes a new Plant instance.

        Args:
            name : The name of the plant.
            height : The height in cm.
            age : The age in days.
        """
        self.name = name.capitalize()
        self.height = height
        self.age = age

    def get_height(self):
        """
        Returns the current height of the plant.

        Returns:
            int: Height in cm.
        """
        return self.height

    def get_age(self):
        """
        Returns the current age of the plant.

        Returns:
            int: Age in days.
        """
        return self.age


class Flower(Plant):
    """
    Represents a flowering plant, inheriting from Plant.
    """
    def __init__(self, name, height, age, color):
        """
        Initializes a Flower and prints its details.

        Args:
            name : Name of the flower.
            height : Height in cm.
            age : Age in days.
            color : The color of the flower.
        """
        super().__init__(name, height, age)
        self.color = color
        print(f"{self.name} (Flower): {height}cm, {age} days, {color} color")

    def bloom(self):
        """
        Simulates the flower blooming.
        """
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    """
    Represents a tree, inheriting from Plant.
    """
    def __init__(self, name, height, age, trunk_diameter):
        """
        Initializes a Tree and prints its details.

        Args:
            name : Name of the tree.
            height : Height in cm.
            age : Age in days.
            trunk_diameter : The diameter of the trunk in cm.
        """
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        print(f"{self.name} (Tree): {self.height}cm,", end=" ")
        print(f"{self.age} days, {self.trunk_diameter}cm diameter")

    def produce_shade(self):
        """
        Simulates the tree producing shade.
        """
        print(f"{self.name} provides 78 square meters of shade")


class Vegetable(Plant):
    """
    Represents a vegetable, inheriting from Plant.
    """
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        """
        Initializes a Vegetable and prints its details and nutrition info.

        Args:
            name : Name of the vegetable.
            height : Height in cm.
            age : Age in days.
            harvest_season : The season best for harvesting.
            nutritional_value : Main vitamin or nutrient.
        """
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
        print(f"{self.name} (Vegetable): {self.height}cm,", end=" ")
        print(f"{self.age} days, {self.harvest_season} harvest")
        print(f"{self.name} is rich in {self.nutritional_value}")


def create_plant(name, height, age, type, data):
    """
    Factory function to create specific plant types based on input.

    Args:
        name : Name of the plant.
        height : Height in cm.
        age : Age in days.
        type : The type of plant ('flower', 'tree', 'vegetable').
        data : Dictionary containing type-specific attributes
                     (e.g., 'color' for flowers, 'trunk_diameter' for trees).
    """
    if __name__ != "__main__":
        print("=== Garden Plant Types ===\n")
    if type == "flower":
        fl = Flower(name, height, age, data["color"])
        fl.bloom()
    if type == "tree":
        tr = Tree(name, height, age, data["trunk_diameter"])
        tr.produce_shade()
    if type == "vegetable":
        Vegetable(name, height, age, data["season"], data["nutrition"])


if __name__ == "__main__":
    print("=== Garden Plant Types ===\n")
    create_plant("Rose", 25, 30, "flower", {"color": "red"})
    create_plant("Daisy", 12, 14, "flower", {"color": "white"})
    print("\n")
    create_plant("Oak", 25, 30, "tree", {"trunk_diameter": 70})
    create_plant("Pine", 150, 300, "tree", {"trunk_diameter": 40})
    print("\n")
    create_plant("Tomato", 25, 30, "vegetable",
                 {"season": "summer", "nutrition": "Vitamine C"})
    create_plant("Carrot", 10, 60, "vegetable",
                 {"season": "winter", "nutrition": "Vitamin A"})
