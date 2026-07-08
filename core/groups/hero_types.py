from enum import auto

from mypy.nodes import Enum

class HeroType(Enum):
    PALADIN = auto()
    # Ctrl + Shift + u зміна розміру букв
    BERSERK = auto()
    WARLOCK = auto()
    WIZARD = auto()
    HUNTER = auto()
    ELF = auto()


