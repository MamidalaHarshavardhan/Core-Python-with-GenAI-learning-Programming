# Tuple methods

values = (1, 2, 3, 2, 4)

# count(value): returns the number of times value appears
print(values.count(2))  # 2

# index(value): returns the position of the first matching value
print(values.index(3))  # 2

# Optional start and stop indexes for index
print(values.index(2, 2))  # 3
