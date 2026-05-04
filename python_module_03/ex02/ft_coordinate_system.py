import math


def f_test(first_set):
    """
    Demonstrates the creation of a coordinate tuple and calculates its
    Euclidean distance from the origin (0, 0, 0).

    Args:
        first_set (list): A list containing the origin tuple at index 0
                          and the target point tuple at index 1.
    """
    print(f"Position created: {first_set[1]}")
    t1 = first_set[0]
    t2 = first_set[1]
    distance = math.sqrt((t2[0]-t1[0])**2 +
                         (t2[1]-t1[1])**2 + (t2[2]-t1[2])**2)
    print(f"Distance between {t1} and {t2}: {distance:.2f}")


def s_test(second_set):
    """
    Demonstrates parsing a coordinate string into a tuple and handling errors.

    Attempts to parse a string formatted as "x,y,z" into a tuple of integers.
    If successful, calculates the distance from the origin.
    If parsing fails (non-integer input),
    gracefully catches and prints the error.

    Args:
        second_set (list): A list containing the origin tuple at index 0
                           and the raw coordinate string at index 1.
    """
    t1 = second_set[0]
    prs = second_set[1].split(",")
    pi = []
    try:
        for p in prs:
            pi.append(int(p))
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {ValueError.__name__}, Args: ('{e}',)")
        return
    t2 = (pi[0], pi[1], pi[2])
    distance = math.sqrt((t2[0]-t1[0])**2 +
                         (t2[1]-t1[1])**2 + (t2[2]-t1[2])**2)
    print(f"Distance between {t1} and {t2}: {distance:.2f}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    f_test([(0, 0, 0), (10, 20, 5)])
    print("\n")
    print(f'Parsing coordinates: {"3,4,0"}')
    s_test([(0, 0, 0), "3,4,0"])
    print("\n")
    print(f'Parsing Invalid coordinates: {"abc,def,ghi"}')
    s_test([(0, 0, 0), "abc,def,ghi"])
    my_tuple = (3, 4, 0)
    x, y, z = my_tuple
    print("\nUnpacking demonstration:\nPlayer at ", end="")
    print(f"x={x}, y={y}, z={z}\nCoordinates: X={x}, Y={y}, Z={z}")
