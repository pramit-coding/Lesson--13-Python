class fire:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def  info(self):
        print(f"I am fire. My name is also {self.name}. I am  {self.age} years old")

    def make_sound(self):
        print("Woosh")

class water:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def info(self):
        print(f"I am water. My name is also {self.name}. I am {self.age} years old")

    def make_sound(self):
        print("Guush")
        

fire1 = fire("Fire", 10)
water1 = water("Water", 12)

for element in (fire1, water1):
    element.make_sound()
    element.info()