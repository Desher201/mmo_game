import random
from abc import ABC
from typing import override, final, Final

from core.structure.base.hero import Hero
from core.structure.spacialities.mage import Mage


@final
class Warlock(Mage):
    __ATTACK_COEF: Final[float] = 2

    def __init__(self, name: str, hp: int, max_attack, max_mana: int) -> None:
        super().__init__(name, hp, max_attack, max_mana)
        self.is_attack_coef_on: bool = False

    def __str__(self) -> str:
        return f"Warlock, {super().__str__()}"

    def make_attack(self) -> int:
        if self.is_attack_coef_on:
            damage = random.randint(0, int(self.max_attack * Warlock.__ATTACK_COEF))
            self.take_damage(int(damage * 0.4))
            return damage
        return super().make_attack()

    @override
    def ability(self) -> str:
        self.is_attack_coef_on = not self.is_attack_coef_on
        return f"More damage {"On" if self.is_attack_coef_on else "Off"}"
