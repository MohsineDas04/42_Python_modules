import alchemy as al

print("Testing wite direct module access")
try:
    print("testing create_fire : ", end="")
    print(al.elements.create_fire())
except AttributeError:
    print("Attribute Error - not exposed")


try:
    print("testing create_water : ", end="")
    print(al.elements.create_water())
except AttributeError:
    print("Attribute Error - not exposed")


try:
    print("testing create_earth : ", end="")
    print(al.elements.create_earth())
except AttributeError:
    print("Attribute Error - not exposed")


try:
    print("testing create_air : ", end="")
    print(al.elements.create_air())
    print()
except AttributeError:
    print("Attribute Error - not exposed\n")


print("testing package-level access (controlled by __init__.py):")
try:
    print("testing create_fire : ", end="")
    print(al.create_fire())
except AttributeError:
    print("Attribute Error - not exposed")


try:
    print("testing create_water : ", end="")
    print(al.create_water())
except AttributeError:
    print("Attribute Error - not exposed")


try:
    print("testing create_earth : ", end="")
    print(al.create_earth())
except AttributeError:
    print("Attribute Error - not exposed")


try:
    print("testing create_air : ", end="")
    print(al.create_air())
    print()
except AttributeError:
    print("Attribute Error - not exposed\n")

print(
    f"Package metadata: \nVersion: {al.__version__}\nAuthor: {al.__author__}"
)
