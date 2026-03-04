# ------------------------------------------------------------
# Python Tutorial Notes
# This file contains example snippets and notes organized by topic.
# Below is a table of contents (non‑starred topics only) to help
# anyone browsing the workspace understand the flow of the lessons.
#
#   • Variables and Data Types
#   • Type Casting
#   • User Input
#   • Arithmetic & Math
#   • If Statements
#   • Logical Operators
#   • Conditional Expressions
#   • String Methods
#   • String Indexing
#   • Format Specifiers
#   • While Loops
#   • For Loops
#   • Nested Loops
#   • Lists, Sets, and Tuples
#   • 2D Collections
#   • Dictionaries
#   • Random Numbers
#   • Functions
#   • Default Arguments
#   • Keyword Arguments
#   • *args & **kwargs
#   • Iterables
#   • Membership Operators
#   • List Comprehensions
#   • Match‑Case Statements
#   • Modules
#   • Scope Resolution
#   • if __name__ == '__main__'
#   • OOP topics (classes, inheritance, etc.)
#   • Exception Handling
#   • File I/O (detection, writing, reading)
#   • Dates & Times
#   • Multithreading
#   • Requesting API Data
#   • PyQt5 GUI Fundamentals
#
# The starred project lessons have been omitted here; see README.md
# for a clean list of topics. The commented code below corresponds to
# each of the above sections in roughly the same order.
# ------------------------------------------------------------


# def add(a, b):                                   #we just test the assert fuction of the python in this program to test if my vs code can run it or not
#     """Adds two numbers and returns the sum."""
#     return a + b

# # Test cases
# assert add(2, 3) == 5, "Test Case 1 Failed: 2 + 3 should be 5"
# assert add(-1, 1) == 0, "Test Case 2 Failed: -1 + 1 should be 0"
# assert add(0, 0) == 0, "Test Case 3 Failed: 0 + 0 should be 0"
# assert add(10, -5) == 5, "Test Case 4 Failed: 10 + (-5) should be 5"

# print("All basic 'add' function tests passed!")



# print("go fuck youself")
# print("blah blah")  #blah blah is just after the ouput of first code



# variable=a container for value (string,integer,float,boolean)  #these 4 are 4 types of data types
#          a variable behaves as if it was the value it contains

# #strings
# first_name="bro" #this string can be in '' or in ""
# food="momos"
# email="brocode123@gmail.com"

# #integers
# age=13
# quantity=3
# amount_of_people=30

# #float
# price=10.99
# decimal_no=23.33
# distance=1232.44

# #boolean
# is_student=True # True or False make sure to sure capital "T" OR "F" 
# for_sale=True

# print(first_name) #if you put fist_name in quotes then you would be getting output "first_name" not the "bro"
# print(f"hello {first_name}") #f-string an easiest way to display an variable with some text, f-string will tell python to look inside the print function
# print(f"hello{food}")        #when adding an new print material the program will give us an new output with processed old programs and as well new in that particular given order
# print(f"yo my guys{email}")
# print(f"you are yaers{age}")
# print(f"you are buying{quantity}")
# print(f"you class has{amount_of_people}")
# print(f"you prize is{price}")
# print(f"you are testing {decimal_no}")
# print(f"you are testing {distance}")
# print(f"you testingthe bolean{is_student}") # we do not use boolean'outputs more doiirectlky rather just use them in "if statements"

# if is_student:
#     print("you are a student")
# else:                                      # also the syntax here in python are qute strict they show error even when you put some spces in even
#             print("you are not a student") # if the is_student was flase then you would have gotten the you are not student

# if for_sale:
#        print("that item is for sale")
# else:
#         print("this is not for sale")



#typecasting=the process of converting a variable from one data type to another str(),int(),float(),bool()
# name="bro code"
# age=25
# gpa=3.2
# is_student=True

# gpa=int(gpa)
# print(gpa) #this will give 3 as an output

# age=float(age)
# print(age)#this will give 25.0

# age=str(age)
# print(age)#this will give 25.0

# print(type(age)) #this will prove that age of variable "age" is string

# age+=1
# print(age) #this will give error

