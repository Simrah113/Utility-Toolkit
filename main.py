from utils.calculator import add, subtract, multiply, divide
from utils.text_utils import uppercase, lowercase, count_characters, reverse_text
from utils.number_utils import is_even, is_prime, find_max, find_min


def calculator_menu():
    print("\n===== CALCULATOR =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    calc_choice = input("Enter your choice: ")

    if calc_choice == "1":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = add(a, b)
        print("Result:", result)

    elif calc_choice == "2":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = subtract(a, b)
        print("Result:", result)

    elif calc_choice == "3":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = multiply(a, b)
        print("Result:", result)

    elif calc_choice == "4":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = divide(a, b)
        print("Result:", result)

    else:
        print("Invalid calculator choice!")


def text_menu():
    print("\n===== TEXT UTILITIES =====")
    print("1. Uppercase")
    print("2. Lowercase")
    print("3. Count Characters")
    print("4. Reverse Text")

    text_choice = input("Enter your choice: ")

    if text_choice == "1":
        text = input("Enter text: ")
        result = uppercase(text)
        print("Result:", result)

    elif text_choice == "2":
        text = input("Enter text: ")
        result = lowercase(text)
        print("Result:", result)

    elif text_choice == "3":
        text = input("Enter text: ")
        result = count_characters(text)
        print("Result:", result)

    elif text_choice == "4":
        text = input("Enter text: ")
        result = reverse_text(text)
        print("Result:", result)

    else:
        print("Invalid text choice!")


def number_menu():
    print("\n===== NUMBER UTILITIES =====")
    print("1. Even/Odd")
    print("2. Prime Check")
    print("3. Maximum")
    print("4. Minimum")

    number_choice = input("Enter your choice: ")

    if number_choice == "1":
        number = int(input("Enter a number: "))

        if is_even(number):
            print("Even")
        else:
            print("Odd")

    elif number_choice == "2":
        number = int(input("Enter a number: "))

        if is_prime(number):
            print("Prime")
        else:
            print("Not Prime")

    elif number_choice == "3":
        numbers = input("Enter numbers separated by spaces: ")
        numbers = [int(num) for num in numbers.split()]

        result = find_max(numbers)
        print("Maximum:", result)

    elif number_choice == "4":
        numbers = input("Enter numbers separated by spaces: ")
        numbers = [int(num) for num in numbers.split()]

        result = find_min(numbers)
        print("Minimum:", result)

    else:
        print("Invalid number choice!")


def main_menu():
    while True:
        print("\n===== UTILITY TOOLKIT =====")
        print("1. Calculator")
        print("2. Text Utilities")
        print("3. Number Utilities")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator_menu()

        elif choice == "2":
            text_menu()

        elif choice == "3":
            number_menu()

        elif choice == "4":
            print("Thank you for using Utility Toolkit!")
            break

        else:
            print("Invalid choice!")


main_menu()