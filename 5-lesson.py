msg = "I love learning to use Python"
print(msg)

fruits="apple, orange"
print(fruits)

print(fruits.upper())
print(fruits.capitalize())
print(fruits.title())


print(fruits.lower())
print(fruits.casefold())

print(fruits.swapcase())

getName={"name":"Min Aung"}
sayName="Dear, {name}"
print(sayName.format_map(getName))

#--------------------------------------
name="\tEric Mattes\n"

print("Unmodified:")
print(name)

print("\nUsing lstrip():")
print(name.lstrip())

print("\nUsing rstrip():")
print(name.rstrip())

print("\nUsing strip():")
print(name.strip())

#--------------------------------------
filename="python_notes.txt"
sample_filename=filename.removesuffix(".txt")

print(sample_filename) #python_notes

#--------------------------------------
fav_num=42
msg=f"My avourite number is {fav_num}"

print(msg)

#-----------------------------
import this 
print(this)

