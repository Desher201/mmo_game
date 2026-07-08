import random
from abc import ABC
from typing import override, final, Final

from core.structure.base.hero import Hero

@final
class Warlock(Hero,ABC):
    __ATTACK_COEF:Final[float] = 2

    def __init__(self, name: str, hp: int, max_attack, max_mana: int) -> None:
        super().__init__(name,hp,max_attack,max_mana)
        is_attack_coef_on: bool = False
    def __str__(self) -> str:
        return f"Warlock, {super().__str__()}"
    def make_attack(self) ->int:
        if self.is_attack_coef_on:
            damage = random.randint(0,int(self.__MAX_ATTACK*Warlock.__ATTACK_COEF))
            self.take_damage(int(damage*0.75))
            return damage
        return super().make_attack()

    @override
    def ability(self) -> str:
        self.is_attack_coef_on = not self.is_attack_coef_on
        return f"More damage {"On" if self.is_attack_coef_on else "Off"}"
