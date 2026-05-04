import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    args = sys.argv
    argl = len(args)
    if argl < 2:
        print("No arguments provided!")
        print(f"Program name: {args[0]}")
    else:
        print(f"Program name: {args[0]}")
        print(f"Arguments received: {argl - 1}")
        i = 1
        for arg in args[1:]:
            print(f"Argument {i}: {arg}")
            i += 1
    print(f"Total arguments: {argl}", end="\n\n")