#age +="1"
#print(age) # this will give 251 if you only activate the str(age) line

# name=bool(name)
# print(name) # it really does not matter what you write in the "name=" line beacuse it will always show True
            # if our string would have been empty it would give us False



#input() =a fuction that prompts the user to enter data 
#         returns the entered data as a string

# name=input("what is your name:?")
# print(f"hello{name}") #it asked us the name then then showed it to us using the print function

# age=int(input("how old are you"))# age=input("how old are you") 
#                                  # age=int(age)

# age=age+1 # this will show error without"age=int(age)"since we are putting our number in string , if we would have use "age+"1"",
#           # the output would be with unit digit 1 

# print(f"hello{age}")
# print(f"you are {age}years old")
# print("happy birthday") #obviousy only use the f_string when you are using the variables



 #arithematic & maths

# friends = 0

# friends = friends +1
# friends+=1

# friends = friends-2
# friends-=2

# friends = friends*3
# friends *=3

# friends =friends/2 #gives quotient
# friends/=2

# friends = friends **2
# friends**=2

# remainder = friends % 3 # % will giev the remainder

# print(friends)


#covering some build_in math related function
# x=3.14
# y=4
# z=5

#result=round(x) #rounding up the number
#result = abs(y) #absolute value
#result = pow(4,3) #4 to the power 3
# result =max(x,y,z) #maximum value among x,y and z
# result =max(x,y,z) #minimum value among x,y and z

# print(result)

# import math  #To import the math module in Python and access its functions and constants, 
#              #use the import statement at the beginning of your script or interactive session.

# x =0             

# print(math.pi)    #the constant that is present to us only ude to importing math
# print(math.e)   
# result = math.sqrt(x)
# result = math.ceil(x) #always round in floating point no. up #can use round function as well with0ut 'math'
# result = math.floor(x) #rounding it down

# print(result)



# if = do something only IF some condition is True
#     Else do something else

# age=int(input("enter your age"))

# if age>= 100:
#     print("you are too old to sign up")
# elif age>=18:
#     print("you are now signed up")
# elif age<0:
#     print("you are not born yet")
# else:
#     print("enetr correctly")


# response =input("would you like some food(Y/N)")

# if response =="Y":
#     print("have some food")
# else:
#     print("no food")


# name=input("enter the name")

# if name =="":
#     print("you did not type in your name")
# else:
#     print(f"hello{name}")


#booleans
# for_sale=True

# if for_sale:
#     print("online")

# else:
#     print("offline")



# logical operators = evaluate multiple conditions (or,and,not)
#                     or= at least one condition must be True
#                     and= both condition must be True 
#                     not= inverts the condition (notfalse,not true)

# temp = 36
# is_raining = False

# if temp>35 or temp<0 or is_raining:
#    print("the outdoor event is cancelled")
# else:
#      print("the outdoor event is still scheduled")

# temp=-5
# is_sunny =False

# if temp >=28 and is_sunny: # 'and' function needs spacing on both of its sides
#  print("it s not outside")
#  print("it is sunny")
# elif temp<=0 and is_sunny:
#  print("it is cold outside")
#  print("it is sunny")
# elif temp<28 and temp>0 and is_sunny:  #elif 28>temp>0 and is_sunn
#  print("it is warm outside")
#  print("it is sunny")
# elif temp >=28 and not is_sunny: # 'and' &'not' function needs spacing on both of its sides
#  print("it s hot outside")
#  print("it is sunny")
# elif temp<=0 and not is_sunny:
#  print("it is warm outside")
#  print("it is sunny")
# elif temp<28 and temp>0 and not is_sunny:  #elif 28>temp>0 and is_sunn
#  print("it is warm outside")
#  print("it is sunny")



#conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#                         Print or assign one of two values based on a codition
#                         X if condition else Y

# num = 8
# a=6
# b=7
# age = 25
# temp = 20
# user="admin"

# print("positive" if num > 0 else "Negative")
# result = "EVEN" if num % 2 == 0 else "ODD"
# max_num = a if a>b else b
# min_num = a if a<b else b
# status="Adult" if age>=18 else "Child"
# weather = "Hot" if temp>20 else "cold"
# use ="Full Access" if user=="admin" else "limited access"

