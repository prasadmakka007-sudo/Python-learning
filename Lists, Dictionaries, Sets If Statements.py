#List

Students = ["Prasad", "Sami", "Manohar", "Durga", "Jaleel"]
print(Students)

print(Students[0], Students[-1])

Students.append("Ajay")
print(Students)

Students.remove("Durga")
print(Students)

#Dictionary

Product = {
"Name":"i-Phone",
"Price":7000000,
"Quantity":10,
}

print(Product)

print(Product["Name"])

Product["Price"]=1000000

print(Product)

Product["Category"] = "Electronics"

print(Product)

#Sets

SetA= {1, 2, 3, 4}
SetB= {3, 4, 5, 6}

print(SetA, SetB)

print(SetA.union(SetB))

print(SetA.intersection(SetB))

SetA.add(7)

print(SetA)

#IF CONDITON

age = 17

if age < 18:
    print("You are a minor")


age = 31
if age >=18 and age < 60:
    print("You are an adult")

age = 65

if age < 18:
    print("You are a minor")

elif age >= 18 and age < 60:
    print("You are an adult")

else:
    print("You are a senior citizen")

# Combined Logic

marks = {"math": 90, "science": 75, "english": 55}

total = marks["math"] + marks["science"] + marks["english"]

print("Total:", total)

if total < 120:
    print("Fail")
else:
    print("Pass")

if marks["english"] < 40:
    print("Fail")    



    




  




