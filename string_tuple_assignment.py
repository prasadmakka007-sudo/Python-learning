name = ("Python Programing") ###created a sting
print(name)
print(type(name))

print("First character:", name[0])  ###printed first character

print("last charactr:", name[16])  ###printed last character

print("leanth of the string:", len(name))   ###Leangth of the string

print (name[2:6])

print(name.upper())  ###upper case

print(name.lower()) ###Lower case

print(name.title())  ###Title case

print(name.count('g')) ###count G how many times repeated 

name = ("Python Programing")

new_name = ("Programing", "Language")  ###changeing name 

print(name)

new_name = name.replace("Programimg", "language")

print(new_name)

text = "Data Analyst"

print(text)

new_text = text.replace("Analyst", "Analytics") ###changing name

print(new_text)

new_name = name.replace("Programing", "Language")

####string slicing and Indexing

Text = "Learning python is fun!"

print(Text)

print(Text[0:7]) ###printing character 0 to 7

print(Text[-4:]) ###print last 4 characters

print("reversed:", Text[::-1]) ###Reverse the string 

print(Text[9:15])

word = "Python"
result = word+ " "+ "Rocks"
print(result)   ###Combining the Two words


####String method Practice

quote = "Practice makes a man perfect!" ##create a string by given

print(quote)

result = quote.strip() ##removed extra spaces
print(result)

result = quote.startswith("Practice") ##checked start with practice
print(result)

result = quote.replace("man", "person")  ##Replaced man with person
print(result)

words = quote.split() ###Split the string into a list of words.
print(words)

result = '-'.join(words) ##joined the list back into a single
print(result)


#TUPLE BASICS

Fruits = ("apple", "banana", "cherry", "mango")
print(Fruits)

print("First element:", Fruits[0])  ##printed first element

print(Fruits[2:3])   ##printed second and third elements

#Tuples are immutable we can't change or remove in this 

my_tuple = (1,2,(3,4,5),6)
print(my_tuple)
print(my_tuple[2][1])  ###Accessed  the number 4 using index

#Tuple operations
t1= (1,2,3)
t2= (4,5,6)
result = t1+t2

print(result)  ###Contanated two tuples

my_tuple = ('Hi')
result = my_tuple*3
print(result)          ###Repeated a tuple 3 times

Numbers = (2,4,6,8,10)
print(5 in Numbers)   ###Checked 5 in or not in tuple

Number = (12, 45, 23, 67, 34)
print("Length:",len(Number))
print("Maximum:",max(Number))
print("Minimum:",min(Number))   ###checked length,Maximum and Minimum.

animals = ('cat', 'dog', 'rabbit', 'dog')
print(animals)
count_dog = animals.count('dog')            ##count of dogs
print("count of 'dog':", count_dog)
index_rabbit = animals.index('rabbit')      ##index of rabbit
print("index of 'rabbit':",index_rabbit)

my_list = list(Numbers)

print(my_list)

my_list.append(12)

print(my_list)  

Numbers = tuple(my_list)
print(Numbers)   ###converted tuple as list and add a element and returned it as tuple

Course = ("Data_Analytics")
print(Course)
vowels = "aeiouAEIOU"   ###Defined vowels
vowel_count = sum(1 for ch in Course if ch in vowels)
Word_count = len(Course.split())  ### Count total vowels

print("Total number of vowels:", vowel_count)

print("Total number of words:", Word_count)

A1 = (10, 20)
A2 = (30, 40)

print("Before swapping:")
print("t1 =", t1)
print("t2 =", t2)

t1, t2 = t2, t1

print("\nAfter swapping:")
print("t1 =", t1)
print("t2 =", t2)           ###Swapped two tuples