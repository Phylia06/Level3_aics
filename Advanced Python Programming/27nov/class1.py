import random

with open("se3a.txt") as file:
    content=file.readlines()

print (content)
name_count=1
name=random.choices(content,k=name_count)
print(name)