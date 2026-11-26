# requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']

# for requested_topping in requested_toppings:
#     if requested_topping == "green peppers":
#         print("Sorry,we are out of greem peppers right now.")
#     else:
#         print(f"Adding {requested_topping}")

# print("\nFinished making your pizza")

# # matlab is a programming language

# # ----------------------------------------

# requested_toppings = []

# if requested_toppings:
#     for requested_topping in requested_toppings:
#         print(f"Adding {requested_topping}")
#     print("\nFinished making your pizza!")
# else:
#     print("Are you sure you want a plain pizza!")

# ----------------------------------------
# available_toppings = ['mushrooms', 'olives',
#                       'green peppers', 'pepperoni', 'pineapple', 'extra cheese']

# requested_toppings = ['mushrooms', 'french fries', 'extra cheese']


# for requested_topping in requested_toppings:
#     if requested_topping in available_toppings:
#         print(f"Adding {requested_topping}")
#     else:
#         print(f"Sorry,we don't have {requested_topping}.")

# print("\nFinished making your pizza")
# ----------------------------------------

# install autopep8 extension for code formatter

# ----------------------------------------
# names = ["ron", "tyler", "dani"]

# # print(names[0])
# # print(names[1])
# # print(names[2])

# msg = f"Hello, {names[0].title()}"
# print(msg)

# msg = f"Hello, {names[1].title()}"
# print(msg)

# msg = f"Hello, {names[2].title()}"
# print(msg)

# ----------------------------------

# motorcycles = ["BMW", "Ducati", "Marlay Davidson"]
# print(f"I would like to own a {motorcycles[0]}.")
# print(f"I would like to own a {motorcycles[1]}.")
# print(f"I would like to own a {motorcycles[-1]}.")

# ----------------------------------

# guests = ["guido van ressum", "jack turner", "lynn hill"]

# name = guests[0].title()
# print(f"{name},please come to dinner")

# name = guests[1].title()
# print(f"{name},please come to dinner")

# name = guests[-1].title()
# print(f"{name},please come to dinner")

# ----------------------------------
# invite some people to dinner
# guests = ["guido van ressum", "jack turner", "lynn hill"]

# name = guests[0].title()
# print(f"{name},please come to dinner")

# name = guests[1].title()
# print(f"{name},please come to dinner")

# name = guests[2].title()
# print(f"{name},please come to dinner")

# name = guests[1].title()
# print(f"\n Sorry ,{name} can't make it to dinner")

# # Jack can't make it! Let's invite Gary instead
# del (guests[1])
# guests.insert(1, "gary snyder")

# # print the invitation again
# name = guests[0].title()
# print(f"\n{name},please come to dinner")

# name = guests[1].title()
# print(f"{name},please come to dinner")

# name = guests[2].title()
# print(f"{name},please come to dinner")

# # we got a bigger table,so let's add some more people to the list
# print("\nwe got a bigger table")
# guests.insert(0, "frida kehlo")
# guests.insert(1, "reinhold messner")
# guests.append("alizabeth preatrovich")

# name = guests[0].title()
# print(f"\n{name},please come to dinner")

# name = guests[1].title()
# print(f"{name},please come to dinner")

# name = guests[2].title()
# print(f"{name},please come to dinner")

# name = guests[3].title()
# print(f"{name},please come to dinner")

# name = guests[4].title()
# print(f"{name},please come to dinner")

# name = guests[5].title()
# print(f"{name},please come to dinner")

# # Oh no,the  table won't arrive on time
# print("\nSorry,we can only invite two people to dinner")

# name = guests.pop()
# print(f"Sorry, {name.title()} there's no room at the table")

# name = guests.pop()
# print(f"Sorry, {name.title()} there's no room at the table")

# name = guests.pop()
# print(f"Sorry, {name.title()} there's no room at the table")

# # There should be tub people left. Let's invite them.
# name = guests[0].title()
# print(f"{name}.please come to dinner")

# name = guests[1].title()
# print(f"{name}.please come to dinner")

# # Emptyy out the list
# del (guests[0])
# del (guests[1])

# # Prove the list is empty
# print(guests)

# ----------------------------------

# locations = ["himalaya", "andes", "tierra del fuago", "labrador", "guam"]

# print("Original order:")
# print(locations)

# print("\nAlphabetical:")
# print(sorted(locations))


# print("\nOriginal order:")
# print(locations)

# print("\nReverse alphabetical")
# print(sorted(locations, reverse=True))


# print("\nOriginal order:")
# print(locations)


# print("\nReversed")
# locations.reverse()
# print(locations)


# print("\nOriginal order:")
# locations.reverse()
# print(locations)

# print("\nAlphabetical:")
# locations.sort()
# print(locations)

# print("\nReverse alphabetical")
# locations.sort(reverse=True)
# print(locations)

# ----------------------------------

# Invite some people to dinner
# guests = ["guido vao rossum", "jack turner"]
# print(f"{len(guests)} persons coming to dinner")

# ----------------------------------
# Create a list countries
# countries = ["Japan", "Canada", "Brazil", "Germany", "Australia"]

# # Use append()
# countries.append("France")

# # Use insert()
# countries.insert(0, "Mexico")

# # Use del
# del countries[1]

# # Use pop()
# popped_country = countries.pop()

# # remove()
# countries.remove("Canada")

# # Use sorted()
# print(sorted(countries))

# # Use sort()
# countries.sort()

# # Use reverse()
# countries.reverse()

# # Use len()
# print(len(countries))

# -----------------------
# favourite_pizza = ["pepperoni", "hawaiian", "vaggle"]

# # Print the names of all the pizza
# for pizza in favourite_pizza:
#     print(pizza)

# print("\n")


# # Print a sentence about each pizza
# for pizza in favourite_pizza:
#     print(f"I really love {pizza} pizza!")

# print("\nI really love pizza!")

# --------------------------
# animals = ["spider monkey", "lemur", "giraffe"]

# # Print each animal
# for animal in animals:
#     print(animal)

# print("\n")

# # Print a statement about each animal
# for animal in animals:
#     print(f"A {animals} has a long tail")

# print("\nAll of these animals have  long tails")
# --------------------------

# set
my_sets = {1, 4}

# dict
students = {
    "name": "Aung Aung",
    "age": 23
}
print(students["name"])
print(students["age"])
