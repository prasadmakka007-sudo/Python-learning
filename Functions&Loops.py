#For loop

for i in range(1,20):
    print(i)

if i % 2 == 0:
    print(i)    

#While loop

num = 10

while num >=1:
    print(num)
    num = num - 1

#Loop + Condition   

nums = [3, 10, 15, 8, 21, 4]

for num in nums:
    if num > 10:
        print(num)

#Basic Function

def greet(name):
    print(f"Hello, {name}! Welcome to Python.")
greet("Prasad")   

#Function With Return Value 

a=10
b=15
print(a+b)