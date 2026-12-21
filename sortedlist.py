

marks=[0,1,2,3,4,6,7,8,12,15]
i=0
j=len(marks)-1     #j=7

print( marks[i] , marks[j])

while(i<j):
    if(marks[i] + marks[j] ==11):
        print("Found number")
        break

    elif(marks[i] + marks[j] > 11):
        j-=1

    elif(marks[i] + marks[j] < 11):
        i+=1


print("i & j", i, j)

