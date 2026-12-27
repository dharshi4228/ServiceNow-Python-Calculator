import sys
from decimal import Decimal, InvalidOperation

def main():
    values = sys.argv[1:] or [input("Enter A: "), input("Enter B: ")]

    try:
        a, b = map(Decimal, values)
    except (ValueError, InvalidOperation):
        sys.exit("Error: please provide exactly two numbers")

    print(f"Sum of {a} and {b} is {a + b}")

if __name__ == "__main__":
    main()
