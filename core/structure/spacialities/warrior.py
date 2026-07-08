from abc import ABC
from typing import Final, final, override

from core.structure.base.hero import Hero


# ABC - має бути останнім
class Warrior(Hero, ABC):
    __MAX_ARMOR:Final[int] = 100
    __DELTA_ARMOR:Final[int] = 10
    def __init__(self, name: str, hp: int, max_attack: int, armor: int) -> None:
        super().__init__(name, hp, max_attack)

        # Properties setters
        self.armor = armor
    @final
    @property
    def armor(self):
        return self.__armor
    @final
    @armor.setter
    def armor(self, armor) -> None:
        self.__armor = min(max(armor, 0), self.__MAX_ARMOR)
    def __str__(self):
        return f"{super().__str__()}, armor: {self.armor} "
    @override
    def take_damage(self, damage: int) -> None:
        super().take_damage(damage - self.armor)
        self.armor -= self.__DELTA_ARMOR
    def ability(self) -> int:
        ...

warrior = Warrior("Warrior", 100, 100, 10)
print(warrior.armor)

