#Create a tuple with different data types
tuplex= ("tuple", False, 3,2,1)
print(tuplex)

#Create a tuple
tuplex= (4,6,2,1,8,3,4)
print(tuplex)

#Tupples are immutable, so you can't change them
#Using merge of tuples with the + operator, you can add a tuple to another tuple
tuplex=tuplex+(9,1)
print(tuplex)

#Counts the number of occurrences of item 50 from a tuple
tuple1 = (50,10,60,70,50)
print(tuple1.count(50))

#Create a tuple
tuplex=(2,5,8,1,0,2,5,3,7,8,9)
#Used tuple [start:stop] the start index is inclusive and the stop index
_slice=tuple[3:5]
#Is exclusive 
print(_slice)
#If the start index is isn't defined is taken from the beginning of tuple
_slice= tuplex[ :6]
print(_slice)


