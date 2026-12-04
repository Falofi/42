import sys


def main() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) == 1:
        print("No arguments provided!")
    else:
        print_arguments()
    print(f"Total arguments: {len(sys.argv)}")


def print_arguments() -> None:
    i = 1
    print(f"Arguments received: {len(sys.argv) - 1}")
    while i < len(sys.argv):
        print(f"Argument {i}: {sys.argv[i]}")
        i += 1


if __name__ == "__main__":
    main()
