# exercise1 to find the area of an rctangle

# length=int(input("enter the length")) # without int it would have given error
# width=int(input("enter the width"))
# area=length*width
# print(area)

# length=float(input("enter the length")) # without int it would have given error
# width=float(input("enter the width"))
# area=length*width
# print(f"the area is {area}cm^2")


#exersise2 shopping cart program
# item = input("what iteam would you like to buy ")
# price=float(input("what si the price"))
# quantity=int(input("how many would you likr"))
# total=price*quantity

# print(f"you have bought{quantity}X{item}/s")
# print(f"your total is :${total}")


#exercise3 calculating the circumference of a circle
# import math

# radius = float(input("r"))

# circumference = 2* math.pi*radius

# print(f"the circumference is{round(circumference,2)}") # round function ( number,no of digits you want to round up to )


#exercise4 area of the circle
# import math

# radius = float(input("enter the radius"))

# area = math.pi*pow(radius,2)

# print(f"the area of thw circle is {round(area,2)}")



#exercise5 calculating the hypotenuse
# import math

# p=float(input("enter your no"))

# x=float(input("enter the 2nd no"))

# h=math.sqrt(p**2+x**2) #or you can use pow_function

# print(f"{round(h,2)}")



#exercise6 python calculator

# operator = input("enter an operator ( + - * /):")
# num1 = float(input("enetr the 1st number"))
# num2 = float(input("enter the 2nd number"))

# if operator =="+":
#     result=num1+num2  
#     print(round(result,3))                           # we may even usepass as the placeholder
# elif operator =="-":
#     result=num1-num2
#     print(round(result,3))
# elif operator =="*":
#     result=num1*num2
#     print(round(result,3)) 
# elif operator =="/":
#     result=num1/num2
#     print(round(result,3))
# else:
#     print(f"{operator}this is not valid")



#exercise7 python weight conversion 
# weight=int(input("enetr your weight"))
# unit=input(input("enter the unit you want to convert it to(K/L)"))

# if unit =="K":
#     weight=weight *2.205
#     unit="kgs"
#     print(f"your weight is {round(weight,2)} {round(unit,3)}")
# elif unit =="L":
#     weight/=2.205
#     unit="lbd"
#     print(f"your weight is {round(weight,2)} {round(unit,3)}")
# else:
#     print("this is not valid")



#exercise8 temp convertion 
# unit=input("C/F?")
# temp=float(input("enetr the temperature"))

# if unit =="C":
#     temp = round((9*temp)/5+32,1)
#     print(f":the temp in cencius is {temp}")
# elif unit == "F":
#    temp = round((temp -32)*5/9,1)
# else:
#     print(f"{unit} this is not valid")



# exercise9 madlibs game
# word where you craeta story
# by filling in blanks with random words

# adjective1=input("enter an adjective(description):")
# noun1=input("enter a noun(person, place,thing):")
# adjective2=input("enter an adjective(description)")
# verb1=input("enter a verb ending wiht'ing")
# adjective3=input("enter an adjective(description")

# print(f"today i went to a {adjective1} zoo")
# print(f"in an exhibit, I saw a {noun1}")
# print(f"{noun1} was {adjective2} and{verb1}")
# print(f"i was {adjective3}!")



# exercise10 validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits

# username = input("enetr a username")

# if len(username) > 12:
#     print("your username can't be more than 12 characters")
# elif not username.find(" ") == -1:
#     print("your username can't contain apaces")
# elif not username.isalpha():
#     print("your username can't contain numbers")
# else:
#     print(f"welcome{username}")



# exercise11 python compund interest calculator
# principle = 0
# rate = 0
# time = 0

# #if we remove the equal conditon in the while loops that will show the 0 output , but only if we use only while fumction , so included further exetention for our variable to accept the zero value
# while True:#Again we included the while true beacuse it does not resalistically need our condition and will let us put 0 as default values in our variables
#     principle = float(input("enter the principle amount:"))
#     if principle <0:
#         print("principle can't be less than  zero")
#     else:
#         break

# while True:
#     rate = float(input("enter the interest rate amount:"))
#     if rate <0:
#         print("rate can't be less than  zero")
#     else:
#         break

# while True:
#     time = float(input("enter the time in years:"))
#     if rate <0:
#         print("time can't be less than  zero")
#     else:
#         break

# print(principle)
# print(rate)
# print(time)

# total = principle*pow((1+rate / 100),time)
# print(f"balance after {time} year/s : ${total:.2f}")#:.2f is the formate specified at which the precision we need our output at



# exercise12 countdown timer program
# import time #we import this to use time functions in python
# my_time=int(input("enter the time in seconds"))
# for x in range(my_time,0,-1):#OR reversed(range(0,my_time))
#     seconds = x % 60
#     minutes = int(x/60) % 60
#     hours = int(x/3600)
#     print(f"{hours:02}.{minutes:02}:{seconds:02}")
#     time.sleep(1)

# time.sleep(3)#will delay the output by 3 seconds
# print("time_UP")
