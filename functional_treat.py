"""Functional Treat
A simple menu-driven data analyzer and transformer for 1D and 2D lists.
"""

DATA = []
DATASET_SUMMARY = {}


def parse_1d_numbers(text):
    """Convert a space-separated string into a list of integers."""
    return [int(value) for value in text.split()]


def parse_2d_numbers(text):
    """Convert a semicolon-separated string into a nested list of integers."""
    rows = []
    for row_text in text.split(";"):
        row_text = row_text.strip()
        if row_text:
            rows.append([int(value) for value in row_text.split()])
    return rows


def flatten_data(data):
    """Return a flat list from either 1D or 2D list input."""
    if not data:
        return []
    if isinstance(data[0], list):
        return [item for row in data for item in row]
    return data[:]


def input_data():
    global DATA

    print("\nChoose data type:")
    print("1. 1D list")
    print("2. 2D list")
    data_type = input("Enter your choice: ").strip()

    print("\nChoose input method:")
    print("1. Manual input")
    print("2. Sample data")
    input_method = input("Enter your choice: ").strip()

    if data_type == "1":
        if input_method == "2":
            DATA = [34, 12, 56, 78, 43, 21, 90]
        else:
            raw = input("Enter numbers separated by spaces: ")
            DATA = parse_1d_numbers(raw)
    elif data_type == "2":
        if input_method == "2":
            DATA = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        else:
            print("Enter rows separated by semicolons.")
            print("Example: 1 2 3; 4 5 6; 7 8 9")
            raw = input("Enter your 2D list: ")
            DATA = parse_2d_numbers(raw)
    else:
        print("Invalid choice. Keeping the current data.")
        return

    print("Data has been stored successfully!")


def show_data_summary():
    """Display basic statistics using built-in functions."""
    values = flatten_data(DATA)
    print(values)
    if not values:
        print("\nNo data found. Please input data first.")
        return

    print("\nData Summary:")
    print(f"- Total elements: {len(values)}")
    print(f"- Minimum value: {min(values)}")
    print(f"- Maximum value: {max(values)}")
    print(f"- Sum of all values: {sum(values)}")


def average(values):
    """Return the average of a list of numbers."""
    return sum(values) / len(values) if values else 0


def find_duplicates(values):
    """Return a sorted list of duplicate values."""
    seen = set()
    duplicates = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        else:
            seen.add(value)
    return sorted(duplicates)


def unique_values(values):
    """Return a sorted list of unique values."""
    return sorted(set(values))


def show_unique_and_duplicates():
    """Display unique values and duplicates for the current data."""
    values = flatten_data(DATA)
    if not values:
        print("\nNo data found. Please input data first.")
        return

    print("\nUnique Values:")
    print(unique_values(values))

    print("Duplicate Values:")
    duplicates = find_duplicates(values)
    print(duplicates if duplicates else "None")


def factorial(number):
    """Calculate factorial using recursion."""
    if number < 0:
        return None
    if number in (0, 1):
        return 1
    return number * factorial(number - 1)


def fibonacci(number):
    """Return the nth Fibonacci number using recursion."""
    if number < 0:
        return None
    if number in (0, 1):
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


def recursive_menu():
    """Show a small recursion menu for factorial or Fibonacci."""
    print("\nRecursive Options:")
    print("1. Factorial")
    print("2. Fibonacci")
    choice = input("Enter your choice: ").strip()
    number = int(input("Enter a number: "))

    if choice == "1":
        result = factorial(number)
        if result is None:
            print("Please enter a non-negative number.")
        else:
            print(f"Factorial of {number} is: {result}")
    elif choice == "2":
        result = fibonacci(number)
        if result is None:
            print("Please enter a non-negative number.")
        else:
            print(f"Fibonacci number at position {number} is: {result}")
    else:
        print("Invalid choice.")


