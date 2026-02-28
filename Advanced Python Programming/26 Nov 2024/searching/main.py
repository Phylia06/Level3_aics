import os
import re
# import json

list_of_files=os.listdir('Mock CVs')
md_regex=re.compile(r'.*\.md$')
listoffiles=[]
email_regex=re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
linkedin_regex=re.compile(r'.*linkedin\.com.*')
github_regex=re.compile(r'.*github\.com.*')
phone_regex=re.compile(r'\d{8,12}')

for file in list_of_files:
    if md_regex.match(file):
        file=os.path.join('Mock_CVs',file)
        listoffiles.append(file)
result_dictionary={}

def checkfile(liste):
    for file in liste:
        with open(file,'r') as _:
            content=_.read()
            emails=email_regex.findall(content)
            phonenum=phone_regex.findall(content)
            github=github_regex.search(content)
            linkedin=linkedin_regex.findall(content)
            result_dictionary[file]={
                'email':emails,
                'phone':phonenum,
                'github':github,
                'linkedin':linkedin
            }
            

# def createFile():
#     with open('result.json', 'w', encoding='utf-8') as f:
#         json.dump(result_dictionary, f, indent=4)

checkfile(listoffiles)
# createFile()

