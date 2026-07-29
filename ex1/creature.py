from abc import ABC, abstractmethod
from capabillity import HealCapability, TransformCapability


class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        self.name = name
        self.creature_type = creature_type

    def discribe(self) -> str:
        return (
            f"{self.name} is a {self.creature_type} type creature"
        )

    @abstractmethod
    def attack(self) -> str:
        pass

class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> None:
        return "Flameling uses Ember!"


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Frying")

    def attack(self) -> None:
        return "Pyrodon uses Flamethrower!"


class Shifting(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Aquabub", "Water")

    def attack(self) -> None:
        return "Aquabub uses Water Gun!"


class Morphagen(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Torragon", "Water")

    def attack(self) -> None:
        return "Torragon uses Hydro Pump!"