def filter_data_by_threshold():
    """Filter values using lambda, map, and filter."""
    values = flatten_data(DATA)
    if not values:
        print("\nNo data found. Please input data first.")
        return

    threshold = int(input("Enter a threshold value: "))
    filtered = list(filter(lambda value: value >= threshold,values))
    # expain the above line of code in detail
    # The line of code uses the `filter` function along with a `lambda` function to create a new list called `filtered`. Here's a breakdown of how it works:
    # - `filter` is a built-in function that takes two arguments: a function and an iterable.
    # - `lambda value: value >= threshold` is an anonymous function that takes a single argument `value` and returns `True` if `value` is greater than or equal to `threshold`, otherwise it returns `False`.
    # - The `filter` function applies the `lambda` function to each element in the `values` iterable and keeps only those elements for which the function returns `True`.
    print(f"\nFiltered Data (values >= {threshold}):")
    print(filtered if filtered else "None")


def sort_data():
    """Sort the current data in ascending or descending order."""
    global DATA

    if not DATA:
        print("\nNo data found. Please input data first.")
        return

    print("\nChoose sorting option:")
    print("1. Ascending")
    print("2. Descending")
    choice = input("Enter your choice: ").strip()

    if isinstance(DATA[0], list):
        sorted_rows = [sorted(row, reverse=(choice == "2")) for row in DATA]
        DATA = sorted_rows
        print("\nSorted 2D Data:")
        display_2d_data(DATA)
    else:
        DATA.sort(reverse=(choice == "2"))
        print("\nSorted Data:")
        print(DATA)


def dataset_statistics():
    """Return minimum, maximum, total, and average values."""
    values = flatten_data(DATA)
    if not values:
        return None, None, None, None
    return min(values), max(values), sum(values), average(values)


def store_dataset_summary():
    """Store a small summary in a global variable."""
    global DATASET_SUMMARY
    values = flatten_data(DATA)
    if not values:
        DATASET_SUMMARY = {}
        return

    DATASET_SUMMARY = {
        "count": len(values),
        "total": sum(values),
        "average": average(values),
    }


def show_dataset_statistics():
    """Display the values returned from a function with multiple return values."""
    stats = dataset_statistics()
    if stats[0] is None:
        print("\nNo data found. Please input data first.")
        return

    minimum, maximum, total, avg = stats
    print("\nDataset Statistics:")
    print(f"- Minimum value: {minimum}")
    print(f"- Maximum value: {maximum}")
    print(f"- Sum of all values: {total}")
    print(f"- Average value: {avg:.2f}")


def display_2d_data(data):
    """Print a 2D list in a simple grid format."""
    for row in data:
        print(" ".join(str(value) for value in row))


def show_current_data():
    """Display the current data exactly as it is stored."""
    if not DATA:
        print("\nNo data stored yet.")
        return

    print("\nCurrent Data:")
    if isinstance(DATA[0], list):
        display_2d_data(DATA)
    else:
        print(DATA)


def show_docstring_info():
    """Display short descriptions from function docstrings."""
    functions = [input_data, show_data_summary, recursive_menu, filter_data_by_threshold, sort_data]
    print("\nProgram Helper:")
    for func in functions:
        print(f"- {func.__name__}: {func.__doc__}")


def main():
    """Run the main program loop."""
    store_dataset_summary()
    while True:
        print("\nWelcome to the Data Analyzer and Transformer Program")
        print("\nMain Menu:")
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Recursive Calculation")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Show Unique and Duplicate Values")
        print("8. Show Current Data")
        print("9. Show Function Help")
        print("10. Exit Program")

        choice = input("Please enter your choice: ").strip()

        if choice == "1":
            input_data()
            store_dataset_summary()
        elif choice == "2":
            show_data_summary()
        elif choice == "3":
            recursive_menu()
        elif choice == "4":
            filter_data_by_threshold()
        elif choice == "5":
            sort_data()
            store_dataset_summary()
        elif choice == "6":
            show_dataset_statistics()
        elif choice == "7":
            show_unique_and_duplicates()
        elif choice == "8":
            show_current_data()
        elif choice == "9":
            show_docstring_info()
        elif choice == "10":
            print("\nThank you for using the Data Analyzer and Transformer Program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
