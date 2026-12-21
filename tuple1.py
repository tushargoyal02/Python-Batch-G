
# '''
# Colelction of element 
# - same index
# - Immutable nature

# ()

# List -> Question


# '''
# mymarks=(10,20,30,40, 30)
# print(mymarks, type(mymarks) )
# print( mymarks[0] )
# #mymarks[0]=1000

# print("Count:", mymarks.count(30) )
# print( mymarks.index(20) )


# id(mymarks)
# mymarks=(10,20,30,40, 30)
# id(mymarks)
'''

list=[10,40,60,70,10,55,43]

60 -> 2

[10,40,70,10,55,43]  O(n)


[  X, X, X, X  ]   -> O(n)


dictionary
data type data in form of key and value pair

key -> unique
value-> data

 key:value    key2:value      key3:value

 O(1)

 { s1: value    A1   A2     B1  }

'''

students={ 11:"tushar", 12:"ujjwal", 13:"raj" }
print( students, type(students))
print(  students[11]  )
students[11]='Tushar Goyal' # update bcz key is present
students[15]='regex'    #insert bcz key is not present
print("New dictionary:", students)

