from enum import StrEnum

class ClassName(StrEnum):
    ARCHER = "Archer"
    ASSASSIN = "Assassin"
    CASTER = "Caster"
    GREATSWORD = "Greatsword"
    POLEARM = "Polearm"
    SWORD = "Sword"

class ClassType(StrEnum):
    DPS = "DPS"
    TANK = "Tank"
    HEALER = "Healer"
    BUFFER = "Buffer"

class WeaponType(StrEnum):
    BOW = "Bow"
    KNIVES = "Knives"
    CATALYST = "Catalyst"
    CLAYMORE = "Claymore"
    SPEAR = "Spear"
    SHORTSWORD = "Shortsword"

class StatType(StrEnum):
    ATTACK = "attack"
    DEFENSE = "defense"
    MAX_HP = "max_hp"
