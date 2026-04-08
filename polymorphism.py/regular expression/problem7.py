import re
text=("enter the aeiou name")
result=re.findall(r"[^aeiou]",text)
print(result)