"""A first class: a PartyAnimal that counts how many times it parties."""


class PartyAnimal:
    def __init__(self):
        self.x = 0

    def party(self):
        self.x = self.x + 1
        print("So far", self.x)


an = PartyAnimal()
an.party()
an.party()
an.party()

# an.party() is shorthand for calling the method and passing the object.
PartyAnimal.party(an)
