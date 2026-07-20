import random
from typing import final, override, Final
from core.structure.spacialities.archer import Archer


@final
class Hunter(Archer):
    __HUNTER_DAMAGE_COEF: Final[float] = 3

    def __init__(self, name: str, hp: int, max_attack: int, charges: int) -> None:
        super().__init__(name, hp, max_attack, charges)
        self.old_max_attack = self.max_attack

    def __str__(self) -> str:
        return f"Hunter, {super().__str__()}"

    @override
    def make_attack(self) -> int:
        damage = super().make_attack()
        self.max_attack = self.old_max_attack
        return damage


    def ability(self) -> str:
        if random.randint(1, 2) == 1:
            self.max_attack = int(self.max_attack * Hunter.__HUNTER_DAMAGE_COEF)
            return f"SNIPER SHOT"
        return f"OOPS MISS SHOT"
