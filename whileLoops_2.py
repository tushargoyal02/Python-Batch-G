
data="RAJU"
size=len(data)       #total character -4
index_right= size-1      # 3

index_left=0            #0

while(index_right>=1):

    print("__________ value of left and right ____", index_left, index_right)
    if( data[index_left] == data[index_right]):  # 2 ==3    J==U
        print("-----> Duplicate character at <<---- ", index_left, index_right)
    
    index_left+=1                       # 2 se 3

    if(index_left == index_right):
        index_left=0
        index_right-=1
        print("#### REset values are ## :", index_left, index_right)

