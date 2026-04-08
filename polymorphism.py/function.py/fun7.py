import re
text=("apple and orange")
result=re.sub(r" ","__",text)
print(result)