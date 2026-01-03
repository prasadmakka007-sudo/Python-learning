### Funtions with no arguments and no retrun
def greet():
    print()

greet()    

result = greet()
print(result)

###function with return value
def add(a, b):
    return a + b 
print(add(10,5))

###function with no return, directly printed
def say_hello():
    print("Hi How are you!")
say_hello()

###Function with Arguments and a Return Value
def multipy_numbers(a, b):
    return a * b
product_result = multipy_numbers(3, 7)
print("product is:", product_result)

###Subtraction
def subtract_numbers(a, b):
    return a - b
difference_result = subtract_numbers(3, 7)
print("Difference is:", difference_result)

###Division function
def divide_numbers(a, b):
    return a / b
division_result = divide_numbers(3, 7)
print("quotient is:", division_result)




numbers =[6, 7, 8, 9, 10]
for num in reversed(numbers):
    print(num)
    