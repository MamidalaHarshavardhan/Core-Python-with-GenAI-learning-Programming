
# Split and join example always output is list after split
text = "apple,banana,cherry"
fruits = text.split(",")

print(fruits)

# Join the list back into a string always results in a string
joined_text = ",".join(fruits)
print(joined_text)
