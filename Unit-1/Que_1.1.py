while True:

    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    # Option 1: Prime Check and Prime Factors
    if choice == 1:

        try:
            n = int(input("Enter a positive number: "))
        except ValueError:
            print("Invalid number!")
            continue

        if n <= 0:
            print("Enter a positive number.")
            continue

        prime = True

        if n <= 1:
            prime = False
        else:
            for i in range(2, int(n ** 0.5) + 1):
                if n % i == 0:
                    prime = False
                    break

        if prime:
            print(n, "is a Prime Number")
        else:
            print(n, "is not a Prime Number")

        print("Prime Factors:")

        num = n
        i = 2

        while i * i <= num:
            if num % i == 0:
                print(i, end=" ")
                num = num // i
            else:
                i += 1

        if num > 1:
            print(num, end=" ")

        print()

    # Option 2: Armstrong and Palindrome
    elif choice == 2:

        try:
            n = int(input("Enter a number: "))
        except ValueError:
            print("Invalid number!")
            continue

        temp = abs(n)
        total = 0
        digits = len(str(temp))

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if n >= 0 and total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        if str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    # Option 3: GCD and LCM
    elif choice == 3:

        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
        except ValueError:
            print("Invalid input!")
            continue

        x = abs(a)
        y = abs(b)

        while b != 0:
            a, b = b, a % b

        gcd = abs(a)

        if x == 0 or y == 0:
            lcm = 0
        else:
            lcm = (x * y) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    # Option 4: Numeric Pyramid
    elif choice == 4:

        try:
            rows = int(input("Enter number of rows: "))
        except ValueError:
            print("Invalid input!")
            continue

        if rows <= 0:
            print("Enter positive rows.")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    # Option 5: Future Option
    elif choice == 5:
        print("Future option coming soon!")
        pass

    # Option 6: Exit
    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
        continue