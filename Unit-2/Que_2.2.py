# Functional Data Pipeline & Recursive Toolkit

# Global Variable
total_operations = 0


# Fibonacci Using Recursion
def fibonacci(n):

    if n <= 0:
        return 0

    elif n == 1:
        return 1

    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Factorial Using Recursion
def factorial(n):

    if n == 0 or n == 1:
        return 1

    else:
        return n * factorial(n - 1)


# Recursive List Sum
def list_sum(numbers):

    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)

    else:
        return binary_search(arr, target, mid + 1, high)


# Default Arguments
def greet(name="Student"):

    print("Hello", name)


# Keyword Arguments
def student(name, age):

    print("Name:", name)
    print("Age:", age)


# Local and Global Scope
def operation():

    global total_operations

    local_value = 100

    total_operations += 1

    print("Local Variable:", local_value)
    print("Global Operations:", total_operations)


# Lambda, Filter and Map
def data_pipeline(numbers):

    # Remove Negative Numbers
    positive = list(filter(lambda x: x >= 0, numbers))

    # Extract Even Numbers
    even = list(filter(lambda x: x % 2 == 0, positive))

    # Square Even Numbers
    squared = list(map(lambda x: x ** 2, even))

    # Apply 10% Discount
    discounted = list(map(lambda x: x * 0.90, squared))

    print("Original List:", numbers)
    print("Positive Numbers:", positive)
    print("Even Numbers:", even)
    print("Squared Values:", squared)
    print("Discounted Values:", discounted)


# Main Menu
while True:

    print("\n===== RECURSIVE TOOLKIT =====")

    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input!")
        continue

    # Fibonacci
    if choice == 1:

        try:
            n = int(input("Enter number of terms: "))

            if n < 0:
                print("Enter a non-negative number!")
                continue

            for i in range(n):
                print(fibonacci(i), end=" ")

            print()

        except ValueError:
            print("Invalid input!")

    # Factorial
    elif choice == 2:

        try:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Factorial not defined for negative numbers!")

            else:
                print("Factorial:", factorial(n))

        except ValueError:
            print("Invalid input!")

    # Recursive List Sum
    elif choice == 3:

        try:
            numbers = list(map(int, input(
                "Enter numbers separated by spaces: "
            ).split()))

            print("Sum:", list_sum(numbers))

        except ValueError:
            print("Enter valid integers!")

    # Binary Search
    elif choice == 4:

        try:
            arr = list(map(int, input(
                "Enter sorted numbers: "
            ).split()))

            target = int(input("Enter search element: "))

            index = binary_search(
                arr, target, 0, len(arr) - 1
            )

            if index != -1:
                print("Element found at index:", index)

            else:
                print("Element not found!")

        except ValueError:
            print("Invalid input!")

    # Default Arguments
    elif choice == 5:

        greet()

        name = input("Enter your name: ")

        greet(name)

    # Keyword Arguments
    elif choice == 6:

        student(age=20, name="Priyanshu")

    # Local and Global Scope
    elif choice == 7:

        operation()

    # Data Pipeline
    elif choice == 8:

        try:
            numbers = list(map(int, input(
                "Enter numbers separated by spaces: "
            ).split()))

            data_pipeline(numbers)

        except ValueError:
            print("Enter valid numbers!")

    # Exit
    elif choice == 9:

        print("Program completed!")

        print("Total Operations:", total_operations)

        break

    else:

        print("Invalid choice!")