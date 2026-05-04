try:
    import alchemy.elements

    print("Method 1 - Full module import:")
    print("calling through : ")
    print("alchemy.elements.create_fire() : ", end="")
    print(alchemy.elements.create_fire())
    print()
except Exception as e:
    print(e)
    print()


try:
    from alchemy.elements import create_water

    print("Method 2 - Specific function import:")
    print("calling through : ")
    print("create_water() : ", end="")
    print(create_water())
    print()
except Exception as e:
    print(e)
    print()

try:
    from alchemy.potions import healing_potion as heal

    print("Method 3 - Aliased import:")
    print("calling through : ")
    print("heal() : ", end="")
    print(heal())
    print()
except Exception as e:
    print(e)
    print()


try:
    from alchemy.potions import strength_potion, wisdom_potion, create_water

    print("Method 4 - Multiple imports:")
    print("calling through : ")
    print("create_water() : ", end="")
    print(create_water())
    print("strength_potion() : ", end="")
    print(strength_potion())
    print("wisdom_potion() : ", end="")
    print(wisdom_potion())
    print()
except Exception as e:
    print(e)
    print()

print("All import transmutation methods mastered!")
