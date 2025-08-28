import re
with open("data.txt","r") as file:
    data=file.read()
pattern1=re.compile(r"[a-zA-z]+@\w+\.(com|in)")
matches=pattern1.finditer(data)
# print(matches)
# for match in matches:
#     print(match.group())
pattern2=re.compile(r"[A-Z]\w+\s+[A-Z]\w+")
matches2=pattern2.findall(data)
print(matches2)