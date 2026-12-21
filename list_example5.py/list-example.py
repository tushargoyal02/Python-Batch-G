x=[10,20,30,45]  
print("before append ==>", x)

x.append(60)    #only 1 at a time
print("after append ==>", x)

x.extend("hello")
print("after extend with string ==>", x)

x.extend( [ "hey","sonu" ] )
print("after extend with list ==>", x)

# for i in hello
# for i in range(0, 5)