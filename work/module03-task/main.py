from calculator import Calculator


def main():
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))

    print(f"Sum: {Calculator.add(first, second)}")
    print(f"Difference: {Calculator.subtract(first, second)}")
    print(f"Product: {Calculator.multiply(first, second)}")


if __name__ == "__main__":
    main()
