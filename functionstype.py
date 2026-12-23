
# '''

# type of argument
# - 

# '''

# # def func(x,y):
# #     print("Memory inside:", id(x), id(y) )
# #     print("x:",x, "y:",y)


# # a=15
# # b=10
# # print("memory:", id(a), id(b))
# # func(a, b)




# # def func(x,y):
# #     print("functions:", x, y )



# # func(10, 15)   #position according 10 -> x
# # func( a=10, y=15)      #keyword 
# # func( y=15, x=10)




# # def func(x,y=15):
# #     print("functions:", x, y )


# # func(10)   
# # func(10, 400)    # y will be now 400



# def totalMarks(x,y=0,z=0):
#     print( x+y+z )

# totalMarks(10,20,30)
# totalMarks(10,20)
# totalMarks(10)



def totalMarks( *subject ):
    print( subject, type(subject) , sum(subject) )

totalMarks(10,20,30)
totalMarks(10,20,30,50,6666)
totalMarks()
