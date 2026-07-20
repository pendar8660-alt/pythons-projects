class Animal:
    name_of_zoo = 'th zoo'

    def __init__(self,name,species,age,sound):
        self.name = name
        self.species = species
        self.age = age
        self.sound = sound

    def make_sound (self):
        print(self.sound)

    def info (self):
        print(f"zoo : {self.name_of_zoo}")
        print(f"name: {self.name}")
        print(f"species : {self.species}")
        print(f"age : {self.age}")
        print(f"soun : {self.sound}")

    def __str__(self):
        return f"name:{self.name}, species :{self.species}, age :{self.age}, sound : {self.sound}"


class Bird(Animal):
    def __init__(self, name, species, age, sound, wing_span):
        super().__init__(name, species, age, sound)
        self.wing_span = wing_span

    def make_sound(self):
        print("chirp chirp")

    def info (self):
        super().info()
        print('wing span:', self.wing_span)


lion = Animal("lion","mammal",5,"roar")

print("Animal information ")
lion.info()

print("\n Animal sound ")
lion.make_sound()

print("\n bird info")
parrot = Bird("parrot", "Bird", 2, "squak", 40)
parrot.info()

print("\n Bird sound")
parrot.info()

print("\n __str__ for bird")
print(parrot)
