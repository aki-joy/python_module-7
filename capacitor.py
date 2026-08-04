from typing import cast
from ex0 import CreatureFactory
from ex1 import (
    HealingCreatureFactory, TransformCreatureFactory,
    HealCapability, TransformCapability
)


def flame_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolve = factory.create_evolved()

    print(
        "Testing Creature with healing capability\n"
        " base:\n"
        f"{base.describe()}\n"
        f"{base.attack()}"
    )
    healer = cast(HealCapability, base)
    print(f"{healer.heal()}")

    print(
        " evolved:\n"
        f"{evolve.describe()}\n"
        f"{evolve.attack()}"
    )
    healer = cast(HealCapability, evolve)
    print(f"{healer.heal()}\n")


def aqua_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolve = factory.create_evolved()

    print(
        "Testing Creature with transform capability\n"
        " base:\n"
        f"{base.describe()}\n"
        f"{base.attack()}"
    )
    transformer = cast(TransformCapability, base)
    print(f"{transformer.transform()}")
    print(f"{base.attack()}")
    print(f"{transformer.revert()}")

    print(
        " evolved:\n"
        f"{evolve.describe()}\n"
        f"{evolve.attack()}"
    )
    transformer = cast(TransformCapability, evolve)
    print(f"{transformer.transform()}")
    print(f"{evolve.attack()}")
    print(f"{transformer.revert()}")


if __name__ == "__main__":

    flame = HealingCreatureFactory()
    aqua = TransformCreatureFactory()

    flame_factory(flame)
    aqua_factory(aqua)
