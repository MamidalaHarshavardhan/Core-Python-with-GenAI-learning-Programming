import py21

class product:
  pcost = 100.0
  def f1(self,pc):
    print("B:",self.pcost)
    self.pcost = pc

# obj1 = product()
# print("A:",obj1.pcost)
# obj1.f1(500)
# print("C:",obj1.pcost)


print(__name__)