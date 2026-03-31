def get_int(prompt):
    """
    Gets integer input with exception handling.
    """
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

def get_non_empty_string(prompt):
    """
    Gets non-empty string input.
    """
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty.")

def get_float(prompt):
    """
    Gets float input with exception handling.
    """
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a number.")