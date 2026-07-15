from abc import ABC
from typing import override, final

from core.structure.base.hero import Hero
from core.structure.spacialities.mage import Mage


@final
class Wizard(Mage):
    def __init__(self, name: str, hp: int, max_attack, max_mana: int) -> None:
        super().__init__(name, hp, max_attack, max_mana)
        self.mana = max_mana

    def __str__(self) -> str:
        return f"Wizard, {super().__str__()}"

    @override
    def ability(self) -> str:
        if self.mana >= 20:
            self.hp += 20
            self.mana -= 20
            return "Healing"
        return "Healing? Not today!"
