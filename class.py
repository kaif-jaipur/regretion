import re 
with open("data.txt", "r") as file:
    content = file.read()

# pattern=re.compile(r"\d{3}-\d{3}-\d{4}")
# # print(pattern.findall(content))
# Matches=pattern.finditer(content)
# for match in Matches:
#     print(match.group())
pattern=re.compile(r"\w+@\w+.\w+")
# print(pattern.findall(content))
Matches=pattern.finditer(content)
for match in Matches:
    print(match.group())

#search,sub,match
