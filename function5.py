age=18
def table_func():
    global age

    print("before:", age) #18 
    age=22                 #22
    print("after:", age)



table_func()
print("after functions:", age)