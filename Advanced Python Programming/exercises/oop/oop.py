class Circle:
    def __init__(self, radius=1):
        self.radius = 1

    def area(self):
        return self.radius * self.radius*3.14
    
    def circum(self):
        return 2* 3.14 * self.radius
    