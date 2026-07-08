# TODO
import random
from typing import final, override, Final
from threading import Timer
from core.structure.spacialities.archer import Archer


@final
class Hunter(Archer):
    __HUNTER_DAMAGE_COEF:Final[float] = 3
    def __init__(self, name: str, hp: int, max_attack: int, charges: int) -> None:
        super().__init__(name, hp, max_attack, charges)
        self.divine_arrows = 0
        self.is_first_attack = True
        self.__i = 0
        self.ability_use = 1
    @property
    def i(self) -> int:
        return self.__i
    @i.setter
    def i(self, i: int) -> None:
        self.__i = min(1,max(0,i))
    def __str__(self) -> str:
        return f"Hunter, {super().__str__()}"

    @override
    def make_attack(self) -> int:
        if self.i == 0:
            self.i = 1
            return random.randint(0,int(self.__MAX_ATTACK*Hunter.__HUNTER_DAMAGE_COEF))
        else:
            print("Cooldown!!!")
            return 0
    def ability(self) -> str:
        if self.ability_use > 0:
            self.ability_use -= 1
            self.i = 0
            return "Постріл перезаряджено"
        return "Немає зарядів здібності"





