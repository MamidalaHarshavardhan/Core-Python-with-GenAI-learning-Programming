"""A list in Python is an ordered, mutable collection of items.
It can contain items of different types and allows duplicate values.

Common list methods:
- append(item): add an item to the end
- extend(iterable): add all items from an iterable
- insert(index, item): insert an item at a position
- remove(item): remove the first matching item
- pop(index=-1): remove and return an item (last item by default)
- clear(): remove all items
- index(item): return the position of the first matching item
- count(item): count occurrences of an item
- sort(): sort the list in place
- reverse(): reverse the list in place
- copy(): return a shallow copy of the list

Examples:
"""
# append(item): add an item to the end
numbers = [1, 2]
numbers.append(3)  # [1, 2, 3]

# extend(iterable): add all items from an iterable
numbers.extend([4, 5])  # [1, 2, 3, 4, 5]

# insert(index, item): insert an item at a position
numbers.insert(0, 0)  # [0, 1, 2, 3, 4, 5]

# remove(item): remove the first matching item
numbers.remove(3)  # [0, 1, 2, 4, 5]

# pop(index=-1): remove and return an item
last = numbers.pop()  # last = 5; numbers = [0, 1, 2, 4]

# clear(): remove all items
copy_of_numbers = numbers.copy()
numbers.clear()  # []

# index(item): return the position of the first matching item
position = copy_of_numbers.index(2)  # 2

# count(item): count occurrences of an item
letters = ['a', 'b', 'a']
count_a = letters.count('a')  # 2

# sort(): sort the list in place
letters.sort()  # ['a', 'a', 'b']

# reverse(): reverse the list in place
letters.reverse()  # ['b', 'a', 'a']

# copy(): return a shallow copy of the list
letters_copy = letters.copy()

