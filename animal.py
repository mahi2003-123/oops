class Dog:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def bark(self):
        print(f"{self.name} says woof")
dog=Dog('kelly','black')
dog.bark()