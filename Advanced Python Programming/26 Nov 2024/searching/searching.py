def checkfile(liste):
    for file in liste:
        with open(file,'r') as _:
            content=_.read()
            print(content)
            break