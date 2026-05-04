class Plant:
    """
    Represents a plant that can grow and age over time.
    """
    def __init__(self, name, height, agee):
        """
        Initializes a new Plant instance.

        Args:
            name : The name of the plant.
            height : The current height in cm.
            agee : The current age in days.
        """
        self.name = name
        self.height = height
        self.agee = agee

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
        Retrieves the plant's current status.

        Returns:
            str: A formatted string showing name, height, and age.
        """
        agetp = self.agee
        nametp = self.name
        heighttp = self.height
        return f"{nametp.capitalize()}: {heighttp}cm, {agetp} days old"


if __name__ == "__main__":
    new_plant = Plant("Rose", 25, 30)
    print("=== Day 1 ===")
    print(new_plant.get_data())
    for i in range(6):
        new_plant.grow()
        new_plant.age()
        i += 1
    print("=== Day 7 ===")
    print(new_plant.get_data())
    print(f"Growth this week: +{i}cm")
