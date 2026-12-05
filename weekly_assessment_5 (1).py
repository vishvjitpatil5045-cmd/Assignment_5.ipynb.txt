# Weekly Assessment 5 - Python Functions

print("\n--- Q1: *args ---")
def add_all(*args):
    return sum(args)

print("Sum:", add_all(10, 20, 30, 40))

print("\n--- Q2: **kwargs ---")
def show_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

show_details(name="Asha", age=20, course="Python")

print("\n--- Q3: Recursive factorial ---")
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("Factorial of 5:", factorial(5))

print("\n--- Q4: Global and Local scope ---")
# A global variable is created outside functions and can be read anywhere in the file.
# A local variable is created inside a function and exists only inside that function.
x = "I am global"

def scope_demo():
    y = "I am local"
    print("Inside function:", x, "|", y)

scope_demo()
print("Outside function:", x)
print("Is y available outside?", "y" in globals())

print("\n--- Q5: Lambda sort by second element ---")
data = [(1, 50), (2, 20), (3, 40), (4, 10)]
print("Sorted:", sorted(data, key=lambda item: item[1]))

print("\n--- Q6: Filter prime numbers ---")
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

numbers = [1, 2, 3, 4, 5, 9, 11, 15, 17, 20, 23]
print("Primes:", list(filter(is_prime, numbers)))

print("\n--- Q7: Docstring ---")
# A docstring is a string written as the first statement of a function, class
# or module to describe it. At runtime, use __doc__ or help().
def greet():
    """This function prints a greeting message."""
    print("Hello!")

print(greet.__doc__)

print("\n--- Q8: Return multiple values ---")
def calculate(a, b):
    return a + b, a - b, a * b

s, d, p = calculate(10, 5)
print("Sum:", s, "Difference:", d, "Product:", p)

print("\n--- Q9: nonlocal ---")
def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
    inner()
    inner()
    print("Count:", count)

outer()

print("\n--- Q10: Decorator ---")
from functools import wraps

def starting_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting...")
        return func(*args, **kwargs)
    return wrapper

@starting_decorator
def multiply(a, b):
    return a * b

print("Result:", multiply(4, 6))
