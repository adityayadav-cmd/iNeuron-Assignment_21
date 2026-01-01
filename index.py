#  Write a recursive python function to print first N natural numbers.
def print_natural(n):
    if n == 0:
        return
    print_natural(n - 1)
    print(n)

print_natural(5)


# Write a recursive python function to print first N natural numbers in reverse order
def print_natural_reverse(n):
    if n == 0:
        return
    print(n)
    print_natural_reverse(n - 1)

print_natural_reverse(5)

#  Write a recursive python function to print first N odd natural numbers
def print_odd(n):
    if n == 0:
        return
    print_odd(n - 1)
    print(2 * n - 1)

print_odd(5)

# 4. Write a recursive python function to print first N odd natural numbers in reverse order
def print_odd_reverse(n):
    if n == 0:
        return
    print(2 * n - 1)
    print_odd_reverse(n - 1)

print_odd_reverse(5)


# 5. Write a recursive python function to print first N even natural numbers.
def print_even(n):
    if n == 0:
        return
    print_even(n - 1)
    print(2 * n)

print_even(5)

# 6. Write a recursive python function to print first N even natural numbers in reverse order.
def print_even_reverse(n):
    if n == 0:
        return
    print(2 * n)
    print_even_reverse(n - 1)

print_even_reverse(5)

# 7. Write a recursive python function to print squares of first N natural numbers
def print_squares(n):
    if n == 0:
        return
    print_squares(n - 1)
    print(n * n)

print_squares(5)


# 8. Write a recursive python function to print cubes of first N natural numbers
def print_cubes(n):
    if n == 0:
        return
    print_cubes(n - 1)
    print(n ** 3)

print_cubes(5)

# 9. Write a recursive python function to print first N multiples of a given number.
def print_multiples(n, num):
    if n == 0:
        return
    print_multiples(n - 1, num)
    print(n * num)

print_multiples(5, 3)

# 10. Write a recursive python function to print a number in reverse order.
def reverse_number(n):
    if n == 0:
        return
    print(n % 10, end="")
    reverse_number(n // 10)

reverse_number(1234)

# COMPLETE ASSIGNMENT 21
