def prog_run(plant, height, age):
    """
    Runs the progrram, creates the plants
    and prints they're attributes
    """
    print("=== Welcome to My Garden ===")
    plant = plant
    height = height
    age = age
    print(f"Plant: {plant.capitalize()}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print("=== End of Program ===")


if __name__ == "__main__":
    prog_run("Rose", 25, 30)
