import re
text="812205181922"
result=re.fullmatch(r"\d{10}",text)
print(result)