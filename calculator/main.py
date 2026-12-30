from operations import add, subtract


def main():
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))

    print(f"Sum: {add(first, second)}")
    print(f"Difference: {subtract(first, second)}")


if __name__ == "__main__":
    main()
