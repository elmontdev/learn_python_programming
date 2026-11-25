# first_name="aung"
# last_name="zaw"

# print((first_name.title())+" "+last_name.upper())

# text="Hello\nMin\nAung"
# print(text.splitlines())
# string="HelloKo Ko"
# print(string.rsplit(" "))
# print(string.split(" "))

# text1="hello"
# print(text1.rjust(10,"-"))
# print(text1.ljust(10,"-"))

# text2=" hello "
# print(text1.strip())
# print(text1.rstrip())
# print(text1.lstrip())

# text3="hello2"
# print(text3.isalnum())
# number1="123"
# print(number1.isnumeric())
# number2="123"
# print(number2.isdigit())
# number3="123.33"
# print(number3.isdecimal())

# number = "123.33"
# print(number.replace(".", "", 1).isdecimal())

# print("\b")
# print("\f")
# print("\\")
# print("Name\'s")
# print("Hello\rWorld")
# print("\110\145\154\154\157")
# print("\x48\x65\x6c\x6c\x6f")

nostarch_url="https://nostarch.com"
print(nostarch_url.removeprefix("https://"))
print(nostarch_url.removesuffix(".com"))

message="One of Python\'s stengths is the \"diverse\" community"
print(message)

text="banana"
print(text.find("a"))
print(text.find("a",4))

text="hello"
table=str.maketrans("he","HE")
result=text.translate(table)
print(result)


text1="hello"
print(text1.replace(text1,text1.upper()))


text2="23"
print(text2.zfill(4))

print(message.index("P"))
print(message.rindex("c"))

text3="admin@gmail.com"
print(text3.partition("@"))
print(text3.rpartition("@"))

words=["I","love","you"]
print("-".join(words))

text4="Python"
print(text4.center(20,"0"))

#------------------------------------
number=-28
print(number.__abs__())

from array import array
number=array("i",[-1,2,-3,4,5])
data=number.tobytes()
print(data)

newnumber=array("i")
newnumber.frombytes(data)
print(newnumber)

text5="hello"
result=text5.encode()
print(result)
data=result.decode()
print(data)

test="Python"
data=test.encode("utf-8")
print(data)

import time 
from datetime import datetime,timezone
print(datetime.now(timezone.utc))
