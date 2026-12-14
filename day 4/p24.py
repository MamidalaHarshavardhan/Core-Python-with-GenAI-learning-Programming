"""A decorator is a function that wraps another function to add behavior.

The @decorator_name syntax applies the decorator when the function is defined.
"""


def announce(func,funb):
	def wrapper():
		print("Starting the function")
		return func()
	return wrapper


@announce
def greet():
	print("Hello!")



greet()
