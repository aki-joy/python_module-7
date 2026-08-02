from ex1 import CreatureFactory, FlameFactory, AquaFactory


def flame_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolve = factory.create_evolves()

    print(
        "Testing Creature with healing capability\n"
        " base:\n"
        f"{base.discribe()}\n"
        f"{base.attack()}\n"
        f"{base.heal('itself')}\n"
        " evolved:\n"
        f"{evolve.discribe()}\n"
        f"{evolve.attack()}\n"
        f"{evolve.heal('itself and others')}\n"
    )


def aqua_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolve = factory.create_evolves()

    print(
        "Testing Creature with tranform capability\n"
        " base\n"
        f"{base.discribe()}\n"
        f"{base.attack()}\n"
        f"{base.transform('a sharper form')}\n"
        f"{base.attack()}\n"
        f"{base.revert()}\n"
        " evolved:\n"
        f"{evolve.discribe()}\n"
        f"{evolve.attack()}\n"
        f"{evolve.transform('a dragonic battle form')}\n"
        f"{evolve.attack()}\n"
        f"{evolve.revert()}\n"
    )


if __name__ == "__main__":

    flame = FlameFactory()
    aqua = AquaFactory()

    flame_factory(flame)
    aqua_factory(aqua)
