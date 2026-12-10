n=5
for i in range(1,n+1):
    var=65
    for j in range(1,n+1):
        if(i==1 or j==1 or i==n-j+1):
            print(chr(var), end=" ")
            
        else:
            print(" ", end=" ")

        var+=1
    print()