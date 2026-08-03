from ex2 import (
    CreatureFactory,
    FlameFactory,
    AquaFactory,
    HealingFactory,
    TransformFactory,
)
from ex2 import Battle, Normal, Aggressive, Defensive


def run_battle(battlesets: list[tuple[CreatureFactory, Battle]]) -> None:
    for battleset in battlesets:


def multiple_battle(battlesets: list[tuple[CreatureFactory, Battle]]) -> None:
    random_battlesets: list[tuple[CreatureFactory, Battle]] = []
    for _ in range(3):
        random_battlesets.append(random.choice(battlesets))


def basic_battle(battlesets: list[tuple[CreatureFactory, Battle]]) -> None:
    random_battlesets: list[tuple[CreatureFactory, Battle]] = []
    for _ in range(2):
        random_battlesets.append(random.choice(battlesets))


def error_battle() -> None:

    flamefactory = FlameFactory()
    healingfactory = HealingFactory()

    defensive = Defensive()
    aggressive = Aggressive()

    error_battlesets: list[tuple[CreatureFactory, Battle]] = []

    error_battlesets.append(tuple(flamefactory, aggressive))
    error_battlesets.append(tuple(healingfactory, defensive))


if __name__ == "__main__":
    flamefactory = FlameFactory()
    aquafactory = AquaFactory()
    healingfactory = HealingFactory()
    transformfactory = TransformFactory()

    normal = Normal()
    aggressive = Aggressive()
    defensive = Defensive()

    battlesets: list[tuple[CreatureFactory, Battle]] = []

    battlesets.append(tuple(flamefactory, normal))
    battlesets.append(tuple(aquafactory, normal))
    battlesets.append(tuple(healingfactory, defensive))
    battlesets.append(tuple(transformfactory, aggressive))
