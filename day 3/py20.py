import math 
def fx(a):
    return math.sin(a) 
print(fx(30))


f2= lambda a: math.sin(a)
print(f2(30))


#list comprehention
squares = [x**2 for x in range(10)]
print(squares)

print([var+100 if var>30 else var+500 for var in [10,20,30,40]])
