import random
from typing import final, override, Final
from core.structure.spacialities.archer import Archer


@final
class Elf(Archer):
    __DIVINE_ARROWS_COEF: Final[float] = 1.75

    def __init__(self, name: str, hp: int, max_attack: int, charges: int) -> None:
        super().__init__(name, hp, max_attack, charges)
        self.divine_arrows = 0

    def __str__(self) -> str:
        return f"Elf, {super().__str__()},divine charges:{self.divine_arrows}"

    @override
    def make_attack(self) -> int:
        if self.divine_arrows > 0:
            self.divine_arrows -= 1
            return random.randint(0, int(self.max_attack * Elf.__DIVINE_ARROWS_COEF))
        return random.randint(0, self.max_attack)

    def ability(self) -> str:
        if self.charges >= 4:
            self.divine_arrows += 2
            self.charges -= 4
            return f"Divine Arrows"
        return "OOPS! not enough Arrows"
e1 = Elf("e1", 10, 10, 10)
