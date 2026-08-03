from ex2 import (
    Creature,
    CreatureFactory,
    FlameFactory,
    AquaFactory,
    HealingFactory,
    TransformFactory,
    Battle,
    Normal,
    Aggressive,
    Defensive,
    InvalidStrategyError
)


Opponent = tuple[CreatureFactory, Battle]
Fighter = tuple[Creature, Battle]


def strategy_name(strategy: Battle) -> str:

    return type(strategy).__name__.removesuffix("Strategy")


def create_fighters(opponents: list[Opponent]) -> list[Fighter]:

    fighters: list[Fighter] = []

    for factory, strategy in opponents:
        creature = factory.create_base()
        fighters.append((creature, strategy))

    return fighters


def display_opponents(fighters: list[Fighter]) -> None:

    descriptions: list[str] = []

    for creature, strategy in fighters:
        descriptions.append(
            f"({creature.name}+{strategy_name(strategy)})"
        )

    print(f"[ {', '.join(descriptions)} ]")


def run_fight(
    first: Fighter,
    second: Fighter,
) -> None:

    first_creature, first_strategy = first
    second_creature, second_strategy = second

    print("* Battle *")
    print(first_creature.describe())
    print("vs.")
    print(second_creature.describe())
    print("now fight!")

    for action in first_strategy.act(first_creature):
        print(action)

    for action in second_strategy.act(second_creature):
        print(action)


def battle(opponents: list[Opponent]) -> None:

    fighters = create_fighters(opponents)

    display_opponents(fighters)

    print("*** Tournament ***")
    print(f"{len(fighters)} opponents involved")

    try:
        for first_index in range(len(fighters)):
            for second_index in range(
                first_index + 1,
                len(fighters),
            ):
                run_fight(
                    fighters[first_index],
                    fighters[second_index],
                )

    except InvalidStrategyError as error:
        print(
            "Battle error, aborting tournament: "
            f"{error}"
        )


def main() -> None:
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    healing_factory = HealingFactory()
    transform_factory = TransformFactory()

    normal_strategy = Normal()
    aggressive_strategy = Aggressive()
    defensive_strategy = Defensive()

    basic_tournament: list[Opponent] = [
        (flame_factory, normal_strategy),
        (healing_factory, defensive_strategy),
    ]

    error_tournament: list[Opponent] = [
        (flame_factory, aggressive_strategy),
        (healing_factory, defensive_strategy),
    ]

    multiple_tournament: list[Opponent] = [
        (aqua_factory, normal_strategy),
        (healing_factory, defensive_strategy),
        (transform_factory, aggressive_strategy),
    ]

    print("Tournament 0 (basic)")
    battle(basic_tournament)

    print("Tournament 1 (error)")
    battle(error_tournament)

    print("Tournament 2 (multiple)")
    battle(multiple_tournament)


if __name__ == "__main__":
    main()
