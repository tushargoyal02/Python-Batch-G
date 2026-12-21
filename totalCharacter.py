
s="heyhraje"
dict1 = {}

# {"h":1  "e":1   y:1}        dict[ i ]= value

for chr in s:

    if chr not in dict1:
        dict1[chr] = 1     #insert
    else:
        dict1[chr] = dict1[chr]+1
    
    print(chr, dict1)


# mydict={10:"tushar", 10:"raj"}
# print( mydict)