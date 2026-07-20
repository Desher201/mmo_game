from random import choice, randint
from typing import final, Final

from core.groups.name_generator import generate_name
from core.structure.base.hero import Hero
from core.structure.hero_types import HeroType
from core.structure.types.berserk import Berserk
from core.structure.types.elf import Elf
from core.structure.types.hunter import Hunter
from core.structure.types.paladin import Paladin
from core.structure.types.warlock import Warlock
from core.structure.types.wizard import Wizard


@final
class Squad:
    def __init__(self, size: int) -> None:
        self.__SIZE: Final[int] = size
        self.__HEROES: Final[list[Hero]] = []
        self.fill()

    def fill(self) -> None:
        for _ in range(self.__SIZE):
            match choice(list(HeroType)):
                case HeroType.PALADIN:
                    hero = Paladin(generate_name(), randint(200, 240), randint(80, 100), randint(30, 50))
                case HeroType.BERSERK:
                    hero = Berserk(generate_name(), randint(140, 180), randint(95, 115), randint(35, 55))
                case HeroType.WIZARD:
                    hero = Wizard(generate_name(), randint(195, 235), randint(100, 120), randint(135, 175))
                case HeroType.WARLOCK:
                    hero = Warlock(generate_name(), randint(175, 215), randint(105, 125), randint(150, 190))
                case HeroType.HUNTER:
                    hero = Hunter(generate_name(), randint(200, 240), randint(80, 100), randint(15, 25))
                case HeroType.ELF:
                    hero = Elf(generate_name(), randint(150, 190), randint(90, 110), randint(8, 18))
                case _:
                    raise ValueError("Hero is not defined")
            self.__HEROES.append(hero)

    def __str__(self) -> str:
        return "\n".join(str(hero) for hero in self.__HEROES)

    def any_alive(self) -> bool:
        return any(hero.is_alive for hero in self.__HEROES)
    def alives(self) -> int:
        return len([hero for hero in self.__HEROES if hero.is_alive])

    def get_hero(self):

        alive_heroes = [hero for hero in self.__HEROES if hero.is_alive]
        if not alive_heroes:
            raise ValueError("Not alive heroes")
        return choice(alive_heroes)
