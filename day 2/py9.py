# String methods are built-in functions that operate on text strings.
# They do not usually change the original string because strings are immutable.

# Example 1: upper() converts a string to uppercase
text = "hello python"
print(text.upper())  # HELLO PYTHON

# Example 2: replace() replaces text inside a string
message = "I like Java"
print(message.replace("Java", "Python"))  # I like Python

# Other commonly used string methods
text = "  Hello Python  "
print(text.capitalize())       # "  hello python  "
print(text.casefold())         # "  hello python  "
print(text.center(20, "-"))    # "----  Hello Python  ----"
print(text.count("o"))         # 2
print(text.endswith("  "))     # True
print(text.expandtabs(4))      # Expands tab characters
print(text.find("Python"))     # 8
print(text.format(name="Python"))
print(text.index("Python"))    # 8
print("A".isalpha())           # True
print("123".isalnum())         # False for this combination; both letters and digits are needed
print("123".isdecimal())       # True
print("Python".isdigit())      # False
print("123".isnumeric())       # True
print("python".islower())      # True
print("PYTHON".isupper())      # True
print("Hello".isspace())       # False
print(" ".isspace())           # True
print("Hello World".istitle()) # False
print("-".join(["A", "B"]))  # "A-B"
print(text.ljust(20, "-"))     # Left-justifies text
print(text.lower())             # "  hello python  "
print(text.lstrip())            # "Hello Python  "
print("abc".replace("b", "X")) # "aXc"
print("ABC".rfind("A"))        # 0
print("ABC".rindex("B"))       # 1
print(text.rjust(20, "-"))     # Right-justifies text
print("Python".rpartition("t"))
print(text.rstrip())            # "  Hello Python"
print("A,B,C".split(","))      # ["A", "B", "C"]
print("A\nB".splitlines())      # ["A", "B"]
print(text.startswith("  Hello")) # True
print(text.strip())             # "Hello Python"
print(text.swapcase())          # "  hELLO pYTHON  "
print("hello world".title())   # "Hello World"
print("hello world".upper())   # "HELLO WORLD"
print("Python".zfill(10))       # "0000Python"

# Read a string, check whether it contains only digits, then convert and calculate.
n = input("Enter a number: ")
if n.isdigit():
	n = int(n)
	print("Result:", n + 10)
else:
	print("Input string is not a number")


