import random
from typing import final, override, Final
from core.structure.spacialities.archer import Archer

@final
class Elf(Archer):
    __DIVINE_ARROWS_COEF:Final[float] = 1.75
    def __init__(self, name: str, hp: int, max_attack: int, charges: int) -> None:
        super().__init__(name,hp,max_attack,charges)
        self.divine_arrows = 0
    def __str__(self) -> str:
        return f"Elf, {super().__str__()}"
    @override
    def make_attack(self) -> int:
        if self.divine_arrows > 0:
            self.divine_arrows -= 1
            return random.randint(0,int(self.__MAX_ATTACK*Elf.__DIVINE_ARROWS_COEF))
        return random.randint(0,self.__MAX_ATTACK)
    def ability(self) -> str:
        if self.charges >= 4:
            self.divine_arrows += 2
            self.charges -= 4
            return f"Divine Arrows"
        return "OOPS! not enough Arrows"

