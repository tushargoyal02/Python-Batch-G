
mylist=[10,20,30,40,10, 60, 10]


for i in range(0, len(mylist) ):
    for j in range(i+1, len(mylist) ):
        if(mylist[i] == mylist[j] ):
            print(i, j)

    print("------------------ ------ ----- -----")


#  10,20   10,30      
# 20,30      20,60
# 30, 40      30,50 


# for i in range(0, len(mylist) ):
#     if(type(mylist[i]) is str ):
#         mylist.remove( mylist[i] )       [10,20,30,40,60]