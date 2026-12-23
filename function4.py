age=18       #life scope -> global

# life scope -> locally
def table_func(n):
    print("local inside functions:",n)
    print("global inside functions:", age)


table_func(3)
print("global outside functions:", age)
# n can't be accessed outside


