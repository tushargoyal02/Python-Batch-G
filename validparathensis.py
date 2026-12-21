
'''
 {}    

  (]

'''

data="({}]"
o_bracket=[]
dict={    "}" : "{",
           "]": "[" ,
             ")" : "("  }


for chr in data:      #chr = (
    if chr in "( { [":
        o_bracket.append( chr)        #  None
        print("Open bracket value is:", o_bracket)

    elif chr in dict and dict[chr]== o_bracket.pop():
        continue
    else:
        break

 


