import re

class Person:
    def __init__(self, name, age, email, password):
        self.name = name  
        self.age = age    
        self._email = email  
        self.__password = password  
    def __str__(self):
        return f"{self.name}: {self.age} years"

    @property
    def age(self):
        return self._age  

    @age.setter
    def age(self, value):
        if value > 0:
            self._age = value 
        else:
            raise ValueError("Age must be a positive integer.")
    
    @property
    def name(self):
        return self._name 

    @name.setter
    def name(self, value):
        if isinstance(value, str) and len(value.split()) >= 2:
            self._name = value 
        else:
            raise ValueError("Name must be a string with at least a first and last name.")

    @property
    def email(self):
        return self._email 

    @email.setter
    def email(self, value):
        # Simple email format validation
        if re.match(r"[^@]+@[^@]+\.[^@]+", value):
            self._email = value  # setter for email, ensuring a valid email format
        else:
            raise ValueError("Invalid email format.")

    @property
    def __password(self):
        return self.__password

    @__password.setter
    def __password(self, value):

        if len(value) >= 8:
            self.__password = value 
        else:
            raise ValueError("Password must be at least 8 characters long.")

# # Example usage:

# try:
#     # Create an instance of Person
#     person = Person("John Doe", 30, "john.doe@example.com", "password123")

#     # Access attributes via the getter methods
#     print(person.email)  # Output: john.doe@example.com
#     print(person.__password)  # This will raise an AttributeError since it's private

#     # Try to access protected and private attributes directly (incorrect)
#     print(person._email)  # Output: john.doe@example.com (protected, can be accessed)
#     print(person.__password)  # This will raise an AttributeError

# except ValueError as e:
#     print(e)
# except AttributeError as e:
#     print(e)
