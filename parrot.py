class parrot:
    animal="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
turbo=parrot("mr feathers",23)
print("I have a pet and it a",turbo.animal)
print("The name of my parrot is",turbo.name)
print("The age of my parrot is",turbo.age)
Engine=parrot("Feathers the 2nd",18)
print("I have a pet and it a",Engine.animal)
print("The name of my parrot is",Engine.name)
print("The age of my parrot is",Engine.age)