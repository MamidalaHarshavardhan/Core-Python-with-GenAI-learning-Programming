dictionary_methods = [method for method in dir(dict) if not method.startswith("_")]

print("Dictionary methods:", dictionary_methods)

# clear(): Removes every key-value pair.
example = {"a": 1, "b": 2}
example.clear()
print("clear():", example)

# copy(): Creates a separate (shallow) copy.
example = {"name": "Alex", "age": 20}
copy = example.copy()
print("copy():", copy)

# fromkeys(): Creates a dictionary using the given keys and same value.
example = dict.fromkeys(["name", "age"], "unknown")
print("fromkeys():", example)

# get(): Returns a value; returns None or a default if the key is missing.
example = {"name": "Alex"}
print("get():", example.get("age", "missing"))

# items(): Returns all key-value pairs as a view.
example = {"name": "Alex", "age": 20}
print("items():", list(example.items()))

# keys(): Returns all keys as a view.
print("keys():", list(example.keys()))

# pop(): Removes a key and returns its value.
example = {"a": 1, "b": 2}
value = example.pop("a")
print("pop():", value, example)

# popitem(): Removes and returns the last inserted key-value pair.
example = {"a": 1, "b": 2}
item = example.popitem()
print("popitem():", item, example)

# setdefault(): Returns the value of a key, adding it with a default if missing.
example = {"name": "Alex"}
print("setdefault():", example.setdefault("age", 20), example)

# update(): Adds or changes key-value pairs.
example = {"name": "Alex"}
example.update(age=20, city="Dhaka")
print("update():", example)

# values(): Returns all values as a view.
example = {"name": "Alex", "age": 20}
print("values():", list(example.values()))

# Dictionary union operators: combine dictionaries (|) or update one (|=).
first = {"a": 1, "b": 2}
second = {"b": 20, "c": 3}
print("union (|):", first | second)
first |= second
print("union (|=):", first)

example = {"name": "Alex"}
print("setdefault():", example.setdefault("age", 20), example)