# print(use)



# name = input("enetr your full name")
# phone_number = input("enter your phone")

# result = len(name)#this will count the total no of letters including spaces

# result=name.find("")#will return the position of the first occurence of an given character
# result=name.rfind("")#will give the position of the last occurence of the given character

# name =name.capitalize()#the first letter is capatalize or will be in uppercase

# name =name.upper()#will give all the letter in uppercase
# name =name.lower()#will give all the letter in lowercase

# result =name.isdigit()#will check for digits, and if string contains only digits ,it will give true
# result =name.isalpha()#will check for characters, and if string contains only characters ,it will give true

# result =phone_number.count("-")#thsi will count the no of characters that is in the string and will give you a int value

# result =phone_number.replace("-"," ")#inn here we just replaced "-" with " "
# print(result)

#you can use this in_case you need a list of all the functions you can perform
# print(help(str))



# indexing = accessing elements of a squence using [] (indexing operator)
#            [start : end : step]
# credit_number="1234-5678-9012-3456"

# print(credit_number[0])
# print(credit_number[:4])#same as[0:4]
# print(credit_number[5:9])
# print(credit_number[5:])
# print(credit_number[-1])
# print(credit_number[-2])
# print(credit_number[::2])#will print every second character
# last_digits = credit_number[-4:]#to get only last 4 numbers
# print(f"xxxx-xxxx-xxxx-{last_digits}")

# credit_number=credit_number[::-1]#to reverse the whole string
# print(credit_number)



# format specifiers = {value:flags} format a value based on what flags are inserted

# .(number)f = rounds to that many decimal places (fixed points)
# :(number) = allocated that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ = center align
# :+ = use a plus sign to indicate positive Value
# := = place sign to leftmost position
# : = insert a space before positive numbers
# ;, = comma separator

# price1 = 30000.1459
# price2 = -900087.23
# price3 = 10002.24

# print(f"price 1 is {price1:.2f}")#:.(number)f is a powerful and concise way to ensure that floating-point numbers, especially those representing monetary values, are displayed with the desired precision of two decimal places, often with rounding applied to the second decimal place if necessary.
# print(f"price 2 is {price2:.2f}")#basically it will round the no. upto where the no. of decimal places you have given
# print(f"price 3 is {price3:.2f}")#we will cathenates some additional zeroes if we have given a larger number

# print(f"price 1 is {price1:.1f}")#this will r0und up to 1 decimal place
# print(f"price 2 is {price2:.1f}")
# print(f"price 3 is {price3:.1f}")

# print(f"price 1 is {price1:.3f}")#this will additional zeroes to those that has less than 3 decimal places
# print(f"price 2 is {price2:.3f}")
# print(f"price 3 is {price3:.3f}")

# print(f"price 1 is {price1:10}")#this will givw the resultant value total 10 spaces to display itself
# print(f"price 2 is {price2:10}")
# print(f"price 3 is {price3:10}")

# print(f"price 1 is {price1:010}")#this will giew the resultant value total 10 spaces to display itself and give us a zero padding
# print(f"price 2 is {price2:010}")#bascially if number have spaces before them it will give 0 as a padding before them
# print(f"price 3 is {price3:010}")

# print(f"price 1 is {price1:<10}")#all of the numbers would be left justified
# print(f"price 2 is {price2:<10}")
# print(f"price 3 is {price3:<10}")

# print(f"price 1 is {price1:>10}")#all the number would be right justified
# print(f"price 2 is {price2:>10}")
# print(f"price 3 is {price3:>10}")

# print(f"price 1 is {price1:^10}")#our numbers will now be centered
# print(f"price 2 is {price2:^10}")
# print(f"price 3 is {price3:^10}")

# print(f"price 1 is {price1:+}")#this is to put plus_sign before the postive value
# print(f"price 2 is {price2:+}")
# print(f"price 3 is {price3:+}")

# print(f"price 1 is {price1:,}")#this will put commas in your number 
# print(f"price 2 is {price2:,}")
# print(f"price 3 is {price3:,}")


