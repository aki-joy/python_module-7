from .creature import Creature
from .factory import (
    FlameFactory, AquaFactory, HealingFactory, TransformFactory
)
from .capability import HealCapability, TransformCapability
from .battlestrategy import (
    BattleStrategy as Battle,
    NormalStrategy as Normal,
    AggressiveStrategy as Aggressive,
    DefensiveStrategy as Defensive,
)

__all__ = [
    "Creature",
    "FlameFactory",
    "AquaFactory",
    "HealingFactory",
    "TransformFactory",
    "HealCapability",
    "TransformCapability",
    "Battle",
    "Normal",
    "Aggressive",
    "Defensive",
]
