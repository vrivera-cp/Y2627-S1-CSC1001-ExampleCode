class Person:
    def __init__(self, x: str, z: int) -> None:
        self.age = z
        self.name = x

    def __str__(self) -> str:
        return f"{self.name}, age {self.age}"

    def __repr__(self) -> str:
        return f"Person(name=\"{self.name}\", age={self.age})"

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, Person)
            and self.name == other.name
            and self.age == other.age
        )

def filter_adults(people: list[Person]) -> list[Person]:
    output = []

    i = 0
    while i < len(people):
        person = people[i]
        if person.age >= 18:
            output.append(person)

        i += 1

    return output

