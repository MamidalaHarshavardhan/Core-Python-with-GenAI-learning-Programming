import re

pattern = r"\d+"
text = "There are 123 apples and 456 oranges."
matches = re.findall(pattern, text) # it returns a list 
print("findall:", matches)

# re.search(): finds the first match anywhere in the text returns a match object
search_result = re.search(r"\d+", text,re.I)
print("search:", search_result.group())

# re.match(): checks for a match only at the beginning
match_result = re.match(r"There", text)
print("match:", match_result.group())

# re.fullmatch(): requires the entire string to match
fullmatch_result = re.fullmatch(r"There are \d+ apples and \d+ oranges\.", text)
print("fullmatch:", fullmatch_result is not None)

# re.finditer(): returns an iterator of all match objects
print("finditer:", [item.group() for item in re.finditer(r"\d+", text)])

# re.split(): splits a string at every match
split_result = re.split(r"\s+and\s+", text)
print("split:", split_result)

# re.sub(): replaces matches
sub_result = re.sub(r"\d+", "many", text)
print("sub:", sub_result)

# re.subn(): replaces matches and returns the number of replacements
subn_result = re.subn(r"\d+", "many", text)
print("subn:", subn_result)

# re.compile(): compiles a pattern for repeated use
compiled_pattern = re.compile(r"[A-Za-z]+")
print("compiled findall:", compiled_pattern.findall(text))

# re.escape(): escapes special regular-expression characters
print("escape:", re.escape("1.2 + 3?"))

# re.purge(): clears the regular-expression cache
re.purge()
print("purge:", "regular-expression cache cleared")
