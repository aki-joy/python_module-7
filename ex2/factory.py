from abc import ABC, abstractmethod
from .creature import (
    Creature,
    Flameling,
    Pyrodon,
    Aquabub,
    Torragon,
    Sproutling,
    Bloomelle,
    Shiftling,
    Morphagen,
)


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolves(self) -> Creature:
        pass


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Flameling()

    def create_evolves(self) -> Creature:
        return Pyrodon()


class AquaFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return Aquabub()

    def create_evolves(self) -> Creature:
        return Torragon()


class HealingFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Sproutling()

    def create_evolves(self) -> Creature:
        return Bloomelle()


class TransformFactory(CreatureFactory):

    def create_base(self) -> Creature:
        return Shiftling()

    def create_evolves(self) -> Creature:
        return Morphagen()
