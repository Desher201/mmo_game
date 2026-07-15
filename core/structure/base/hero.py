import random
from abc import ABC, abstractmethod
from typing import Final, final


class Hero(ABC):
    __MAX_HP:int = 300
    max_attack: int = 500

    def __init__(self, name: str, hp: int, max_attack: int) -> None:
        # Properties Setters!
        self.name = name
        self.hp = hp
        # Атрибути
        self.__MAX_HP:Final[int] = min(max(0, hp), self.__MAX_HP)
        self.max_attack: Final[int] = min(max(1, max_attack), Hero.max_attack)
        self.__alive: bool = True
        self.active: bool = True

    @final
    @property
    def name(self):
        return self.__name

    @final
    @name.setter
    def name(self, name: str):
        if not name:
            raise ValueError("Name cannot be empty")
        self.__name = name

    @final
    @property
    def hp(self):
        return self.__hp

    @final
    @property
    def active(self):
        return self.__alive

    @hp.setter
    def hp(self, hp: int):

        self.__hp = min(max(0, hp), self.__MAX_HP)
        if self.__hp <= 0:
            self.__alive = False

    @final
    @property
    def is_alive(self) -> bool:
        return self.__alive

    @active.setter
    def active(self, active: bool):
        self.__alive = active if active in [True, False] else True

    def __str__(self) -> str:
        return f"{self.name}, hp:{self.hp}/{self.__MAX_HP}, {'Alive' if self.is_alive else 'Dead'}"

    def take_damage(self, damage: int) -> None:
        self.hp -= max(0, damage)

    def make_attack(self) -> int:
        return random.randint(0, self.max_attack)

    @abstractmethod
    def ability(self) -> str:
        ...
