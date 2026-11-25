# bicycle=["trek","cannomdale","redline","specialized"]
# print(len(bicycle))
# print(bicycle)
# print(bicycle[0][-1])
# print(bicycle[2])
# print(bicycle[:5])
# print(bicycle[-4:-1])

# message=f"My first bicycle was a {bicycle[0].title()}"
# print(message)
#---------------------------------------------------
# motorcycle=["Yamaha","honda","suzuki","ducati"]
# print(motorcycle)
# motorcycle[1]="ducati"
# print(motorcycle)

# motorcycle.append("Probox")
# motorcycle.extend(["Lexus","Toyota","Mazada"])
# motorcycle.insert(1,"EV")
# print(motorcycle)
# motorcycle.pop()
# # motorcycle.pop(2)
# motorcycle.remove("Yamha")
# # motorcycle.clear()
# del motorcycle
# # sorted(motorcycle)
# # motorcycle.sort()
# # motorcycle.reverse()
# # motorcycle.count()
# motorcycle.index("suzuki")

# popped_motorcycle=motorcycle.pop() #stored in memory after deleting
# # popped_motorcycle=motorcycle.pop(1) #stored in memory after deleting
# print(motorcycle) 
# print(popped_motorcycle) # Deleted in list,last in memory("suzuki")   

# too_expensive="ducati"
# motorcycle.remove(too_expensive)
# print(motorcycle)

# print(f"\nA {too_expensive.title()} is too expensive for me")
#----------------------------------------
# cars = ['bmw', 'audi', 'toyota', 'subaru']
# cars.sort()
# cars.sort(reverse=True)
# print(cars)

# print("Here is the original list:")
# print(cars)

# print("\nHere is the sorted list:")
# print(sorted(cars))

# print("\nHere is the original list again:")
# print(cars)
#----------------------------------------
# cars.append() #permanently
# cars.sort()

# print(sorted(cars)) # temporary
# print(cars)
#----------------------------------------
# sorted_car=sorted(cars) #Becoming permanently after sorting in variable
# print(cars)
# print(sorted_car)
#----------------------------------------
# cars = ['bmw', 'audi', 'toyota', 'subaru']
# print(cars)
# cars.reverse() #permanent
# print(cars)
# print(cars[::-1]) # temporary
# reversed_cars=cars[::-1] #permanent
#----------------------------------------
# cars = ['bmw', 'audi', 'toyota', 'subaru']
# # print(len(cars[2]))
# print(cars[len(cars)-1])
#----------------------------------------
magicians=["alice","david","caroline"]

for magician in magicians:
    # print(magician)
    print(f"{magician.title()}.that was a great trick")
    print(f"I can't wait to see your next trick, {magician.title()}.\n")
print("Done")
#----------------------------------------

# indent (or) indentation