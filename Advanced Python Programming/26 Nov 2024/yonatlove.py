import os
import re

file_list=os.listdir('Mock CVs')
mock_regex=re.compile(r'.*\.md$')
tfile_list=[]

print(len(file_list))
for file in file_list:
    if mock_regex.match(file):
        file=os.path.join('Mock CVs',file)
        tfile_list.append(file)

dict={}
email_regex=re.compile(r'\w+@\w+\.\w+')
linkedin_regex=re.compile(r'www.linkedin.com/in/\w+')
github_regex=re.compile(r'www.github.com/in/\w+')
number_regex=re.compile(r'\d{8,12}')

for file in tfile_list:
    with open(file,'r') as _:
        Content=_.read()
        email=email_regex.findall(Content)
        number=number_regex.findall(Content)
        github=github_regex.search(Content)
        linkedin=linkedin_regex.search(Content)
        dict[file]={
            'email':email,
            'number':number,
            'github':github,
            'linkedin':linkedin
        }
            
print(dict)

string= ""
for name, file in dict.items():
    row_string =f"{name};{','.join(file['email'])};{','.join(file['number'])};{file['github'] if file ['github'] else ''};{file['linkedin']if file ['linkedin']else ''}"
string = string + row_string + "\n"

outfile = open("output.csv", "w")
outfile.write(string)
outfile.close()

import json

json_file = open("output.json","w")
json_file.write(json.dumps(dict))
json_file.close()