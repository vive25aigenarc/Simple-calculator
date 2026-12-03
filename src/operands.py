from math import sqrt, factorial, log10


class base:
    def addition(a, b):
        return a + b


    def subtraction(a, b):
        return a - b


    def multiplication(a, b):
        return a * b


    def division(a, b):
        if b == 0:
            print("Cannot divide by zero!")
            return -1

        return a / b
        

    def power(a, b):
        return a ** b



class complex:
    def square_root(a):
        if a < 0:
            print("Cannot calculate square root of negative number!")
            return -1

        return sqrt(a)


    def percentage(a, b):
        return (a * b) / 100


    def factorial(a):
        if a < 0 or not a.is_integer():
            print("Enter a non-negative integer!")
            return -1

        return factorial(int(a))


    def logarithm(a):
        if a <= 0:
            print("Logarithm requires a positive number!")
            return -1

        return log10(a)