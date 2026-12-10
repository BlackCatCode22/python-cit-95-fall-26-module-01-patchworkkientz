"""Extend PartyAnimal with a CricketFan child class."""


class PartyAnimal:
    def __init__(self, name):
        self.x = 0
        self.name = name
        print(self.name, "constructed")

    def party(self):
        self.x = self.x + 1
        print(self.name, "party count", self.x)


class CricketFan(PartyAnimal):
    def __init__(self, name):
        super().__init__(name)
        self.points = 0

    def six(self):
        self.points = self.points + 6
        self.party()
        print(self.name, "points", self.points)


s = PartyAnimal("Sally")
s.party()
j = CricketFan("Jim")
j.party()
j.six()
print(dir(j))
