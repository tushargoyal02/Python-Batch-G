
# for i in range(1,5):
#     for j in range(1,5-i):
#         print("_", end="")
#     for j in range(1,i+1):
#         print("*", end=" ")
#     print("")




n=7
for i in range(1,n+1):
    for j in range(1,i):
        print("_", end="")
    
    for j in range(1,n+1-i+1):
        if(i==1 or j==1 or i==n-j+1):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print("")



