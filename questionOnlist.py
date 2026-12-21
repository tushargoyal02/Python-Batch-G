for i in range(0,10):
    print(i)
    i+=100





mylist=[10,50,60,19,50,43]

for i in range(0, len(mylist)):
    if(  type(mylist[i]) == str  ):      # is str
        print( mylist[i] )



# # reverse a list
# newlist=[]
# for i in range( len(mylist)-1,  -1,  -1 ):
#     newlist.append( mylist[i] )     # append element in list
#     print(i, mylist[i], newlist)




# for i in range(0, len(mylist)):
#     if mylist[i] %2 !=0:
#         print("Odd number:", mylist[i])
