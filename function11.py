# age=18
# def func(n):
#     n=n+1      #n -> age -> 18    [immutable]
#     print(n, age)


# func(age)
# print("after function:", age)



age=[18]
def func(n):
    n.append(19)
    print(n, age)


func(age)
print("after function:", age)