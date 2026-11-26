# my_list=[1,2,3,4,5]

# my_range=range(10)
# print(my_range) # range(0, 10)
# print(type(my_range)) # <class 'range'>

# #must change to list
# print(list(my_range)) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# for value in range(10):
#     print(value)


# for value in range(1,10):
#     print(value)


# for value in range(1,10,2):
#     print(value)
# --------------------------------------------------

# even_number=list(range(2,11,2))

# print(even_number) # [2, 4, 6, 8, 10]

# --------------------------------------------------
# squares=[]
# for value in range(1,11):
#     square=value**2
#     squares.append(square)

# print(squares) #[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# --------------------------------------------------
# digit=[1,2,3,4,5,6,7,8,9,10]

# print(sum(digit)) #55
# print(max(digit)) # 10
# print(min(digit)) # 1
# --------------------------------------------------
# list comprehension(short hand)
# squares=[value**2 for value in range(1,11)]
# print(squares)#[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# --------------------------------------------------
# players = ['charles', 'martina', 'michael', 'florence', 'eli']
# print(players[0:3]) # ['charles', 'martina', 'michael']
# print(players[1:4]) # ['martina', 'michael', 'florence']
# print(players[-3:]) # ['michael', 'florence', 'eli']

# print("Here are the first three players on my team:")
# for player in players[:3]:  #['charles', 'martina', 'michael']
#     print(player.title(),end=" ") # Charles Martina Michael

# --------------------------------------------------
# my_foods = ['pizza', 'falafel', 'carrot cake']
# friend_foods = my_foods[::] #this is copy
# friend_foods = my_foods[:] #this is copy
# my_foods[::] is the same to  my_foods[:]

# print("My favorite foods are:")
# print(my_foods) # ['pizza', 'falafel', 'carrot cake']

# print("\nMy friend's favorite foods are:")
# print(friend_foods)# ['pizza', 'falafel', 'carrot cake']

# my_foods.append("pineapple cake")
# friend_foods.append("Mayonnaise cake")

# print("\nMy favorite foods are:")
# print(my_foods) # ['pizza', 'falafel', 'carrot cake','pineapple cake']

# print("\nMy friend's favorite foods are:")
# print(friend_foods)# ['pizza', 'falafel', 'carrot cake','Mayonnaise cake']
# --------------------------------------------------
# my_foods = ['pizza', 'falafel', 'carrot cake']

# # This doesn't work:
# friend_foods = my_foods

# my_foods.append('cannoli')
# friend_foods.append('ice cream')

# print("My favorite foods are:")
# print(my_foods) #['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']

# print("\nMy friend's favorite foods are:")
# print(friend_foods) #['pizza', 'falafel', 'carrot cake', 'cannoli', 'ice cream']

# --------------------------------------------------
# dimensions=(200,50)
# dimensions=[200,50]
# dimensions=(200,)

# print(type(dimension)) # <class 'tuple'>
# print(dimensions[0]) # 200
# print(dimensions[1]) # 50

# dimension[0]=32 #error # cannot not modify value in tuple
# print(dimension) # TypeError: 'tuple' object does not support item assignment

# for dimension in dimensions:
#     print(dimension,end=" ") # 200 50

# dimensions = (200, 50)

# print("Original dimensions:")
# for dimension in dimensions:
#     print(dimension)

# dimensions = (400, 100)

# print("\nModified dimensions:")
# for dimension in dimensions:
#     print(dimension)

# del dimension
# print(dimension) #NameError: name 'dimension' is not defined. Did you mean: 'dimensions'?

# --------------------------------------------------
# documentation (pep 8) styling guide
# --------------------------------------------------
# repetitive statement
# for loop (4)
# while loop (main=True)

# contitional statement

# cars = ['audi', 'bmw', 'subaru', 'toyota']
# for car in cars:
#     if car == 'bmw':
#         print(car.upper())
#     elif car == 'subaru':
#         print(car.title())
#     else:
#         print(car.lower())
# #-----------------------------------------
# requested_topping = 'mushrooms'
# if requested_topping != 'anchovies':
#     print("Hold the anchovies!")

# -----------------------------------------
# answer = 17
# if answer != 42:
#     print("That is not the correct answer. Please try again!")

# -----------------------------------------
# banned_users = ['andrew', 'carolina', 'david']
# user = 'marie'

# if user not in banned_users:
#     print(f"{user.title()}, you can post a response if you wish.")
# -----------------------------------------
# is_raniy=True
# if is_raniy:
#     print("Stay inside")
# #-----------------------------------------
# age=19
# if age >=18:
#     print("You are old enough to vote")
#     print("Have you registered to vote yet?")
# else:
#     print("Sorry,you are too young to vote")
#     print("Please register to vote as soon as you turn 18")

# -----------------------------------------

age = 12
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    print = 40
elif age >= 65:
    age = 20
else:
    price = 60

print(f"Your admission cost is  ${price}")  # dynamic varaible
# -----------------------------------------

requested_toppings = ['mushrooms', 'extra cheese']

if 'mushrooms' in requested_toppings:
    print("Adding mushrooms.")
if 'pepperoni' in requested_toppings:
    print("Adding pepperoni.")
if 'extra cheese' in requested_toppings:
    print("Adding extra cheese.")

print("\nFinished making your pizza!")


print("something happen")

print("something going")
