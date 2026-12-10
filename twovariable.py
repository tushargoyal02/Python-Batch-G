data="RAJARAO"
i=0
j=1
while(j<=6):            # runn loop from j=1 to j=6

    print("Value at i & j", i, j, data[i], data[j])
    if( data[i]== data[j] ):           # comparing character on i and j index
        print(" -- Duplicate foud at index: ---", i, j)

    
    if(j==6):
        i=i+1
        j=i+1
        print("-------- changes ---- ", i, j)
        continue

    
        
    j+=1      # j always increase where i is fixed on zero index