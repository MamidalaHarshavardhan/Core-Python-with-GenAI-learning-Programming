class Cname:
    var = 120


obj1 = Cname()
obj2 = Cname()
print(obj1.var)
print(obj2.var)

obj1.var = "Data-1"
Cname.var = 230
print(obj2.var, obj1.var)

obj2.var = "Data-2"
Cname.var = 350
obj3 = Cname()
print(obj1.var, obj2.var, obj3.var)

print(__name__)