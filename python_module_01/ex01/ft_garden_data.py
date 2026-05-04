class Plant:
    """
    blueprint for creating plants
    """
    def __init__(self, name, height, age):
        """
        constructor that assigns
        the values to the objects we're creating
        """
        self.name = name
        self.height = height
        self.age = age

    def print_data(self):
        """
        Prints data of the plant
        """
        print(
            f"{self.name.capitalize()}: {self.height}cm, {self.age} days old"
            )


def prog_run(name, height, age):
    """
    function that creates
    a plant by using the class

    name: name of the plant
    height: height of the plant
    age: age of the plant
    """
    if __name__ != "__main__":
        print("=== Garden Plant Registry ===")
    new_plant = Plant(name, height, age)
    new_plant.print_data()


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    prog_run("Rose", 25, 30)
    prog_run("Sunflower", 80, 45)
    prog_run("Cactus", 15, 120)
