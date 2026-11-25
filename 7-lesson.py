#my_list=[1,2,3,4,5]

my_range=range(10)
print(my_range) #range(0, 10)
print(type(my_range)) #<class 'range'>

#must change to list
print(list(my_range)) #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

for value in range(10):
    print(value)
    

for value in range(1,10):
    print(value)
    

for value in range(1,10,2):
    print(value)