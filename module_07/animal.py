"""Shared data and report line for every animal in the zoo."""


class Animal:
    species_name = ""
    id_prefix = ""
    habitat_name = ""

    def __init__(self, age, sex, color, weight, origin, birth_date, name, unique_id, arrival_date):
        self.age = age
        self.sex = sex
        self.color = color
        self.weight = weight
        self.origin = origin
        self.birth_date = birth_date
        self.name = name
        self.unique_id = unique_id
        self.arrival_date = arrival_date

    def description(self):
        return (
            f"{self.unique_id}; {self.name}; birth date: {self.birth_date}; "
            f"{self.color} color; {self.sex}; {self.weight} pounds; "
            f"from {self.origin}; arrived {self.arrival_date}"
        )
