from typing import final, Final

from core.groups.squad import Squad
from core.structure.base.hero import Hero


@final
class Battlefield:
    def __init__(self, size: int) -> None:
        self.__SIZE: Final[int] = size
        self.__SQUAD_1: Final[Squad] = Squad(self.__SIZE)
        self.__SQUAD_2: Final[Squad] = Squad(self.__SIZE)

    def fight(self) -> None:
        step: int = 1
        hero_1: Hero
        hero_2: Hero
        attack: int
        print(f"=============FIGHTING BATTLEFIELD=============")
        print(f"{"="*20}Squad 1{"="*20} ")
        print(self.__SQUAD_1)
        print(f"{"="*20}Squad 2{"="*20} ")
        print(self.__SQUAD_2)
        while self.__SQUAD_1.any_alive() and self.__SQUAD_2.any_alive():
            print(f"Step: {step}")
            hero_1 = self.__SQUAD_1.get_hero()
            hero_2 = self.__SQUAD_2.get_hero()

            # 1
            def hero_1_attack():
                nonlocal attack
                if hero_1.is_alive and hero_2.is_alive:
                    attack = hero_1.make_attack()
                    print(f"hero_1 attack >>> hero_2")
                    hero_2.take_damage(attack)
                    print(f"hero_1 "          " hero_2")

            # 2
            def hero_2_attack():
                nonlocal attack
                if hero_1.is_alive and hero_2.is_alive:
                    attack = hero_2.make_attack()
                    print(f"hero_1  <<< hero_2 attack")
                    hero_1.take_damage(attack)

            if step % 2 != 1:
                print("Hero 1", hero_1.ability())
                print("Hero 2", hero_2.ability())
                hero_2_attack()
                hero_1_attack()
            else:
                hero_1_attack()
                hero_2_attack()

            step += 1
            input()
        # Win
        if not (self.__SQUAD_1.any_alive() and self.__SQUAD_2.any_alive()):
            separator = "=" * 20

            if self.__SQUAD_1.any_alive():
                result = (
                    "1 SQUAD HAS WON!!!\n"
                    f"{separator} Squad 1 {separator}\n"
                    f"{self.__SQUAD_1}\n"
                    f"{separator} Squad 2 {separator}\n"
                    f"{self.__SQUAD_2}"
                )

            elif self.__SQUAD_2.any_alive():
                result = (
                    "2 SQUAD HAS WON!!!\n"
                    f"{separator} Squad 2 {separator}\n"
                    f"{self.__SQUAD_2}\n"
                    f"{separator} Squad 1 {separator}\n"
                    f"{self.__SQUAD_1}"
                )

            else:
                result = (
                    "NO ONE WINS!!!\n"
                    f"{separator} Squad 1 {separator}\n"
                    f"{self.__SQUAD_1}\n"
                    f"{separator} Squad 2 {separator}\n"
                    f"{self.__SQUAD_2}"

                )

            result += f"\n Squad 1 = {self.__SQUAD_1.alives()} \n Squad 2 = {self.__SQUAD_2.alives()}  "
            print(result)

