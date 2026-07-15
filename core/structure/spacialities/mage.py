import random
from abc import ABC
from typing import Final, override

from core.structure.base.hero import Hero


class Mage(Hero, ABC):
    __MAX_MANA: Final[int] = 200

    def __init__(self, name: str, hp: int, max_attack, max_mana: int) -> None:
        super().__init__(name, hp, max_attack)

        __MAX_MANA = min(max_mana, Mage.__MAX_MANA)
        self.mana = max_mana

    @property
    def mana(self) -> int:
        return self.__mana

    @mana.setter
    def mana(self, mana: int) -> None:
        self.__mana = min(self.__MAX_MANA, mana)

    def take_damage(self, damage: int) -> None:
        if self.mana >= 40:

            super().take_damage(int(damage * random.choice([1, 0.8, 0.7, 0.5, 0])))
            self.mana -= 40
        else:
            super().take_damage(damage)
    @override
    def make_attack(self) -> int:
        damage = super().make_attack()
        self.mana += int(damage*0.3)
        return damage
