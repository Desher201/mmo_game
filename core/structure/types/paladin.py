from typing import final, Final, override

from core.structure.spacialities.warrior import Warrior


@final
class Paladin(Warrior):
    __ARMOR_COEF: Final[float] = 1.5

    def __init__(self, name: str, hp: int, max_attack: int, armor: int) -> None:
        super().__init__(name, hp, max_attack, int(armor * Paladin.__ARMOR_COEF))

    def __str__(self) -> str:
        return f"Paladin, {super().__str__()}"

    @override
    def ability(self) -> str:
        # return "Divine shield"
        self.hp += 5
        return "Blessing"
