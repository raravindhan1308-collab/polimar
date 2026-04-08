import re
text="my number is 3444"
result=re.sub(r"\d","x",text)
print(result)