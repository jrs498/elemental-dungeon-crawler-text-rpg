from elements import Element
from dataclasses import dataclass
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

@dataclass(frozen=True)
class BaseStats:
    hp: int
    attack: int
    defense: int
    action_speed: int

@dataclass(frozen=True)
class Stats:
    hp: int
    attack: int
    defense: int
    action_speed: int
    target_range: int

@dataclass(frozen=True)
class ClassTemplate:
    base_stats: BaseStats
    allowed_class_type: frozenset[ClassType]
    weapon_type: WeaponType

WEAPON_RANGES: dict[WeaponType, int] = {
    WeaponType.KNIVES: 1,
    WeaponType.SHORTSWORD: 1,
    WeaponType.CLAYMORE: 2,
    WeaponType.SPEAR: 2,
    WeaponType.BOW: 3,
    WeaponType.CATALYST: 3,
}

CLASS_TEMPLATES: dict[ClassName, ClassTemplate] = {
    ClassName.ARCHER: ClassTemplate(
        base_stats=BaseStats(hp=0, attack=0, defense=0, action_speed=0),
        allowed_class_type=frozenset({ClassType.BUFFER, ClassType.DPS}),
        weapon_type=WeaponType.BOW,
    ),
    ClassName.ASSASSIN: ClassTemplate(
        base_stats=BaseStats(hp=0, attack=0, defense=0, action_speed=0),
        allowed_class_type=frozenset({ClassType.BUFFER, ClassType.DPS}),
        weapon_type=WeaponType.KNIVES,
    ),
    ClassName.CASTER: ClassTemplate(
        base_stats=BaseStats(hp=0, attack=0, defense=0, action_speed=0),
        allowed_class_type=frozenset({ClassType.BUFFER, ClassType.DPS, ClassType.HEALER}),
        weapon_type=WeaponType.CATALYST,
    ),
    ClassName.GREATSWORD: ClassTemplate(
        base_stats=BaseStats(hp=0, attack=0, defense=0, action_speed=0),
        allowed_class_type=frozenset({ClassType.DPS, ClassType.TANK}),
        weapon_type=WeaponType.CLAYMORE,
    ),
    ClassName.POLEARM: ClassTemplate(
        base_stats=BaseStats(hp=0, attack=0, defense=0, action_speed=0),
        allowed_class_type=frozenset({ClassType.DPS, ClassType.TANK, ClassType.BUFFER, ClassType.HEALER}),
        weapon_type=WeaponType.SPEAR,
    ),
    ClassName.SWORD: ClassTemplate(
        base_stats=BaseStats(hp=0, attack=0, defense=0, action_speed=0),
        allowed_class_type=frozenset({ClassType.DPS, ClassType.HEALER}),
        weapon_type=WeaponType.SHORTSWORD,
    ),
}

LEVEL_GROWTH_RATE = 0.10

#target_range is dependant on the weapon type, which is why It isn't here.
CLASSTYPE_MULTIPLIERS: dict[ClassType, dict[str, float]] = {
    ClassType.DPS: {"hp": 1.0, "attack": 1.2, "defense": 0.8, "action_speed": 1.0},
    ClassType.TANK: {"hp": 1.2, "attack": 0.8, "defense": 1.4, "action_speed": 0.8},
    ClassType.HEALER: {"hp": 1.5, "attack": 0.6, "defense": 1.2, "action_speed": 1.0},
    ClassType.BUFFER: {"hp": 1.0, "attack": 1.0, "defense": 0.9, "action_speed": 1.4},
}


@dataclass
class Character:
    name: str
    class_name: ClassName
    class_type: ClassType
    element: Element
    level: int = 1
    current_hp: int = 0

    def __post_init__(self) -> None:
        template = CLASS_TEMPLATES[self.class_name]
        if self.class_type not in template.allowed_class_type:
            allowed = ", ".join(sorted(template.allowed_class_type))
            raise ValueError(
                f"{self.class_name} cannot be a {self.class_type}. "
                f"Allowed: {allowed}"
            )
        self.current_hp = self.max_hp

    @property
    def weapon_type(self) -> WeaponType:
        return CLASS_TEMPLATES[self.class_name].weapon_type

    @property
    def max_hp(self) -> int:
        return self.stats().hp

    @property
    def is_alive(self) -> bool:
        return self.current_hp > 0

    def take_damage(self, amount: int) -> None:
        self.current_hp = max(0, self.current_hp - amount)

    def heal(self, amount: int) -> None:
        self.current_hp = min(self.max_hp, self.current_hp + amount)

    def stats(self) -> Stats:
        template = CLASS_TEMPLATES[self.class_name]
        base = template.base_stats
        multiplier = CLASSTYPE_MULTIPLIERS[self.class_type]
        level_scale = 1 + (self.level - 1) * LEVEL_GROWTH_RATE

        return Stats(
            hp=round(base.hp * level_scale * multiplier["hp"]),# + equipment * hp_buffs * hp_debuffs
            attack=round(base.attack * level_scale * multiplier["attack"]),# + equipment + weapon * attack_buffs * attack_debuffs
            defense=round(base.defense * level_scale * multiplier["defense"]),# + equipment * defense_buffs * defense_debuffs
            action_speed=round(base.action_speed * level_scale * multiplier["action_speed"]), # + equipment * action_speed_buffs * action_speed_debuffs
            target_range=WEAPON_RANGES[template.weapon_type],
        )

    def level_up(self, levels: int = 1) -> None:
        old_max = self.max_hp
        self.level += levels
        hp_gained = self.max_hp - old_max
        self.current_hp += hp_gained
