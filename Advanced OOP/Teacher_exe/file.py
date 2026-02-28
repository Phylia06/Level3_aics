class Person:
    mortal = True  # Class attribute
    
    def __init__(self, name, age, sex):
        self.name = name  # Instance attributes cuz there's self infront of them
        self.age = age
        self.sex = sex

    def speak(self):
        print("speaking")
    
    def love(self):
        print("unavailable")
        self.feeling = "love" 

obj1 = Person("Emie", 25, "Female")
obj2 = Person("Ashley", 30, "Female")
obj3 = Person("Pelz", 35, "Male")

print(obj1.mortal)  # True

obj1.mortal = False
print(obj1.mortal)  # False

print(obj2.mortal, obj3.mortal)  # True True

Person.mortal = False

print(obj2.mortal, obj3.mortal)  # False False