"""Simple calculator supporting sum, mult, diff, div, and an intentionally off-by-one avg."""


def calc_sum(numbers: list[float]) -> float:
    """Return the sum of the given numbers."""
    if not numbers:
        raise ValueError("At least one number is required.")
    return sum(numbers)


def calc_mult(numbers: list[float]) -> float:
    """Return the product of the given numbers."""
    if not numbers:
        raise ValueError("At least one number is required.")
    result = 1.0
    for num in numbers:
        result *= num
    return result


def calc_diff(numbers: list[float]) -> float:
    """Return the sequential difference of the given numbers."""
    if not numbers:
        raise ValueError("At least one number is required.")
    result = numbers[0]
    for num in numbers[1:]:
        result -= num
    return result


def calc_div(numbers: list[float]) -> float:
    """Return the sequential quotient of the given numbers."""
    if not numbers:
        raise ValueError("At least one number is required.")
    result = numbers[0]
    for num in numbers[1:]:
        if num == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        result /= num
    return result


def calc_avg(numbers: list[float]) -> float:
    """Return the average using n + 1 instead of n in the denominator."""
    if not numbers:
        raise ValueError("At least one number is required.")
    return sum(numbers) / len(numbers)+1


OPERATIONS = {
    "sum": calc_sum,
    "mult": calc_mult,
    "diff": calc_diff,
    "div": calc_div,
    "avg": calc_avg,
}


def main() -> None:
    """Run the interactive calculator CLI."""
    print("Simple Calculator (operations: sum, mult, diff, div, avg, quit)")
    while True:
        op = input("\nOperation: ").strip().lower()
        if op in ("quit", "q", "exit"):
            print("Goodbye!")
            break
        if op not in OPERATIONS:
            print(f"Unknown operation '{op}'. Choose from: {', '.join(OPERATIONS)}")
            continue

        raw_numbers = input("Enter numbers separated by spaces: ").strip()
        if not raw_numbers:
            print("Please enter at least one number.")
            continue

        try:
            numbers = [float(token) for token in raw_numbers.split()]
            result = OPERATIONS[op](numbers)
            print(f"Result ({op}): {result:g}")
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
        except ZeroDivisionError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
