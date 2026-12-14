def f1():
#   yield 10
#   yield 10+20
#   yield "D1","D2"
#   yield "D1",["F1","F2"],["F3","F4"]
    return 10

print(type(f1))
print(type(f1()))
a=f1()
print(a)