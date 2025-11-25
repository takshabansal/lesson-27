class Dog:
    species = "Canis familiaris"
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    def show_details(self):
        print("Dog Name:", self.name)
        print("Breed:", self.breed)
        print("Species:", Dog.species)
        print("-------------------------")
dog1 = Dog("Bruno", "Labrador")
dog2 = Dog("Rocky", "German Shepherd")
dog1.show_details()
dog2.show_details()