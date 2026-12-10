
# n=9
# for i in range(1,5):

#     # 1,5              2,5       3,5
#     for x in range(i, 5 ):
#         print(n, end="  ")
#         n-=1



#     print("")  # for new line




for i in range(1,5):
    for x in range(1,i ):
        print("_", end=" ")

    for j in range(i,5):     #(1,5-i+1)
        print("*", end=" ")

    print("")  # for new line



# for i in range(1,5):
#     for j in range(i,5):     #(1,5-i+1)
#         print("*", end=" ")
#     print("")