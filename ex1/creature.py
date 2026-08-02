from abc import ABC, abstractmethod
from .capability import HealCapability, TransformCapability


class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        self.name = name
        self.creature_type = creature_type

    def discribe(self) -> str:
        return f"{self.name} is a {self.creature_type} type creature"

    @abstractmethod
    def attack(self) -> str:
        pass


class Flameling(Creature):
    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Frying")

    def attack(self) -> str:
        return "Pyrodon uses Flamethrower!"


class Aquabub(Creature):
    def __init__(self) -> None:
        super().__init__("Aquabub", "Water")

    def attack(self) -> str:
        return "Aquabub uses Water Gun!"


class Torragon(Creature):
    def __init__(self) -> None:
        super().__init__("Torragon", "Water")

    def attack(self) -> str:
        return "Torragon uses Hydro Pump!"


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        return "Sproutling uses Vine Whip!"

    def heal(self, target: str | None = None) -> str:
        return f"Sproutling heals {target} for a small amount"


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        return "Bloomelle uses Petal Dance!"

    def heal(self, target: str | None = None) -> str:
        return f"Bloomelle heals {target} for a large amount!"


class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Shiftling", "Normall")
        self._transformed = False

    def attack(self) -> str:
        if self._transformed:
            return "Shiftling performs a boosted strike!"

        return "Shiftling attacks normally!"

    def transform(self, form: str) -> str:
        self._transformed = True
        return f"Shiftling shifts into {form}"

    def revert(self) -> str:
        self._transformed = False
        return "Shiftling returns to normal"


class Morphagen(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Morphagen", "Normal/Dragon")
        self._transformed = False

    def attack(self) -> str:
        if self._transformed:
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagen attacks normally!"

    def transform(self, form: str) -> str:
        self._transformed = True
        return f"Morphagen morphs into {form}"

    def revert(self) -> str:
        self._transformed = False
        return "Morphagen stabilize its form"
