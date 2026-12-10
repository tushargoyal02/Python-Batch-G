data="SARAS"

i=0
x=0
j=len(data)-1
while(i< len(data) ):  #i=1  j=3
    if( data[i] != data[j] ):
        x=10
        break
    i+=1
    j-=1

if(x==10):
    print("Not palindrome")
else:
    print("palindrome")