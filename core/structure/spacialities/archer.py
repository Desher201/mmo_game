from abc import ABC
from typing import final, override, Final

from core.structure.base.hero import Hero


class Archer(Hero,ABC):
    #charges, якщо заряди = 0, make_attack -> 0
    __ATTACK_COEF:Final[float] = 1.5
    def __init__(self, name: str, hp: int, max_attack: int, charges: int) -> None:
        super().__init__(name, hp, int(max_attack*Archer.__ATTACK_COEF))

        self.charges = charges
    @final
    @property
    def charges(self) -> int:
        return self.__charges
    @final
    @charges.setter
    def charges(self,value):
        self.__charges = max(0,value)
    @override
    def __str__(self) -> str:
        return f"{super().__str__()}, charges:{self.charges}"
    @override
    def make_attack(self) -> int:

        if self.charges > 0:
            self.charges -= 1
            return  super().make_attack()
        else:
            return 0
    # def ability(self) -> str:
    #     ...
# a1 = Archer("Archer", 100, 100, -1)
# print(a1.charges)
# a1.charges = 1
# print(a1.make_attack())
# print(a1.charges)
