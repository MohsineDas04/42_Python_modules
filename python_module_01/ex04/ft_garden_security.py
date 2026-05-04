class SecurePlant:
    """
    Represents a plant with secure data validation to prevent corruption.
    """
    def __init__(self, name, height, age):
        """
        Initializes a new SecurePlant with safe default values.
        It sets attributes to 0 first to prevent undefined states,
        then attempts to apply the provided values via secure setters.

        Args:
            name : The name of the plant.
            height : The initial height in cm.
            age : The initial age in days.
        """
        self.name = name
        print(f"Plant created: {self.name.capitalize()}")
        self.height = 0
        self.age = 0
        self.set_height(height)
        self.set_age(age)

    def set_height(self, height):
        """
        Updates the plant's height after validating it is non-negative.

        Args:
            height : The new height value in cm.
        """
        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.height = height
            print(f"Height updated: {height}cm [OK]")

    def set_age(self, age):
        """
        Updates the plant's age after validating it is non-negative.

        Args:
            age : The new age value in days.
        """
        if age < 0:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.age = age
            print(f"Age updated: {age} days [OK]")

    def get_height(self):
        """
        Returns the current height of the plant.

        Returns:
            int: The plant's height in cm.
        """
        return self.height

    def get_age(self):
        """
        Returns the current age of the plant.

        Returns:
            int: The plant's age in days.
        """
        return self.age


def prog_run(name, height, age):
    """
    Helper function to run a security check sequence for a specific plant.

    Args:
        name : The name of the plant.
        height : The height to attempt setting.
        age : The age to attempt setting.
    """
    if __name__ != "__main__":
        print("=== Garden Security System ===")
    new_plant = SecurePlant(name, height, age)
    print(f"Current Plant: {new_plant.name}", end=" ")
    print(f"({new_plant.get_height()}cm, {new_plant.get_age()} days)")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    new_plant = SecurePlant("Rose", 25, 30)
    print(f"Current Plant: {new_plant.name}", end=" ")
    print(f"({new_plant.get_height()}cm, {new_plant.get_age()} days)")