# print(f"price 1 is {price1:+,.2f}")#this will do all the things that you have putted in it
# print(f"price 2 is {price2:+,.2f}")
# print(f"price 3 is {price3:+,.2f}")



# while loop = execute some code WHILE some condition remains true

# name = input("enetr your name")
# if name =="":
#     print("you did not eneter your name")
# else:
#     print(f"HEllo{name}")

# while name =="":
#     print("you did not eneter your name")
#     name = input("enetr your name")
# print(f"HEllo{name}")

# age = int(input("enetr your age"))
# while age < 0:
#     print("age can't be negative")
#     age=int(input("enter your age"))
# print(f"you are{age} years old")

# food = input("enter a food you like (q to quit)")
# while not food =='q':
#     print(f"you like{food}")
#     food = input ("enetr another food you like (q to quit): ")
# print("bye")

# num = int(input("enetr a # between 1-10:"))
# while num < 1 or num > 10:
#       print(f"{num} is not valid")
#       num = int(input("enter a # between 1-10"))
# print(f"your number is{num}")



#for loop = excute a block of code a fixed number of times
#           You can iterate over a rang ,string ,sequence,etc.

# for x in range(1,11):#this will basically give you all the number form start to end except your last end which you putted in the columns
#  print (x)           #The range() function in Python generates an immutable sequence of numbers and is most commonly used for iterating a specific number of times in for loops
                       #An immutable sequence is a data structure whose contents cannot be modified after it is created. This means you cannot add, remove, or change elements in the sequence once it has been defined.

# for x in reversed(range(1,11)):#this will basically reversed you whole output
#       print(x)                 #reversed(range()) is a very common and effective way to iterate through a sequence of numbers in reverse order. The reversed() function takes an iterable (like the object returned by range()) and returns an iterator that yields the items in reverse. 
     
# for x in (range(1,11,3)):#range(start,stop,step)
#     print(x)

# credit_card = "1234-5678-3456"
# for x in credit_card:
#  print(x)#this will print all the number 

# for x in range(1,21):
#     if x == 13:
#         continue#will give everything except 13
#     else:
#         print(x)

# for x in range(1,21):
#     if x == 13:
#         break#will give only upto 12
#     else:print(x)



#nested loop = A loop within anothe rloop (outer, inner)
#              outer loop :
#                inner loop:

# rows = int(input("enter the no of rows"))
# columns = int(input("enter the no of columns"))
# symbol = input("enter the no of syllabus")

# for x in range(rows):
#     for y in range(columns):#this would have also have worked with x 
#         print(symbol,end="")
#     print()



#collection = single "variable" used to store multiple values
# List = [] ordered and changeable . Duplicates OK
# Set = {} unordered and immutable , but Add/Remove OK.NO deplicates
# Tuple = () ordered and unchangeable . Duplicates OK. FASTER

fruit = ["apple","orange","grapes","guava","banana"]
# print(dir(fruit))#The dir() function is a built-in tool in Python that returns a list of the attributes and methods of an object
# print(help(fruit))#The help() function is a powerful, built-in tool in Python that provides interactive access to the documentation for modules, functions, classes, and keywords. It's your personal Python reference manual, accessible directly from the console.
# print(len(fruit))#the total no of elements
# print("apple" in fruit)#True
# print("pineapple" in fruit)#False
# fruit[0] = "pineapple"#will change 0element to pineapple
# fruit.append("dragon fruit")#will enter one more element in the end
# fruit.remove("apple")#will remove an element named "apple"
# fruit.sort()#will sort the function
# fruit.reverse()#will reverse the whole function
# fruit.clear()#will clear the whole function of elments
# fruit.insert(0,"pineapple")#will insert the element in position 0
# print(fruit[0])#apple
# print(fruit[0:3])#['apple', 'orange', 'grapes']
# print(fruit[::3])#['apple', 'orange', 'grapes']
                   #['apple', 'guava']
# print(fruit.index("apple"))#will return the position value of that element
print(fruit.count("banana"))#count the no of elements, included in the function List

# for x in fruit:#this will just print all the elemnts
#     print(x)
