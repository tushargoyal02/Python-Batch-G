# def studentDetails( *marks, id, name, fee,  ):
#     print( f"Id - {id}  name:{name}   fee:{fee}" )
#     print(marks)


# studentDetails(10, 20, id=199, name="tushar", fee=999)
# studentDetails(10, 20, 50, id=199, name="tushar", fee=999)

# #studentDetails(10, 20, 50, 199, "tushar", 999)  # Error


def studentDetails(**xyz):
    print(xyz, type(xyz))


studentDetails( id=100, name="tushar", papano=12304123)
studentDetails( id=100, name="tushar")
studentDetails( age=50, fee=199, name="tushar")

# studentDetails(100,"tushar", 50,199, 12309209381)
# studentDetails( 50,199)
# studentDetails( 50,199, 12309209381,"tushar",100)
