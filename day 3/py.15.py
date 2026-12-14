# Dictionary methods and examples

student = {"name": "Alex", "age": 20, "grade": "A"}

print("clear():", student.clear())  # Removes all items

student = {"name": "Alex", "age": 20}
print("copy():", student.copy())  # Returns a shallow copy

print("fromkeys():", dict.fromkeys(["a", "b"], 0))  # Creates a dictionary with default values

print("get():", student.get("name"))  # Gets a value by key
print("get() missing:", student.get("grade", "Not found"))

print("items():", list(student.items()))  # Returns key-value pairs

print("keys():", list(student.keys()))  # Returns all keys

print("pop():", student.pop("age"))  # Removes and returns a value
print("Dictionary after pop():", student)

print("popitem():", student.popitem())  # Removes and returns the last key-value pair

print("setdefault():", student.setdefault("grade", "A"))  # Gets a key or adds it with a default

student.update({"age": 21, "grade": "A"})  # Adds or changes items
print("update():", student)

print("values():", list(student.values()))  # Returns all values
