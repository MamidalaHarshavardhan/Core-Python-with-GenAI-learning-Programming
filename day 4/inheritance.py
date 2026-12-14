class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')
    super().display() # from python 2.7 updated - Invoking parent class display

Cobj = customer()
Cobj.display()


print(customer.__mro__)