import re
text="I have 225 apple and 55468 bananas"
result=re.findall(r"have",text)
print(result)