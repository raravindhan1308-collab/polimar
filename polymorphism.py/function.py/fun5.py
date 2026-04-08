import re
text="apple,banana,mango"
result=re.split(r"[,]",text)
print(result)