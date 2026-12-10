n=5
temp=0
for i in range(1,n+1):

    for j in range(1,i):
        print("_", end=" ")

    for j in range(1,6-temp):   #(1,5
        print("*", end=" ")
    temp+=1


    print(" ")


