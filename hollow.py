# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):

#         if(j==1 or i==n or i==j):
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")

#     print(" ")






n=4
temp=4
for i in range(1,n+1):
    temp2=temp    #temp2 ==> 4
    for j in range(1,n+1):
        if(j==n or i==1 or i==j):
            print(temp2, end=" ")
            
        else:
            print(" ", end=" ")
        temp2+=1
    print(" ")