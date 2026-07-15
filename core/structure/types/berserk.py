import random
from typing import final, Final, override

from core.structure.spacialities.warrior import Warrior


@final
class Berserk(Warrior):
    __ATTACK_COEF: Final[float] = 1.5

    def __init__(self, name: str, hp: int, max_attack: int, armor: int) -> None:
        super().__init__(name, hp, int(Berserk.__ATTACK_COEF * max_attack), armor)

    def __str__(self) -> str:
        return f"Berserk, {super().__str__()}"

    @override
    def ability(self) -> str:
        self.hp += random.randint(-5, 10)
        return "Berserking"
