class Plant:
    """
    Represents a plant created by the factory.
    """
    def __init__(self, name, height, agee):
        """
        Initializes a plant and prints its creation details.

        Args:
            name (str): The name of the plant.
            height (int): The initial height in cm.
            agee (int): The initial age in days.
        """
        self.name = name
        self.height = height
        self.agee = agee
        print(f"Created: {self.name} ({self.height}cm, {self.agee} days)")

    def grow(self):
        """
        Increases the plant's height by 1 cm.
        """
        self.height += 1

    def age(self):
        """
        Increases the plant's age by 1 day.
        """
        self.agee += 1

    def get_data(self):
        """
        Formats the plant's current data.

        Returns:
            str: A string describing the plant's name, height, and age.
        """
        return (
            f"{self.name.capitalize()} ({self.height}cm, {self.agee} days)"
            )


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    names = [
        {"name": "Rose", "height": 25, "age": 30},
        {"name": "Oak", "height": 200, "age": 365},
        {"name": "Cactus", "height": 5, "age": 90},
        {"name": "Sunflower", "height": 80, "age": 45},
        {"name": "Fern", "height": 15, "age": 120}
    ]
    new_plants = []
    for i in range(5):
        new_plants.append(
            Plant(names[i]["name"], names[i]["height"], names[i]["age"])
            )
    print(f"Total plants created: {i + 1}")
