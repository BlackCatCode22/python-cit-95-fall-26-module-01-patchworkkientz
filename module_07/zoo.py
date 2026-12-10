"""Zookeeper's Challenge: name arriving animals and file them by habitat."""

import os
import re
from datetime import date

from bear import Bear
from hyena import Hyena
from lion import Lion
from tiger import Tiger

FOLDER = os.path.dirname(os.path.abspath(__file__))
ARRIVING_FILE = os.path.join(FOLDER, "arrivingAnimals.txt")
NAMES_FILE = os.path.join(FOLDER, "animalNames.txt")
REPORT_FILE = os.path.join(FOLDER, "zooPopulation.txt")

# First day of each season, used when the file only gives a birth season.
SEASON_START = {
    "spring": (3, 21),
    "summer": (6, 21),
    "fall": (9, 21),
    "winter": (12, 21),
}

SPECIES_CLASSES = {
    "hyena": Hyena,
    "lion": Lion,
    "tiger": Tiger,
    "bear": Bear,
}

HABITAT_ORDER = ["hyena", "lion", "tiger", "bear"]

ANIMAL_PATTERN = re.compile(
    r"^(\d+) year old (male|female) (hyena|lion|tiger|bear), "
    r"(?:born in (spring|summer|fall|winter)|unknown birth season), "
    r"(.+) color, (\d+) pounds, from (.+)$"
)


def gen_birth_date(age, season, arrival_date):
    """Return an ISO 8601 birthday from age and birth season.

    When the file does not give a season, use January 1 of the birth year.
    """
    birth_year = arrival_date.year - age
    if season in SEASON_START:
        month, day = SEASON_START[season]
    else:
        month, day = 1, 1
    return date(birth_year, month, day).isoformat()


def gen_unique_id(species_class, sequence_number):
    """Build an ID such as Hy01 from the species prefix and a count."""
    return f"{species_class.id_prefix}{sequence_number:02d}"


def read_animal_names(file_name):
    """Read fundraiser names into a list for each species."""
    names_by_species = {}
    current_species = None

    with open(file_name) as file_handle:
        for line in file_handle:
            line = line.strip()
            if line == "":
                continue
            if line.endswith("Names:"):
                current_species = line.replace(" Names:", "").strip().lower()
                names_by_species[current_species] = []
                continue
            names_by_species[current_species] = [name.strip() for name in line.split(",")]

    return names_by_species


def gen_animal_name(species, names_by_species):
    """Take the next unused name for this species."""
    available_names = names_by_species[species]
    if len(available_names) == 0:
        raise ValueError("No names left for " + species)
    return available_names.pop(0)


def read_arriving_animals(file_name):
    """Turn each arriving-animal line into age, sex, species, and the rest."""
    animals = []

    with open(file_name) as file_handle:
        for line in file_handle:
            line = line.strip()
            if line == "":
                continue
            match = ANIMAL_PATTERN.match(line)
            if match is None:
                raise ValueError("Could not read animal line: " + line)
            age = int(match.group(1))
            sex = match.group(2)
            species = match.group(3)
            season = match.group(4)
            color = match.group(5)
            weight = int(match.group(6))
            origin = match.group(7)
            animals.append((age, sex, species, season, color, weight, origin))

    return animals


def build_habitats(arriving_animals, names_by_species, arrival_date):
    """Create subclass objects and group them by habitat."""
    habitats = {species: [] for species in HABITAT_ORDER}
    counts = {species: 0 for species in HABITAT_ORDER}

    for age, sex, species, season, color, weight, origin in arriving_animals:
        species_class = SPECIES_CLASSES[species]
        counts[species] = counts[species] + 1
        animal = species_class(
            age,
            sex,
            color,
            weight,
            origin,
            gen_birth_date(age, season, arrival_date),
            gen_animal_name(species, names_by_species),
            gen_unique_id(species_class, counts[species]),
            arrival_date.isoformat(),
        )
        habitats[species].append(animal)

    return habitats


def write_report(habitats, report_file_name):
    """Write zooPopulation.txt with one section per habitat."""
    sections = []

    for species in HABITAT_ORDER:
        animals = habitats[species]
        if len(animals) == 0:
            continue
        lines = [animals[0].habitat_name + ":", ""]
        for animal in animals:
            lines.append(animal.description())
        sections.append("\n".join(lines))

    report = "\n\n".join(sections) + "\n"

    with open(report_file_name, "w") as report_file:
        report_file.write(report)

    return report


def main():
    arrival_date = date.today()
    names_by_species = read_animal_names(NAMES_FILE)
    arriving_animals = read_arriving_animals(ARRIVING_FILE)
    habitats = build_habitats(arriving_animals, names_by_species, arrival_date)
    report = write_report(habitats, REPORT_FILE)
    print(report)
    print("Report written to", REPORT_FILE)


if __name__ == "__main__":
    main()
