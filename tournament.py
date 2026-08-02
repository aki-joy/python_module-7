from ex2 import Creature
from ex2 import FlameFactory, AquaFactory, HealingFactory, TransformFactory
from ex2 import Normal, Aggressive, Defensive


def make_creatures() -> list[Creature]:
    flameFactory = FlameFactory()
    aquaFactory = AquaFactory()
    healingFactory = HealingFactory()
    transformFactory = TransformFactory()

    factories = [flameFactory, aquaFactory, healingFactory, transformFactory]
    creatures: dict[str, Creature] = {}
    for factory in factories:
        creatures[factory.create_base().__class__.__name__] = (
            factory.create_base()
        )
        creatures[factory.create_evolves().__class__.__name__] = (
            factory.create_evolves()
        )

    return creatures


if __name__ == "__main__":

    creatures = make_creatures()

    normal = Normal()
    aggressive = Aggressive()
    defensive = Defensive()

    strategeis = [normal, aggressive, defensive]
