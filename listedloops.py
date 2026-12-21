
marks=[10,20,30,10,50,60,70,30,10]

count=0
duplicatelist=[]
for i in range(0, len(marks)-1 ):
    for j in range(i+1, len(marks) ):

        if( marks[i] == marks[j]  ):
            if marks[i] not in duplicatelist: 
                duplicatelist.append( marks[i] )     #[10]
                count+=1

print(count)