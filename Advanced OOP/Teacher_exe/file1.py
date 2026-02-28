class Person:
    mortal= True
    age_limit= 120

    @classmethod
    def you_die(cls, age, years):
        if cls.mortal:
            if age + years >= cls.age_limit:
                return True
            else:
                return False
        return False
        
print (Person.you_die(22,102))
Person.mortal=False
print (Person.you_die(22,102))