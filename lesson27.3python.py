class Parrot:
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age

Govind = Parrot("Govind", 3)
Krishna = Parrot("Krishna", 2)

print("Govind is a {}".format(Govind.species))
print("Krishna is also a {}".format(Krishna.species))
print("{} is {} years old".format(Govind.name, Govind.age))
print("{} is {} years old".format(Krishna.name, Krishna.age))