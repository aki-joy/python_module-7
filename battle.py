from ex0 import CreatureFactory, FlameFactory, AquaFactory


def test_factory(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()

    print(
        "Testing factory\n"
        f"{base.describe()}\n"
        f"{base.attack()}\n"
        f"{evolved.describe()}\n"
        f"{evolved.attack()}\n"
    )


def battle(factory_1: CreatureFactory, factory_2: CreatureFactory) -> None:
    base1 = factory_1.create_base()
    base2 = factory_2.create_base()

    print(
        "Testing battle\n"
        f"{base1.describe()}\n"
        "vs.\n"
        f"{base2.describe()}\n"
        "fight!\n"
        f"{base1.attack()}\n"
        f"{base2.attack()}\n"
    )


if __name__ == "__main__":
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()

    test_factory(flame_factory)
    test_factory(aqua_factory)

    battle(flame_factory, aqua_factory)
