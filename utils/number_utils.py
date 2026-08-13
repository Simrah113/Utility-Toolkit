def is_even(number):
    return number % 2 == 0

def is_odd(number):
    return number % 2 != 0

def is_prime(number):
    if number < 2:
        return False

    for i in range(2,number):
        if number % i == 0:
            return False
    return True

def find_max(numbers):
    return max(numbers)   


def find_min(numbers):
    return min(numbers)
